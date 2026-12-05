# حماية الصور بالذكاء الاصطناعي (Claude Vision)
# الأوامر:  قفل الصور الذكي  |  فتح الصور الذكي   (للمالك وفوق)
# المتطلب:  متغير البيئة ANTHROPIC_API_KEY
import asyncio
import os
import time
from datetime import datetime, timedelta

from pyrogram import Client, filters
from pyrogram.types import ChatPermissions

from config import r, Dev_Esraa
from helpers.Ranks import owner_pls, pre_pls
from helpers import ai_guard

API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
STRIKES_LIMIT = int(os.environ.get("AI_GUARD_STRIKES", "3"))
MUTE_HOURS = int(os.environ.get("AI_GUARD_MUTE_HOURS", "24"))
RATE_PER_MINUTE = int(os.environ.get("AI_GUARD_RATE", "20"))
MAX_BYTES = 10 * 1024 * 1024

_warned_no_key = False


def _key(chat_id):
    return f"{chat_id}:lockAIImg:{Dev_Esraa}"


def _pick_target(m):
    """يرجع (file_id, unique_id) للصورة أو المصغرة. يرجع None لو ما فيه شي يستاهل الفحص."""
    if m.photo:
        if m.photo.file_size and m.photo.file_size > MAX_BYTES:
            return None
        return m.photo.file_id, m.photo.file_unique_id
    if m.document and (m.document.mime_type or "").startswith("image/"):
        if m.document.file_size and m.document.file_size > MAX_BYTES:
            return None
        return m.document.file_id, m.document.file_unique_id
    media = m.sticker or m.video or m.animation or m.video_note or m.document
    thumbs = getattr(media, "thumbs", None) if media else None
    if thumbs:
        return thumbs[0].file_id, thumbs[0].file_unique_id
    return None


def _rate_ok(chat_id):
    key = f"{Dev_Esraa}:aiRate:{chat_id}"
    n = r.incr(key)
    if n == 1:
        r.expire(key, 60)
    return n <= RATE_PER_MINUTE


async def _delete_later(msg, seconds=20):
    await asyncio.sleep(seconds)
    try:
        await msg.delete()
    except Exception:
        pass


@Client.on_message(filters.group & filters.text & filters.regex(r"^(قفل|فتح) الصور الذكي$"), group=41)
async def ai_images_toggle(c, m):
    if not r.get(f"{m.chat.id}:enable:{Dev_Esraa}") or not m.from_user:
        return
    k = r.get(f"{Dev_Esraa}:botkey")
    if not owner_pls(m.from_user.id, m.chat.id):
        return await m.reply(f"{k} عذراً الامر يخص ↤〖 المالك 〗فقط .")
    if m.text.startswith("قفل"):
        if not API_KEY:
            return await m.reply(f"{k} ما اقدر اقفله، مفتاح الذكاء الاصطناعي (ANTHROPIC_API_KEY) غير مضبوط عند مطور البوت.")
        r.set(_key(m.chat.id), 1)
        return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت حماية الصور بالذكاء الاصطناعي")
    r.delete(_key(m.chat.id))
    return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت حماية الصور بالذكاء الاصطناعي")


@Client.on_message(
    filters.group & (filters.photo | filters.sticker | filters.animation | filters.video | filters.video_note | filters.document),
    group=40,
)
async def ai_images_scan(c, m):
    global _warned_no_key
    if not r.get(_key(m.chat.id)) or not r.get(f"{m.chat.id}:enable:{Dev_Esraa}"):
        return
    if not API_KEY:
        if not _warned_no_key:
            print("[ai_guard] ANTHROPIC_API_KEY غير مضبوط، الفحص متوقف")
            _warned_no_key = True
        return

    sender_id = m.from_user.id if m.from_user else (m.sender_chat.id if m.sender_chat else None)
    if sender_id is None or pre_pls(sender_id, m.chat.id):
        return

    target = _pick_target(m)
    if not target:
        return
    file_id, unique_id = target

    cache_key = f"{Dev_Esraa}:aiScan:{unique_id}"
    cached = r.get(cache_key)
    if cached is not None:
        bad = cached.startswith("bad:")
        category = cached.split(":", 1)[1] if bad else None
    else:
        if not _rate_ok(m.chat.id):
            return
        try:
            buf = await c.download_media(file_id, in_memory=True)
            jpeg = ai_guard.prepare_image(buf.getvalue())
        except Exception as e:
            print(f"[ai_guard] download error: {e}")
            return
        if not jpeg:
            return
        verdict = await ai_guard.classify(jpeg, API_KEY)
        if verdict is None:
            return  # خطأ بالـ API: ما نحذف شي
        bad = ai_guard.is_violation(verdict)
        category = verdict["category"] if bad else None
        r.set(cache_key, f"bad:{category}" if bad else "ok", ex=7 * 86400)

    if not bad:
        return

    try:
        await m.delete()
    except Exception:
        return  # البوت ما عنده صلاحية الحذف

    k = r.get(f"{Dev_Esraa}:botkey")
    label = ai_guard.CATEGORIES.get(category, "محتوى مخالف")
    user_key = f"{Dev_Esraa}:aiStrike:{m.chat.id}:{sender_id}"
    strikes = r.incr(user_key)
    r.expire(user_key, 86400)
    mention = m.from_user.mention if m.from_user else (m.sender_chat.title if m.sender_chat else "")

    text = (
        f"{k} المستخدم ↤ {mention}\n"
        f"{k} تم حذف رسالتك بسبب {label} .\n"
        f"{k} المخالفات ↤ {strikes}/{STRIKES_LIMIT}"
    )
    if strikes >= STRIKES_LIMIT and m.from_user:
        try:
            await c.restrict_chat_member(
                m.chat.id,
                m.from_user.id,
                ChatPermissions(can_send_messages=False),
                until_date=datetime.now() + timedelta(hours=MUTE_HOURS),
            )
            r.delete(user_key)
            text += f"\n{k} تم كتمه {MUTE_HOURS} ساعة لتكرار المخالفة."
        except Exception:
            pass
    notice = await c.send_message(m.chat.id, text)
    asyncio.create_task(_delete_later(notice))
