# مضاد الوهمي (مضاد الغارات)
# الأوامر:  تفعيل مضاد الوهمي  |  تعطيل مضاد الوهمي   (للادمن وفوق)
# اذا دخل عدد كبير من الأعضاء خلال وقت قصير (RAID_JOINS خلال RAID_WINDOW ثانية):
#   - يدخل القروب في وضع الطوارئ لمدة RAID_MINUTES دقيقة
#   - ينحظر الداخلين خلال الغارة، وكل عضو جديد يدخل اثناء الطوارئ ينحظر مؤقتاً
#   - الحظر مؤقت ويرفع تلقائياً بعد انتهاء المدة
# لا يحسب: الرتب من "مميز" وفوق، والبوتات، ومن اضافه ادمن.
import asyncio
import os
import time
from datetime import datetime, timedelta

from pyrogram import Client, filters

from config import r, Dev_Esraa
from helpers.Ranks import admin_pls, pre_pls

JOINS = int(os.environ.get("RAID_JOINS", "30"))
WINDOW = int(os.environ.get("RAID_WINDOW", "30"))
MINUTES = int(os.environ.get("RAID_MINUTES", "10"))


def _enable_key(chat_id):
    return f"{chat_id}:enableAntiRaid:{Dev_Esraa}"


def _mode_key(chat_id):
    return f"{Dev_Esraa}:raidMode:{chat_id}"


def _joins_key(chat_id):
    return f"{Dev_Esraa}:raidJoins:{chat_id}"


async def _temp_ban(c, chat_id, user_id):
    try:
        await c.ban_chat_member(
            chat_id, user_id, until_date=datetime.now() + timedelta(minutes=MINUTES)
        )
        return True
    except Exception:
        return False  # البوت ما عنده صلاحية الحظر


async def _end_notice(c, chat_id, k):
    await asyncio.sleep(MINUTES * 60 + 2)
    if r.get(_enable_key(chat_id)) and not r.get(_mode_key(chat_id)):
        try:
            await c.send_message(chat_id, f"{k} انتهى وضع الطوارئ، رجع الدخول طبيعي")
        except Exception:
            pass


@Client.on_message(filters.group & filters.text & filters.regex(r"^(تفعيل|تعطيل) مضاد الوهمي$"), group=43)
async def antiraid_toggle(c, m):
    if not r.get(f"{m.chat.id}:enable:{Dev_Esraa}") or not m.from_user:
        return
    k = r.get(f"{Dev_Esraa}:botkey")
    if not admin_pls(m.from_user.id, m.chat.id):
        return await m.reply(f"{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .")
    enabled = r.get(_enable_key(m.chat.id))
    if m.text.startswith("تفعيل"):
        if enabled:
            return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} مضاد الوهمي مفعل من قبل")
        r.set(_enable_key(m.chat.id), 1)
        return await m.reply(
            f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت مضاد الوهمي\n"
            f"{k} اذا دخل {JOINS} عضو خلال {WINDOW} ثانية، ينحظر الداخلين {MINUTES} دقيقة.\n"
            f"{k} تأكد ان البوت ادمن وعنده صلاحية حظر الأعضاء."
        )
    if not enabled:
        return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} مضاد الوهمي معطل من قبل")
    r.delete(_enable_key(m.chat.id))
    r.delete(_mode_key(m.chat.id))
    r.delete(_joins_key(m.chat.id))
    return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت مضاد الوهمي")


@Client.on_message(filters.group & filters.new_chat_members, group=29)
async def antiraid_join(c, m):
    chat_id = m.chat.id
    if not r.get(_enable_key(chat_id)) or not r.get(f"{chat_id}:enable:{Dev_Esraa}"):
        return
    k = r.get(f"{Dev_Esraa}:botkey")

    # عضو اضافه ادمن: ما نحسبه
    added_by_admin = bool(m.from_user and admin_pls(m.from_user.id, chat_id))

    for member in m.new_chat_members:
        if member.is_bot or pre_pls(member.id, chat_id):
            continue
        if added_by_admin and m.from_user.id != member.id:
            continue

        # أثناء الطوارئ: حظر مؤقت مباشر
        if r.get(_mode_key(chat_id)):
            await _temp_ban(c, chat_id, member.id)
            continue

        now = time.time()
        jk = _joins_key(chat_id)
        r.zadd(jk, {str(member.id): now})
        recent = r.zrangebyscore(jk, now - WINDOW, now)
        if len(recent) < JOINS:
            continue

        # بدأت الغارة
        r.set(_mode_key(chat_id), 1, ex=MINUTES * 60)
        r.delete(jk)
        banned = 0
        for uid in recent:
            if await _temp_ban(c, chat_id, int(uid)):
                banned += 1
        await m.reply(
            f"{k} ⚠️ تم اكتشاف هجوم وهمي ({len(recent)} عضو خلال {WINDOW} ثانية)\n"
            f"{k} تم حظر {banned} منهم، وكل من يدخل خلال {MINUTES} دقيقة ينحظر مؤقتاً."
        )
        asyncio.create_task(_end_notice(c, chat_id, k))
