# -*- coding: utf-8 -*-
"""
AI image guard - removes violating images using a vision model
(vision judge powered by the Gemini API, same idea as TelegramGuard).

Group commands (المدير وفوق):
  تفعيل فحص الصور / تعطيل فحص الصور
  وضع فحص الصور حذف | كتم | حظر
  حالة فحص الصور
  فحص صورة            (بالرد على صورة - تجربة بدون حذف)
Private commands (Dev فقط):
  ضبط مفتاح الصور <GEMINI_KEY>   ضبط موديل الصور <MODEL>
"""
import logging
from threading import Thread, Timer
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from config import *
from helpers.Ranks import *
from helpers import ai_image
from helpers.botname import strip_botname

log = logging.getLogger("ai_image_guard")

MODES = {"حذف": "delete", "كتم": "mute", "حظر": "ban"}
MODE_AR = {"delete": "حذف فقط", "mute": "حذف + كتم", "ban": "حذف + حظر"}
MAX_FILE = 8 * 1024 * 1024


# ───────────────────────── helpers ─────────────────────────
def _thumb(obj):
    t = getattr(obj, "thumbs", None)
    return t[-1] if t else None


def _pick_file_id(m):
    """Return (file_id, unique_id) of something a vision model can look at."""
    if m.photo:
        return m.photo.file_id, m.photo.file_unique_id
    if m.sticker:
        s = m.sticker
        if not s.is_animated and not s.is_video:
            return s.file_id, s.file_unique_id
        t = _thumb(s)
        return (t.file_id, t.file_unique_id) if t else (None, None)
    for obj in (m.video, m.animation, m.video_note):
        if obj:
            t = _thumb(obj)
            return (t.file_id, t.file_unique_id) if t else (None, None)
    if m.document:
        d = m.document
        if (d.mime_type or "").startswith("image/") and (d.file_size or 0) <= MAX_FILE:
            return d.file_id, d.file_unique_id
        t = _thumb(d)
        return (t.file_id, t.file_unique_id) if t else (None, None)
    return None, None


def _download(c, file_id):
    f = c.download_media(file_id, in_memory=True)
    return bytes(f.getbuffer()) if f else None


def _verdict(c, m, use_cache=True):
    """True/False/None for a message's media. Caches by file_unique_id."""
    fid, uid = _pick_file_id(m)
    if not fid:
        return None
    ck = f"{Dev_Esraa}:aiimg:v:{uid}"
    if use_cache:
        hit = r.get(ck)
        if hit in ("1", "0"):
            return hit == "1"
    data = _download(c, fid)
    if not data:
        return None
    v = ai_image.judge(data, m.caption or "")
    if v is not None:
        r.set(ck, "1" if v else "0", ex=86400)
    return v


def _safe_delete(msg):
    try:
        msg.delete()
    except Exception:
        pass


def _punish(c, m, k, mode):
    cid, uid = m.chat.id, m.from_user.id
    try:
        m.delete()
    except Exception as e:
        log.warning("delete failed chat=%s: %s", cid, e)
        return
    if mode == "mute":
        r.set(f"{uid}:mute:{cid}{Dev_Esraa}", 1)
        r.sadd(f"{cid}:listMUTE:{Dev_Esraa}", uid)
    elif mode == "ban":
        try:
            c.ban_chat_member(cid, uid)
        except Exception as e:
            log.warning("ban failed chat=%s: %s", cid, e)
    action = MODE_AR.get(mode, MODE_AR["delete"])
    try:
        note = c.send_message(
            cid,
            f"{k} تم حذف صورة مخالفة من {m.from_user.mention}\n"
            f"{k} الاجراء ↞ {action}",
        )
        Timer(15, lambda: _safe_delete(note)).start()
    except Exception:
        pass


# ───────────────────────── media handler ─────────────────────────
MEDIA = (filters.photo | filters.video | filters.animation | filters.sticker
         | filters.document | filters.video_note)


@Client.on_message(filters.group & MEDIA, group=-39)
@Client.on_edited_message(filters.group & MEDIA, group=-39)
def aiImageHandler(c, m):
    if not m.from_user or m.from_user.is_bot:
        return
    Thread(target=aiImageFunc, args=(c, m)).start()


def aiImageFunc(c, m):
    try:
        if not r.get(f"{m.chat.id}:enable:{Dev_Esraa}"):
            return
        if not r.get(f"{m.chat.id}:aiImg:{Dev_Esraa}"):
            return
        if admin_pls(m.from_user.id, m.chat.id):  # ranked staff are never judged
            return
        v = _verdict(c, m)
        if v is True:
            k = r.get(f"{Dev_Esraa}:botkey")
            mode = r.get(f"{m.chat.id}:aiImgMode:{Dev_Esraa}") or "delete"
            _punish(c, m, k, mode)
            log.info("violating image removed chat=%s user=%s mode=%s",
                     m.chat.id, m.from_user.id, mode)
    except Exception as e:
        log.warning("aiImageFunc error: %s", e)


# ───────────────────────── command handler ─────────────────────────
@Client.on_message(filters.text & (filters.group | filters.private), group=38)
def aiImageCmdHandler(c, m):
    if not m.from_user:
        return
    k = r.get(f"{Dev_Esraa}:botkey")
    Thread(target=aiImageCmdFunc, args=(c, m, k)).start()


def aiImageCmdFunc(c, m, k):
    text = m.text
    name = r.get(f"{Dev_Esraa}:BotName") if r.get(f"{Dev_Esraa}:BotName") else "ماكس"
    text = strip_botname(text, name).strip()
    uid, cid = m.from_user.id, m.chat.id

    # ---- private: developer config (keeps the API key out of groups) ----
    if m.chat.type == ChatType.PRIVATE:
        for cmd, key in (("ضبط مفتاح الصور ", "key"),
                         ("ضبط موديل الصور ", "model")):
            if text.startswith(cmd):
                if not dev_pls(uid, cid):
                    return m.reply(f"{k} الامر يخص ( Myth🎖️ وفوق ) بس")
                val = text[len(cmd):].strip()
                if not val:
                    return m.reply(f"{k} اكتب القيمة بعد الامر")
                r.set(f"{Dev_Esraa}:aiimg:{key}", val)
                if key == "key":
                    _safe_delete(m)  # do not leave the key sitting in chat
                    return c.send_message(cid, f"{k} تم حفظ المفتاح وحذفت رسالتك")
                return m.reply(f"{k} تم الحفظ ✅")
        return

    # ---- group commands ----
    if not r.get(f"{cid}:enable:{Dev_Esraa}"):
        return
    if r.get(f"{uid}:mute:{cid}{Dev_Esraa}") or r.get(f"{uid}:mute:{Dev_Esraa}"):
        return

    if text == "تفعيل فحص الصور":
        if not mod_pls(uid, cid):
            return m.reply(f"{k} عذراً الامر يخص ↤〖 المدير 〗فقط .")
        if not ai_image.get_cfg()["key"]:
            return m.reply(f"{k} ما فيه مفتاح Gemini. الـ Dev يضبطه من الخاص:\nضبط مفتاح الصور KEY")
        if r.get(f"{cid}:aiImg:{Dev_Esraa}"):
            return m.reply(f"{k} فحص الصور مفعل من قبل")
        r.set(f"{cid}:aiImg:{Dev_Esraa}", 1)
        return m.reply(f"{k} فعلت فحص الصور بالذكاء الاصطناعي ✅\n{k} لازم البوت يكون مشرف (حذف الرسائل)")

    if text == "تعطيل فحص الصور":
        if not mod_pls(uid, cid):
            return m.reply(f"{k} عذراً الامر يخص ↤〖 المدير 〗فقط .")
        if not r.get(f"{cid}:aiImg:{Dev_Esraa}"):
            return m.reply(f"{k} فحص الصور معطل من قبل")
        r.delete(f"{cid}:aiImg:{Dev_Esraa}")
        return m.reply(f"{k} عطلت فحص الصور")

    if text.startswith("وضع فحص الصور "):
        if not mod_pls(uid, cid):
            return m.reply(f"{k} عذراً الامر يخص ↤〖 المدير 〗فقط .")
        word = text.replace("وضع فحص الصور ", "", 1).strip()
        if word not in MODES:
            return m.reply(f"{k} الاوضاع: حذف | كتم | حظر")
        r.set(f"{cid}:aiImgMode:{Dev_Esraa}", MODES[word])
        return m.reply(f"{k} صار الاجراء ↞ {MODE_AR[MODES[word]]}")

    if text == "حالة فحص الصور":
        if not admin_pls(uid, cid):
            return m.reply(f"{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .")
        on = "مفعل ✅" if r.get(f"{cid}:aiImg:{Dev_Esraa}") else "معطل ❌"
        mode = MODE_AR[r.get(f"{cid}:aiImgMode:{Dev_Esraa}") or "delete"]
        has_key = "موجود" if ai_image.get_cfg()["key"] else "ناقص"
        return m.reply(f"{k} فحص الصور ↞ {on}\n{k} الاجراء ↞ {mode}\n{k} مفتاح Gemini ↞ {has_key}")

    if text == "فحص صورة" and m.reply_to_message:
        if not mod_pls(uid, cid):
            return m.reply(f"{k} عذراً الامر يخص ↤〖 المدير 〗فقط .")
        v = _verdict(c, m.reply_to_message, use_cache=False)
        if v is None:
            return m.reply(f"{k} ما قدرت احكم (مفتاح ناقص أو خطأ API أو الرسالة ما فيها صورة)")
        res = "مخالفة ❌" if v else "سليمة ✅"
        return m.reply(f"{k} النتيجة ↞ {res}")
