# كابتشا للأعضاء الجدد (نسخة مطورة من "التحقق")
# الأوامر:  تفعيل الكابتشا  |  تعطيل الكابتشا   (للادمن وفوق)
# - العضو الجديد يتقيد ويجيه سؤال جمع بأزرار
# - عنده وقت محدد (CAPTCHA_SECONDS) ومحاولتين، وإذا فشل أو خلص الوقت ينطرد
# - المؤقت محفوظ بـ Redis فيكمل حتى لو البوت انعاد تشغيله
import asyncio
import json
import os
import random
import time

from pyrogram import Client, filters
from pyrogram.types import ChatPermissions, InlineKeyboardButton, InlineKeyboardMarkup

from config import r, Dev_Esraa
from helpers.Ranks import admin_pls, pre_pls

SECONDS = int(os.environ.get("CAPTCHA_SECONDS", "120"))
MAX_TRIES = int(os.environ.get("CAPTCHA_TRIES", "2"))
PENDING_Z = f"{Dev_Esraa}:capPending"

_sweeper_started = False


def _enable_key(chat_id):
    return f"{chat_id}:enableCaptcha:{Dev_Esraa}"


def _data_key(chat_id, user_id):
    return f"{Dev_Esraa}:cap:{chat_id}:{user_id}"


def _make_challenge(user_id):
    a, b = random.randint(1, 9), random.randint(1, 9)
    answer = a + b
    options = {answer}
    while len(options) < 4:
        options.add(max(1, answer + random.choice([-3, -2, -1, 1, 2, 3])))
    options = sorted(options)
    random.shuffle(options)
    buttons = [InlineKeyboardButton(str(o), callback_data=f"cap:{user_id}:{o}") for o in options]
    return f"{a} + {b} = ؟", answer, InlineKeyboardMarkup([buttons[:2], buttons[2:]])


async def _kick(c, chat_id, user_id, msg_id=None):
    try:
        await c.ban_chat_member(chat_id, user_id)
        await c.unban_chat_member(chat_id, user_id)  # طرد وليس حظر
    except Exception:
        pass
    if msg_id:
        try:
            await c.delete_messages(chat_id, msg_id)
        except Exception:
            pass


def _clear(chat_id, user_id, msg_id):
    r.zrem(PENDING_Z, f"{chat_id}:{user_id}:{msg_id}")
    r.delete(_data_key(chat_id, user_id))


async def _sweeper(c):
    while True:
        try:
            for member in r.zrangebyscore(PENDING_Z, 0, time.time()):
                chat_id, user_id, msg_id = (int(x) for x in member.split(":"))
                _clear(chat_id, user_id, msg_id)
                await _kick(c, chat_id, user_id, msg_id)
        except Exception as e:
            print(f"[captcha] sweeper error: {e}")
        await asyncio.sleep(10)


def _ensure_sweeper(c):
    global _sweeper_started
    if not _sweeper_started:
        _sweeper_started = True
        asyncio.get_event_loop().create_task(_sweeper(c))


@Client.on_message(filters.group, group=90)
async def captcha_boot(c, m):
    _ensure_sweeper(c)  # يشغل المؤقت بعد اي رسالة، حتى بعد اعادة التشغيل


@Client.on_message(filters.group & filters.text & filters.regex(r"^(تفعيل|تعطيل) الكابتشا$"), group=42)
async def captcha_toggle(c, m):
    if not r.get(f"{m.chat.id}:enable:{Dev_Esraa}") or not m.from_user:
        return
    k = r.get(f"{Dev_Esraa}:botkey")
    if not admin_pls(m.from_user.id, m.chat.id):
        return await m.reply(f"{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .")
    if m.text.startswith("تفعيل"):
        r.set(_enable_key(m.chat.id), 1)
        r.delete(f"{m.chat.id}:enableVerify:{Dev_Esraa}")  # نمنع التحقق القديم عشان ما يتكرر السؤال
        return await m.reply(
            f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الكابتشا\n"
            f"{k} تأكد ان البوت ادمن وعنده صلاحية تقييد الأعضاء وحذف الرسائل."
        )
    r.delete(_enable_key(m.chat.id))
    return await m.reply(f"{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الكابتشا")


@Client.on_message(filters.group & filters.new_chat_members, group=30)
async def captcha_join(c, m):
    _ensure_sweeper(c)
    if not r.get(_enable_key(m.chat.id)) or not r.get(f"{m.chat.id}:enable:{Dev_Esraa}"):
        return
    k = r.get(f"{Dev_Esraa}:botkey")
    for member in m.new_chat_members:
        if member.is_bot or pre_pls(member.id, m.chat.id):
            continue
        try:
            await c.restrict_chat_member(m.chat.id, member.id, ChatPermissions(can_send_messages=False))
        except Exception:
            continue  # البوت مو ادمن أو ما عنده صلاحية
        question, answer, markup = _make_challenge(member.id)
        msg = await m.reply(
            f"{k} اهلاً {member.mention}\n"
            f"{k} عشان نتأكد انك شخص حقيقي حل هذي العملية خلال {SECONDS} ثانية:\n\n"
            f"{question}",
            reply_markup=markup,
        )
        r.set(
            _data_key(m.chat.id, member.id),
            json.dumps({"answer": answer, "tries": 0, "msg_id": msg.id}),
            ex=SECONDS + 600,
        )
        r.zadd(PENDING_Z, {f"{m.chat.id}:{member.id}:{msg.id}": time.time() + SECONDS})


@Client.on_callback_query(filters.regex(r"^cap:\d+:\d+$"), group=-3)
async def captcha_answer(c, q):
    _, uid, value = q.data.split(":")
    uid, value = int(uid), int(value)
    chat_id = q.message.chat.id
    if q.from_user.id != uid:
        return await q.answer("هذا التحقق مو لك", show_alert=True)

    raw = r.get(_data_key(chat_id, uid))
    if not raw:
        return await q.answer("انتهى وقت التحقق", show_alert=True)
    data = json.loads(raw)
    msg_id = data["msg_id"]

    if value == data["answer"]:
        _clear(chat_id, uid, msg_id)
        try:
            chat = await c.get_chat(chat_id)
            perms = chat.permissions or ChatPermissions(
                can_send_messages=True,
                can_send_media_messages=True,
                can_send_other_messages=True,
                can_send_polls=True,
                can_add_web_page_previews=True,
                can_invite_users=True,
            )
            await c.restrict_chat_member(chat_id, uid, perms)
        except Exception:
            return await q.answer("صار خطأ، كلم احد المشرفين", show_alert=True)
        await q.answer("✅ تم التحقق، نورت القروب")
        try:
            await q.message.delete()
        except Exception:
            pass
        return

    data["tries"] += 1
    if data["tries"] >= MAX_TRIES:
        _clear(chat_id, uid, msg_id)
        await q.answer("❌ إجابة خاطئة، تم طردك", show_alert=True)
        return await _kick(c, chat_id, uid, msg_id)

    question, answer, markup = _make_challenge(uid)
    data["answer"] = answer
    r.set(_data_key(chat_id, uid), json.dumps(data), ex=SECONDS + 600)
    await q.answer(f"❌ إجابة خاطئة، باقي لك {MAX_TRIES - data['tries']} محاولة", show_alert=True)
    k = r.get(f"{Dev_Esraa}:botkey")
    try:
        await q.message.edit_text(
            f"{k} عشان نتأكد انك شخص حقيقي حل هذي العملية:\n\n{question}",
            reply_markup=markup,
        )
    except Exception:
        pass
