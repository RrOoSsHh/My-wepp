"""
مصنع البوتات بـ Python (بديل Fast.lua). يشتغل على ويندوز ولينكس.
التشغيل:  python factory.py     (اول مرة يسألك عن توكن بوت المصنع وايدي المالك)
"""
import asyncio
import html
import io
import json
import os
import re
import sys
from pathlib import Path

import httpx
import redis
from pyrogram import Client, enums, filters
from pyrogram.errors import FloodWait
from pyrogram.types import ReplyKeyboardMarkup

import factory_core as fc

ROOT = fc.ROOT
CONFIG_FILE = ROOT / "factory_config.json"
DEFAULT_OWNER = 7716872374
DEFAULT_API_ID = 9398500
DEFAULT_API_HASH = "ad2977d673006bed6e5007d953301e13"
DEFAULT_CHANNEL = "maxbothere"


# ---------------------------------------------------------------- الاعدادات
def load_config():
    cfg = {}
    if CONFIG_FILE.exists():
        try:
            cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except ValueError:
            cfg = {}
    cfg.setdefault("token", os.environ.get("FACTORY_TOKEN", ""))
    cfg.setdefault("owner_id", int(os.environ.get("FACTORY_OWNER_ID", 0) or 0))

    while True:
        if cfg["token"] and ":" in cfg["token"]:
            state, info = fc.get_me(cfg["token"])
            if state == "ok":
                cfg["username"] = info["username"]
                break
            if state == "error":
                print("مشكلة اتصال بالانترنت، تأكد وجرب مرة ثانية.")
                sys.exit(1)
            print("التوكن غير صحيح.")
        cfg["token"] = input("ارسل توكن بوت المصنع (من BotFather): ").strip()

    while not cfg["owner_id"]:
        raw = input(f"ايدي المالك (Enter = {DEFAULT_OWNER}): ").strip() or str(DEFAULT_OWNER)
        if raw.isdigit():
            cfg["owner_id"] = int(raw)
        else:
            print("الايدي لازم يكون ارقام فقط.")

    CONFIG_FILE.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    return cfg


# ---------------------------------------------------------------- لوحات الازرار
DEV_KEYBOARD = ReplyKeyboardMarkup(
    [
        ["• صنع بوت", "• حذف بوت"],
        ["• تشغيل بوت", "• ايقاف بوت"],
        ["• تفعيل الاشتراك الاجباري", "• تعطيل الاشتراك الاجباري"],
        ["• تفعيل الوضع المجاني", "• تعطيل الوضع المجاني"],
        ["• الاحصائيات", "• السكرينات المفتوحه"],
        ["• تنظيف عميق"],
        ["• تفعيل التواصل", "• تعطيل التواصل"],
        ["• عدد البوتات", "• فحص"],
        ["• تقرير البوتات"],
        ["• اذاعه", "• اذاعه بالتوجيه"],
        ["• اذاعه عام للمجموعات", "• اذاعه عام للمشتركين"],
        ["• تعيين قناه البوت"],
        ["• تحديث المصنوعات", "• تشغيل البوتات"],
        ["اعاده التشغيل •"],
        ["• الغاء الامر"],
    ],
    resize_keyboard=True,
)

USER_KEYBOARD = ReplyKeyboardMarkup(
    [["• صنع بوت", "• حذف البوت"], ["• الغاء"]],
    resize_keyboard=True,
)

OWNER_ONLY = {
    "مسح البوتات", "• تحديث المصنوعات", "اعاده التشغيل •", "تحديث", "• تنظيف عميق",
    "مسح المحظورين عام", "• تشغيل البوتات",
}
OWNER_ONLY_RE = re.compile(r"^(رفع|تنزيل) مطور (\d+)$|^(حظر عام|الغاء عام) (\d+)$")
CANCEL_WORDS = {"الغاء", "• الغاء الامر", "• الغاء"}
TOKEN_RE = re.compile(r"^\d{6,}:[A-Za-z0-9_-]{30,}$")


def esc(text) -> str:
    return html.escape(str(text))


def mention(user_id, name) -> str:
    return f'<a href="tg://user?id={user_id}">{esc(name or user_id)}</a>'


def chunks(lines, limit=3800):
    """يقسم القائمة لرسائل تناسب حد تيليجرام."""
    out, cur = [], ""
    for line in lines:
        if len(cur) + len(line) + 1 > limit and cur:
            out.append(cur)
            cur = ""
        cur += line + "\n"
    if cur:
        out.append(cur)
    return out


class Factory:
    def __init__(self, cfg, r=None, manager=None):
        self.cfg = cfg
        self.owner_id = int(cfg["owner_id"])
        self.bot_id = cfg["token"].split(":")[0]
        self.username = cfg.get("username", "")
        self.r = r or redis.Redis(os.environ.get("REDIS_HOST", "localhost"), decode_responses=True)
        extra_env = {}
        for key in ("API_ID", "API_HASH", "GEMINI_API_KEY", "GEMINI_MODEL", "REDIS_HOST"):
            if os.environ.get(key):
                extra_env[key] = os.environ[key]
        self.manager = manager or fc.BotManager(extra_env=extra_env)
        self.state = {}  # حالة المحادثة لكل مستخدم (في الذاكرة)
        self.busy = set()  # اذاعات شغالة

    # ---- مفاتيح Redis
    def k(self, name):
        return f"F{self.bot_id}:{name}"

    # ---- صلاحيات
    def is_dev(self, uid):
        return uid == self.owner_id or bool(self.r.sismember(self.k("Dev"), uid))

    def channel(self):
        return self.r.get(self.k("chsource")) or DEFAULT_CHANNEL

    def free_enabled(self):
        return not self.r.get(self.k("free:bot"))

    # ---- اشتراك اجباري
    async def subscribed(self, c, uid):
        ch = self.r.get(self.k("chfalse"))
        if not ch:
            return True
        try:
            member = await c.get_chat_member(int(ch), uid)
            return member.status not in (enums.ChatMemberStatus.LEFT, enums.ChatMemberStatus.BANNED)
        except Exception as exc:
            if "USER_NOT_PARTICIPANT" in str(exc):
                return False
            print(f"[factory] subscription check failed: {exc}")
            return True  # ما نقفل الكل لو البوت ما يقدر يتحقق

    # ---- انشاء بوت (مشترك بين المالك والمستخدم)
    async def create_and_start(self, token, info, dev_id):
        username, bot_id = info["username"], str(info["id"])
        entry = await asyncio.to_thread(self.manager.create, username, bot_id, token, dev_id)
        # main.py يقرأ المالك من Redis اولاً، فنضبطه هنا عشان ما يبقى مالك قديم
        self.r.set(f"{bot_id}botowner", dev_id)
        if not self.r.get(f"{bot_id}:BotChannel"):
            self.r.set(f"{bot_id}:BotChannel", self.channel())
        await asyncio.to_thread(self.manager.start, username)
        return entry

    async def reply(self, m, text, **kw):
        kw.setdefault("quote", True)
        kw.setdefault("disable_web_page_preview", True)
        return await m.reply(text, **kw)

    # ============================================================ المالك
    async def dev_flow(self, c, m, text):
        """يرجع True لو الرسالة انعالجت."""
        uid = m.from_user.id
        st = self.state.get(uid)
        r = self.r

        # الغاء
        if text in CANCEL_WORDS:
            self.state.pop(uid, None)
            if text == "• الغاء الامر" or st:
                await self.reply(m, "• تم الغاء الامر بنجاح")
                return True

        if uid != self.owner_id and (text in OWNER_ONLY or OWNER_ONLY_RE.match(text)):
            await self.reply(m, "• هذا الامر لمالك الصانع فقط")
            return True

        if text == "/start":
            self.state.pop(uid, None)
            await self.reply(m, "• اهلا بك عزيزي المطور الاساسي", reply_markup=DEV_KEYBOARD)
            return True

        # رد على رسالة تواصل: حظر / الغاء حظر
        if m.reply_to_message and text in ("حظر", "الغاء الحظر", "الغاء حظر"):
            target = r.get(self.k(f"Twasl:{m.reply_to_message.id}"))
            if target:
                if text == "حظر":
                    r.sadd(self.k("BaN:In:Tuasl"), target)
                    await self.reply(m, f"• تم حظره من الصانع\n{mention(target, target)}")
                else:
                    r.srem(self.k("BaN:In:Tuasl"), target)
                    await self.reply(m, f"• تم الغاء حظره من الصانع\n{mention(target, target)}")
                return True

        # ---- حالات الانتظار (المالك يرسل بيانات)
        if st:
            mode = st["mode"]
            if mode == "make_token":
                return await self._make_token(c, m, text, public=False)
            if mode == "make_dev":
                return await self._make_dev(c, m, text)
            if mode in ("del", "run", "stop"):
                return await self._bot_action(m, text, mode)
            if mode == "force_channel":
                self.state.pop(uid, None)
                try:
                    chat = await c.get_chat(int(text) if text.lstrip("-").isdigit() else text)
                    invite = chat.invite_link or (f"https://t.me/{chat.username}" if chat.username else None)
                except Exception:
                    invite = None
                    chat = None
                if not chat or not invite:
                    await self.reply(m, "• المعرف خطأ او البوت ليس مشرف في القناه")
                else:
                    r.set(self.k("chfalse"), chat.id)
                    r.set(self.k("ch:admin"), invite)
                    await self.reply(m, "• تم حفظ القناه")
                return True
            if mode == "set_channel":
                if text.startswith("@") and len(text) > 1:
                    ch = text[1:].strip()
                    r.set(self.k("chsource"), ch)
                    # نطبقها على البوتات اللي ما عندها قناة
                    for e in self.manager.registry.all().values():
                        if not r.get(f"{e['bot_id']}:BotChannel"):
                            r.set(f"{e['bot_id']}:BotChannel", ch)
                    self.state.pop(uid, None)
                    await self.reply(m, "• تم تعيين قناه البوت بنجاح")
                else:
                    await self.reply(m, "• ارسل المعرف مع علامه @")
                return True
            if mode in ("bc_users", "bc_fwd"):
                self.state.pop(uid, None)
                await self._broadcast_subscribers(c, m, forward=(mode == "bc_fwd"))
                return True
            if mode in ("bc_all_groups", "bc_all_users"):
                self.state.pop(uid, None)
                await self._broadcast_all_bots(m, text, groups=(mode == "bc_all_groups"))
                return True
            if mode == "confirm_wipe":
                self.state.pop(uid, None)
                if text == "نعم احذف الكل":
                    n = 0
                    for username in list(self.manager.registry.all()):
                        await asyncio.to_thread(self.manager.delete, username)
                        n += 1
                    await self.reply(m, f"• تم حذف {n} بوت")
                else:
                    await self.reply(m, "• تم الغاء الحذف")
                return True
            if mode == "confirm_clean":
                self.state.pop(uid, None)
                if text == "نعم":
                    n = 0
                    for username in st["names"]:
                        e = self.manager.registry.get(username)
                        if not e:
                            continue
                        await asyncio.to_thread(self.manager.delete, username)
                        await asyncio.to_thread(self.manager.wipe_redis, r, e["bot_id"])
                        n += 1
                    await self.reply(m, f"• تم مسح {n} بوت وهمي")
                else:
                    await self.reply(m, "• تم الغاء التنظيف")
                return True

        # ---- ارقام: رفع/تنزيل مطور، حظر عام
        mt = re.match(r"^(رفع|تنزيل) مطور (\d+)$", text)
        if mt:
            if mt.group(1) == "رفع":
                r.sadd(self.k("Dev"), mt.group(2))
                await self.reply(m, "• تم رفع العضو مطور ف الصانع بنجاح")
            else:
                r.srem(self.k("Dev"), mt.group(2))
                await self.reply(m, "• تم تنزيل العضو مطور من الصانع بنجاح")
            return True
        mt = re.match(r"^(حظر عام|الغاء عام) (\d+)$", text)
        if mt:
            on = mt.group(1) == "حظر عام"
            await asyncio.to_thread(self.manager.global_ban, r, int(mt.group(2)), on)
            await self.reply(m, "• تم حظره عام" if on else "• تم الغاء حظره عام")
            return True

        # ---- ازرار اللوحة
        handler = {
            "• صنع بوت": self._btn_make,
            "• حذف بوت": lambda c, m: self._ask(m, "del", "• ارسل معرف البوت الان"),
            "• تشغيل بوت": lambda c, m: self._ask(m, "run", "• ارسل معرف البوت ثم انتظر قليلاً ليتم تشغيله"),
            "• ايقاف بوت": lambda c, m: self._ask(m, "stop", "• ارسل معرف البوت ليتم ايقافه"),
            "• تفعيل الاشتراك الاجباري": lambda c, m: self._ask(m, "force_channel", "• ارسل الان معرف القناه (البوت لازم يكون مشرف فيها)"),
            "• تعطيل الاشتراك الاجباري": self._btn_force_off,
            "• تفعيل الوضع المجاني": lambda c, m: self._flag(m, "free:bot", False, "• تم تفعيل الوضع المجاني"),
            "• تعطيل الوضع المجاني": lambda c, m: self._flag(m, "free:bot", True, "• تم تعطيل الوضع المجاني"),
            "• تفعيل التواصل": lambda c, m: self._flag(m, "twsl", False, "• تم تفعيل التواصل"),
            "• تعطيل التواصل": lambda c, m: self._flag(m, "twsl", True, "• تم تعطيل التواصل"),
            "• الاحصائيات": self._btn_stats,
            "• السكرينات المفتوحه": self._btn_processes,
            "• تنظيف عميق": self._btn_clean,
            "• عدد البوتات": self._btn_list,
            "• فحص": self._btn_check,
            "• تقرير البوتات": self._btn_report,
            "• اذاعه": lambda c, m: self._ask(m, "bc_users", "• ارسل الاذاعه الان (نص او صورة او اي شي)"),
            "• اذاعه بالتوجيه": lambda c, m: self._ask(m, "bc_fwd", "• ارسل التوجيه الان"),
            "• اذاعه عام للمجموعات": lambda c, m: self._ask(m, "bc_all_groups", "• ارسل النص الان"),
            "• اذاعه عام للمشتركين": lambda c, m: self._ask(m, "bc_all_users", "• ارسل النص الان"),
            "• تعيين قناه البوت": lambda c, m: self._ask(m, "set_channel", "• ارسل الان معرف القناه"),
            "• تحديث المصنوعات": self._btn_update,
            "• تشغيل البوتات": self._btn_start_all,
            "اعاده التشغيل •": self._btn_restart,
            "تحديث": self._btn_restart,
            "مسح البوتات": lambda c, m: self._ask(m, "confirm_wipe", "• تحذير: هذا يحذف كل البوتات المصنوعة.\nاكتب: نعم احذف الكل\nاو ارسل الغاء"),
            "مسح المحظورين عام": self._btn_clear_gban,
            "مسح المحظورين": self._btn_clear_bans,
            "جلب نسخه": self._btn_backup_get,
            "رفع النسخه الاحتياطيه": self._btn_backup_restore,
            "رفع نسخه احتياطيه": self._btn_backup_restore,
        }.get(text)
        if handler:
            res = handler(c, m)
            if asyncio.iscoroutine(res):
                await res
            return True
        return False

    async def _ask(self, m, mode, prompt):
        self.state[m.from_user.id] = {"mode": mode}
        await self.reply(m, prompt)

    async def _flag(self, m, name, value, msg):
        if value:
            self.r.set(self.k(name), 1)
        else:
            self.r.delete(self.k(name))
        await self.reply(m, msg)

    async def _btn_force_off(self, c, m):
        self.r.delete(self.k("ch:admin"), self.k("chfalse"))
        await self.reply(m, "• تم حذف القناه")

    async def _btn_make(self, c, m):
        self.state[m.from_user.id] = {"mode": "make_token"}
        await self.reply(m, "• ارسل توكن البوت الان")

    # ---- صنع بوت: توكن ثم مطور
    async def _make_token(self, c, m, text, public):
        uid = m.from_user.id
        if ":" not in text or not text.split(":")[0].isdigit():
            await self.reply(m, "• من فضلك ارسل التوكن بشكل صحيح")
            return True
        state, info = await asyncio.to_thread(fc.get_me, text)
        if state == "error":
            await self.reply(m, "• مشكلة اتصال، جرب بعد شوي")
            return True
        if state != "ok":
            await self.reply(m, "• التوكن الذي ارسلته غير صحيح")
            return True
        username = info["username"]
        if self.manager.exists(username):
            self.state.pop(uid, None)
            await self.reply(m, "• عذرا، هذا البوت مصنوع بالفعل")
            return True
        if public:
            if self.r.sismember(self.k("fake"), username):
                self.state.pop(uid, None)
                await self.reply(m, "• عذرا هذا البوت محظور من الصانع")
                return True
            self.state.pop(uid, None)
            try:
                await self.create_and_start(text, info, uid)
            except Exception as exc:
                print(f"[factory] create failed: {exc}")
                await self.reply(m, "• صار خطأ اثناء التنصيب، حاول مرة ثانية")
                return True
            self.r.set(self.k(f"{uid}:my:bot"), username)
            sudo = f"@{m.from_user.username}" if m.from_user.username else mention(uid, m.from_user.first_name)
            await self.reply(m, f"• تم تنصيب بوتك بنجاح\n• معرف البوت @{esc(username)}\n• معرف المطور الاساسي {sudo}")
            try:
                await c.send_message(self.owner_id, f"• تم تنصيب بوت جديد\n• معرف البوت @{esc(username)}\n• المطور الاساسي {sudo}")
            except Exception:
                pass
            return True
        self.state[uid] = {"mode": "make_dev", "token": text, "info": info}
        await self.reply(m, "• ارسل الان معرف المطور الاساسي (@يوزر او ايدي)")
        return True

    async def _make_dev(self, c, m, text):
        uid = m.from_user.id
        st = self.state[uid]
        dev_id, name = None, None
        raw = text.strip()
        if raw.isdigit():
            dev_id = int(raw)
            name = raw
        elif raw.startswith("@"):
            try:
                user = await c.get_users(raw)
            except Exception:
                user = None
            if not user or getattr(user, "is_bot", False):
                await self.reply(m, "• اليوزر ليس لحساب شخصي تأكد منه")
                return True
            dev_id, name = user.id, user.first_name
        else:
            await self.reply(m, "• اليوزر ليس لحساب شخصي تأكد منه")
            return True
        self.state.pop(uid, None)
        try:
            entry = await self.create_and_start(st["token"], st["info"], dev_id)
        except Exception as exc:
            print(f"[factory] create failed: {exc}")
            await self.reply(m, "• صار خطأ اثناء التنصيب")
            return True
        await self.reply(m, f"• تم تشغيل البوت بنجاح\n• معرف البوت @{esc(entry['username'])}\n• المطور • {mention(dev_id, name)}")
        return True

    # ---- حذف / تشغيل / ايقاف بوت محدد
    async def _bot_action(self, m, text, mode):
        uid = m.from_user.id
        self.state.pop(uid, None)
        username = fc.clean_username(text)
        if not fc.valid_username(username) or self.manager.registry.get(username) is None:
            await self.reply(m, "• عفوا هذا البوت ليس ضمن البوتات المصنوعه")
            return True
        if mode == "del":
            await asyncio.to_thread(self.manager.delete, username)
            await self.reply(m, "• تم حذف البوت بنجاح")
        elif mode == "run":
            res = await asyncio.to_thread(self.manager.start, username)
            await self.reply(m, "• هذا البوت يعمل بالفعل" if res == "already" else f"• تم تشغيل البوت @{esc(username)} بنجاح")
        else:
            was = await asyncio.to_thread(self.manager.stop, username)
            await self.reply(m, f"• تم ايقاف البوت @{esc(username)} بنجاح" if was else "• البوت متوقف بالفعل")
        return True

    # ---- قوائم واحصائيات
    async def _btn_stats(self, c, m):
        await self.reply(m, f"• عدد مشتركين بوتك {self.r.scard(self.k('total'))} مشترك")

    async def _btn_processes(self, c, m):
        lines = ["• البوتات الشغالة بالسيرفر\n"]
        n = 0
        for username in self.manager.registry.all():
            main_up, clean_up = self.manager.status(username)
            if main_up or clean_up:
                n += 1
                e = self.manager.registry.get(username)
                lines.append(f"{n}- @{username}  PID {e.get('main_pid')}  {'✅' if main_up else '⛔'}")
        lines.append(f"\nحاليا عندك {n} بوت شغال")
        for part in chunks(lines):
            await self.reply(m, part, parse_mode=enums.ParseMode.DISABLED)

    async def _btn_list(self, c, m):
        bots = self.manager.registry.all()
        lines = ["قائمه البوتات\n"]
        for i, (username, e) in enumerate(bots.items(), 1):
            main_up, _ = self.manager.status(username)
            flag = "✅" if main_up else ("⛔" if e.get("stopped") else "⚠️")
            lines.append(f"{i}- @{username} » {e['dev_id']} {flag}")
        lines.append(f"\nوعددهم {len(bots)}")
        for part in chunks(lines):
            await self.reply(m, part, parse_mode=enums.ParseMode.DISABLED)

    async def _btn_report(self, c, m):
        lines = ["• تقرير باحصائيات بوتاتك\n"]
        for i, username in enumerate(self.manager.registry.all(), 1):
            groups, users = self.manager.stats(self.r, username)
            lines.append(f"{i} {username} ({groups} GP) ({users} PV)")
        for part in chunks(lines):
            await self.reply(m, part, parse_mode=enums.ParseMode.DISABLED)

    async def _btn_check(self, c, m):
        tg = tu = 0
        for username in self.manager.registry.all():
            g, u = self.manager.stats(self.r, username)
            tg += g
            tu += u
        await self.reply(m, f"• احصائيات جميع البوتات المصنوعه\n• عدد المجموعات {tg} مجموعه\n• عدد المشتركين {tu} مشترك")

    async def _btn_clean(self, c, m):
        await self.reply(m, "• جاري فحص البوتات ...")
        bad = []
        for username in list(self.manager.registry.all()):
            token = self.manager.token_of(username)
            if not token:
                bad.append(username)
                continue
            state, _ = await asyncio.to_thread(fc.get_me, token)
            if state == "invalid":
                bad.append(username)
        if not bad:
            await self.reply(m, "• ما فيه بوتات وهمية")
            return
        self.state[m.from_user.id] = {"mode": "confirm_clean", "names": bad}
        await self.reply(m, "• هذي بوتات توكنها لم يعد يعمل:\n" + "\n".join(f"@{b}" for b in bad)
                         + "\n\nارسل: نعم  لحذفها مع بياناتها، او الغاء", parse_mode=enums.ParseMode.DISABLED)

    async def _btn_update(self, c, m):
        try:
            n = await asyncio.to_thread(self.manager.update_all)
        except FileNotFoundError:
            await self.reply(m, "• ضع ملفات التحديث الجديدة داخل مجلد update اولاً")
            return
        await self.reply(m, f"تم تحديث {n} بوت")

    async def _btn_start_all(self, c, m):
        await self.reply(m, "• جاري تشغيل البوتات ...")
        n = await asyncio.to_thread(self.manager.start_all)
        await self.reply(m, f"تم تشغيل {n} بوت")

    async def _btn_restart(self, c, m):
        await self.reply(m, "• تمت اعاده تشغيل المصنع بنجاح ✅")
        asyncio.get_running_loop().call_later(1.5, os._exit, 0)

    async def _btn_clear_gban(self, c, m):
        for e in self.manager.registry.all().values():
            bid = e["bot_id"]
            for uid in self.r.smembers(f"listGBAN:{bid}"):
                self.r.delete(f"{uid}:gban:{bid}")
            self.r.delete(f"listGBAN:{bid}")
        await self.reply(m, "• done")

    async def _btn_clear_bans(self, c, m):
        self.r.delete(self.k("fake"), self.k("BaN:In:Tuasl"))
        await self.reply(m, "• done")

    # ---- نسخة احتياطية للمشتركين
    async def _btn_backup_get(self, c, m):
        users = sorted(self.r.smembers(self.k("total")))
        payload = json.dumps({"BotId": int(self.bot_id), "UsersBot": users}, ensure_ascii=False).encode()
        bio = io.BytesIO(payload)
        bio.name = f"{self.username}.json"
        await c.send_document(m.chat.id, bio, caption=f"• تم جلب النسخه الاحتياطيه\n• وتحتوي على {len(users)} مشترك",
                              reply_to_message_id=m.id, parse_mode=enums.ParseMode.DISABLED)

    async def _btn_backup_restore(self, c, m):
        doc = m.reply_to_message.document if m.reply_to_message else None
        if not doc:
            await self.reply(m, "• رد على ملف النسخه الاحتياطيه")
            return
        if doc.file_name != f"{self.username}.json":
            await self.reply(m, "• عذرا هاذا الملف غير مطابق مع البوت يرجى جلب النسخه الحقيقيه")
            return
        buf = await c.download_media(doc.file_id, in_memory=True)
        try:
            data = json.loads(buf.getvalue().decode("utf-8"))
        except ValueError:
            data = {}
        if str(data.get("BotId")) != self.bot_id:
            await self.reply(m, "• عذرا هاذا الملف غير مطابق مع البوت يرجى جلب النسخه الحقيقيه")
            return
        users = [str(u) for u in data.get("UsersBot", [])]
        if users:
            self.r.sadd(self.k("total"), *users)
        await self.reply(m, f"• تم استرجاع {len(users)} مشترك")

    # ---- اذاعات
    async def _broadcast_subscribers(self, c, m, forward):
        users = list(self.r.smembers(self.k("total")))
        await self.reply(m, f"• جاري الاذاعه الى {len(users)} مشترك ...")
        ok = 0
        for u in users:
            for attempt in range(2):
                try:
                    if forward:
                        await m.forward(int(u))
                    else:
                        await m.copy(int(u))
                    ok += 1
                    break
                except FloodWait as fw:
                    await asyncio.sleep(fw.value + 1)
                except Exception:
                    break
            await asyncio.sleep(0.05)
        await self.reply(m, f"• تمت الاذاعه الى {ok} من {len(users)} عضو في البوت")

    async def _broadcast_all_bots(self, m, text, groups):
        if not text:
            await self.reply(m, "• ارسل نص فقط")
            return
        await self.reply(m, "• جاري عمل الاذاعه لكل البوتات يرجى الانتظار ...")
        sent = failed = 0
        async with httpx.AsyncClient(timeout=20) as http:
            for username, e in self.manager.registry.all().items():
                token = self.manager.token_of(username)
                if not token:
                    continue
                key = f"enablelist:{e['bot_id']}" if groups else f"{e['bot_id']}:UsersList"
                for target in self.r.smembers(key):
                    try:
                        resp = await http.post(f"https://api.telegram.org/bot{token}/sendMessage",
                                               json={"chat_id": int(target), "text": text})
                        if resp.status_code == 429:
                            await asyncio.sleep(resp.json().get("parameters", {}).get("retry_after", 2))
                            resp = await http.post(f"https://api.telegram.org/bot{token}/sendMessage",
                                                   json={"chat_id": int(target), "text": text})
                        sent += 1 if resp.status_code == 200 else 0
                        failed += 0 if resp.status_code == 200 else 1
                    except Exception:
                        failed += 1
                    await asyncio.sleep(0.05)
        await self.reply(m, f"• تم انتهاء الاذاعه في كل البوتات\n• نجحت: {sent}\n• فشلت: {failed}")

    # ============================================================ المستخدمين
    async def public_flow(self, c, m, text):
        uid = m.from_user.id
        r = self.r

        if r.sismember(self.k("BaN:In:Tuasl"), uid):
            return

        if text and not await self.subscribed(c, uid):
            link = r.get(self.k("ch:admin")) or ""
            await self.reply(m, f"• عليك الاشتراك في قناة البوت لاستخدام الاوامر\n\n{link}", parse_mode=enums.ParseMode.DISABLED)
            return

        # تواصل: نوجه رسائل المستخدم للمالك (بدون التوكنات)
        if not r.get(self.k("twsl")) and not TOKEN_RE.match(text or ""):
            try:
                fwd = await m.forward(self.owner_id)
                r.setex(self.k(f"Twasl:{fwd.id}"), 172800, uid)
            except Exception:
                pass

        if not self.free_enabled() and text:
            await self.reply(m, "• الوضع المجاني معطل من قبل مطور الصانع")
            return

        st = self.state.get(uid)
        if text == "/start":
            self.state.pop(uid, None)
            r.sadd(self.k("total"), uid)
            await self.reply(m, "⋆ مرحبا بك في صانع بوتات حمايه المجاني💡.\n⋆ قم بتنصيب بوت مجاني الان وبحقوقك انت وقناتك ✅.",
                             reply_markup=USER_KEYBOARD)
            return
        if text in CANCEL_WORDS:
            if st:
                self.state.pop(uid, None)
                await self.reply(m, "• تم الغاء امر صناعه البوت")
            return
        if st and st.get("mode") == "make_token" and text:
            await self._make_token(c, m, text, public=True)
            return
        if text == "• صنع بوت":
            mine = r.get(self.k(f"{uid}:my:bot"))
            if mine and self.manager.registry.get(mine):
                await self.reply(m, "• عفوا لديك بوت بالفعل احذفه اولا")
                return
            self.state[uid] = {"mode": "make_token"}
            await self.reply(m, "• ارسل توكن بوتك الان")
            return
        if text == "• حذف البوت":
            mine = r.get(self.k(f"{uid}:my:bot"))
            e = self.manager.registry.get(mine) if mine else None
            if not e or e.get("dev_id") != uid:
                r.delete(self.k(f"{uid}:my:bot"))
                await self.reply(m, "• عفوا لم تصنع اي بوت من قبل")
                return
            await asyncio.to_thread(self.manager.delete, mine)
            r.delete(self.k(f"{uid}:my:bot"))
            await self.reply(m, "• تم حذف البوت بنجاح")
            return


def build_app(cfg):
    factory = Factory(cfg)
    app = Client(
        "factory",
        api_id=int(os.environ.get("API_ID", DEFAULT_API_ID)),
        api_hash=os.environ.get("API_HASH", DEFAULT_API_HASH),
        bot_token=cfg["token"],
        workdir=str(ROOT),
        parse_mode=enums.ParseMode.HTML,
    )

    @app.on_message(filters.private & ~filters.service)
    async def on_message(c, m):
        if not m.from_user or m.from_user.is_bot:
            return
        text = (m.text or "").strip()
        try:
            if factory.is_dev(m.from_user.id):
                await factory.dev_flow(c, m, text)  # المالك والمطورين: اللوحة فقط
                return
            await factory.public_flow(c, m, text)
        except Exception as exc:
            print(f"[factory] handler error: {exc!r}")

    return app, factory


def main():
    cfg = load_config()
    app, factory = build_app(cfg)
    factory.manager.supervise()
    started = factory.manager.reconcile()
    if started:
        print(f"[factory] restarted bots: {', '.join(started)}")
    print(f"Factory is running as @{cfg['username']} (owner {cfg['owner_id']})")
    app.run()


if __name__ == "__main__":
    main()
