# -*- coding: utf-8 -*-
"""
ادارة مضافة من MAIKL:
 • الاشتراك الاجباري (للمجموعة وللبوت)
 • ضع لقب (لقب المشرف)
 • القفل التلقائي (قفل الدردشة بوقت)
 • المسح التلقائي (نفس نظام التنظيف الموجود)
 • تاك للكل / تاك بالايموجي
 • الاذاعة بالتوجيه / بالتثبيت
"""
import glob, json, os, random, re, time, traceback
from threading import Thread, Lock
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from config import *
from helpers.Ranks import *
from helpers.extra_common import *
from builtins import list

# ======================= الاشتراك الاجباري =======================
def fsub_key(cid):
    return f'{cid}:fsub:{Dev_Esraa}'


def fsub_off_key(cid):
    return f'{cid}:fsubOff:{Dev_Esraa}'


BOT_FSUB = f'{Dev_Esraa}:botFsub'
BOT_FSUB_OFF = f'{Dev_Esraa}:botFsubOff'


def parse_channel(s):
    s = (s or '').strip()
    mt = re.match(r'^(?:https?://)?(?:t\.me/|telegram\.me/)?@?([A-Za-z][A-Za-z0-9_]{3,})/?$', s)
    if mt:
        return '@' + mt.group(1)
    if re.fullmatch(r'-100\d{5,}', s):
        return int(s)
    return None


def check_channel(c, ch):
    """يتأكد ان البوت مشرف بالقناة (لازم عشان يقدر يتحقق من الاعضاء). يرجع (ok, title, link)"""
    chat = c.get_chat(ch)
    me = c.get_chat_member(chat.id, 'me')
    if me.status not in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER):
        return False, chat.title, None
    link = f'https://t.me/{chat.username}' if chat.username else getattr(chat, 'invite_link', None)
    return True, chat.title, link


def is_member(c, ch, uid):
    """True / False ، و None لو ما قدرنا نتحقق (ما نمنع احد وقت الخطأ)"""
    try:
        mem = c.get_chat_member(ch, uid)
    except errors.UserNotParticipant:
        return False
    except Exception:
        return None
    if mem.status in (ChatMemberStatus.LEFT, ChatMemberStatus.BANNED):
        return False
    if mem.status == ChatMemberStatus.RESTRICTED and getattr(mem, 'is_member', True) is False:
        return False
    return True


def subscribed(c, ch, uid):
    ck = f'{Dev_Esraa}:fsubOK:{ch}:{uid}'
    if r.get(ck):
        return True
    res = is_member(c, ch, uid)
    if res is None:
        return True
    if res:
        r.set(ck, 1, ex=120)
    return res


def join_markup(c, ch):
    try:
        chat = c.get_chat(ch)
        link = f'https://t.me/{chat.username}' if chat.username else chat.invite_link
        title = chat.title or 'القناة'
    except Exception:
        link, title = None, 'القناة'
    if not link:
        return None, title
    return InlineKeyboardMarkup([[InlineKeyboardButton(f'اشترك في {title}', url=link)]]), title


_cmd_cache = {}


def known_commands():
    """يجمع اوامر البوت من ملفات البلقنات (لمنع غير المشتركين من استخدامها فقط، مو من الكلام العادي)"""
    if _cmd_cache:
        return _cmd_cache['exact'], _cmd_cache['prefix']
    exact, prefix = set(), set()
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '*.py')):
        try:
            s = open(f, encoding='utf8').read()
        except Exception:
            continue
        for mt in re.finditer(r"text\s*==\s*(?:'([^'\n]{2,40})'|\"([^\"\n]{2,40})\")", s):
            exact.add(norm(mt.group(1) or mt.group(2)))
        for mt in re.finditer(r"text(?:\.lower\(\))?\s+in\s+[\[\(]([^\]\)]{2,400})[\]\)]", s):
            for x in re.findall(r"'([^'\n]{2,40})'|\"([^\"\n]{2,40})\"", mt.group(1)):
                exact.add(norm(x[0] or x[1]))
        for mt in re.finditer(r"startswith\(\s*(?:'([^'\n]{2,30})'|\"([^\"\n]{2,30})\")", s):
            p = norm((mt.group(1) or mt.group(2)))
            if p.strip():
                prefix.add(p)
    exact = {x for x in exact if re.search(r'[\u0600-\u06FFA-Za-z]', x)}
    _cmd_cache['exact'], _cmd_cache['prefix'] = exact, prefix
    return exact, prefix


def looks_like_command(text):
    t = norm(text)
    exact, prefix = known_commands()
    return t in exact or any(t.startswith(p) for p in prefix)


@Client.on_message((filters.group | filters.private) & ~filters.service, group=-9)
def subGuard(c, m):
    """يمنع غير المشتركين: (1) اشتراك المجموعة: يمسح رسائلهم  (2) اشتراك البوت: يمنع الاوامر"""
    if not m.from_user or m.from_user.is_bot:
        return
    uid = m.from_user.id
    # ---------- اشتراك البوت ----------
    bch = r.get(BOT_FSUB)
    if bch and not r.get(BOT_FSUB_OFF):
        bch = int(bch) if re.fullmatch(r'-?\d+', bch) else bch
        if m.chat.type == ChatType.PRIVATE:
            t = (m.text or '').strip()
            guard = t == '/start' and not dev_pls(uid, uid)
        else:
            guard = bool(m.text) and r.get(f'{m.chat.id}:enable:{Dev_Esraa}') and not admin_pls(uid, m.chat.id) \
                    and looks_like_command(m.text)
        if guard and not subscribed(c, bch, uid):
            if not r.get(f'{Dev_Esraa}:botFsubWarn:{m.chat.id}:{uid}'):
                r.set(f'{Dev_Esraa}:botFsubWarn:{m.chat.id}:{uid}', 1, ex=20)
                kb, title = join_markup(c, bch)
                m.reply('• عليك الاشتراك في قناة البوت لاستخدام الاوامر', reply_markup=kb)
            m.stop_propagation()
    # ---------- اشتراك المجموعة ----------
    if m.chat.type == ChatType.PRIVATE:
        return
    cid = m.chat.id
    ch = r.get(fsub_key(cid))
    if not ch or r.get(fsub_off_key(cid)) or not r.get(f'{cid}:enable:{Dev_Esraa}'):
        return
    if admin_pls(uid, cid):
        return
    ch = int(ch) if re.fullmatch(r'-?\d+', ch) else ch
    if subscribed(c, ch, uid):
        return
    try:
        m.delete()
    except Exception:
        pass
    if not r.get(f'{Dev_Esraa}:fsubWarn:{cid}:{uid}'):
        r.set(f'{Dev_Esraa}:fsubWarn:{cid}:{uid}', 1, ex=30)
        kb, title = join_markup(c, ch)
        c.send_message(cid, f'• {m.from_user.mention} عليك الاشتراك في قناة المجموعة اولاً عشان تقدر تتكلم', reply_markup=kb)
    m.stop_propagation()


def handle_sub_commands(c, m, text, k):
    uid, cid = m.from_user.id, m.chat.id
    nt = norm(text)
    in_group = m.chat.type != ChatType.PRIVATE

    # ---------- اشتراك البوت (للمطور) ----------
    mt = re.match(r'^(?:ضع|وضع) اشتراك البوت (.+)$', nt)
    if mt:
        if not dev2_pls(uid, cid):
            return True
        ch = parse_channel(text.split(None, 3)[3])
        if not ch:
            m.reply(f'{k} ارسل يوزر القناة مثل : `ضع اشتراك البوت @channel`')
            return True
        try:
            ok, title, link = check_channel(c, ch)
        except Exception:
            m.reply(f'{k} ما قدرت اوصل للقناة، تأكد من اليوزر وان البوت مشرف فيها')
            return True
        if not ok:
            m.reply(f'{k} لازم ارفع البوت مشرف في القناة ( {title} ) عشان اقدر اتحقق من المشتركين')
            return True
        r.set(BOT_FSUB, str(ch))
        r.delete(BOT_FSUB_OFF)
        m.reply(f'{k} تم تفعيل اشتراك البوت على ( {title} )')
        return True
    if nt in ('تعطيل اشتراك البوت', 'تفعيل اشتراك البوت', 'مسح اشتراك البوت', 'اشتراك البوت'):
        if not dev2_pls(uid, cid):
            return True
        ch = r.get(BOT_FSUB)
        if nt == 'اشتراك البوت':
            st = 'مفعل' if ch and not r.get(BOT_FSUB_OFF) else 'معطل'
            m.reply(f'{k} اشتراك البوت : {st}\n{k} القناة : {ch or "ما فيه"}')
        elif nt == 'تعطيل اشتراك البوت':
            r.set(BOT_FSUB_OFF, 1)
            m.reply(f'{k} تم تعطيل اشتراك البوت')
        elif nt == 'تفعيل اشتراك البوت':
            if not ch:
                m.reply(f'{k} حدد القناة اولاً : `ضع اشتراك البوت @channel`')
            else:
                r.delete(BOT_FSUB_OFF)
                m.reply(f'{k} تم تفعيل اشتراك البوت')
        else:
            r.delete(BOT_FSUB)
            m.reply(f'{k} تم مسح قناة اشتراك البوت')
        return True

    # ---------- اشتراك المجموعة ----------
    if not in_group:
        return False
    mt = re.match(r'^(?:(?:ضع|وضع) اشتراك اجباري|تغيير الاشتراك الاجباري|تغير الاشتراك الاجباري) (.+)$', nt)
    if mt:
        if not mod_pls(uid, cid):
            m.reply(f'{k} هذا الامر يخص ↤〖 المدير 〗فما فوق')
            return True
        ch = parse_channel(text.split(None, 3)[3] if nt.startswith(('ضع', 'وضع')) else text.split(None, 2)[2])
        if not ch:
            m.reply(f'{k} ارسل يوزر القناة مثل : `ضع اشتراك اجباري @channel`')
            return True
        try:
            ok, title, link = check_channel(c, ch)
        except Exception:
            m.reply(f'{k} ما قدرت اوصل للقناة، تأكد من اليوزر وان البوت مشرف فيها')
            return True
        if not ok:
            m.reply(f'{k} لازم ارفع البوت مشرف في القناة ( {title} ) عشان اقدر اتحقق من المشتركين')
            return True
        r.set(fsub_key(cid), str(ch))
        r.delete(fsub_off_key(cid))
        m.reply(f'{k} تم تفعيل الاشتراك الاجباري على ( {title} )\n{k} اللي مو مشترك بتنمسح رسايله')
        return True
    if nt in ('تفعيل الاشتراك الاجباري', 'تعطيل الاشتراك الاجباري', 'مسح الاشتراك الاجباري', 'الاشتراك الاجباري'):
        if not mod_pls(uid, cid):
            m.reply(f'{k} هذا الامر يخص ↤〖 المدير 〗فما فوق')
            return True
        ch = r.get(fsub_key(cid))
        if nt == 'الاشتراك الاجباري':
            if not ch:
                m.reply(f'{k} مافيه اشتراك اجباري، حدده بـ `ضع اشتراك اجباري @channel`')
            else:
                st = 'معطل' if r.get(fsub_off_key(cid)) else 'مفعل'
                m.reply(f'{k} الاشتراك الاجباري ( {st} ) على : {ch}')
        elif nt == 'تعطيل الاشتراك الاجباري':
            r.set(fsub_off_key(cid), 1)
            m.reply(f'{k} تم تعطيل الاشتراك الاجباري')
        elif nt == 'تفعيل الاشتراك الاجباري':
            if not ch:
                m.reply(f'{k} حدد القناة اولاً : `ضع اشتراك اجباري @channel`')
            else:
                r.delete(fsub_off_key(cid))
                m.reply(f'{k} تم تفعيل الاشتراك الاجباري')
        else:
            r.delete(fsub_key(cid)); r.delete(fsub_off_key(cid))
            m.reply(f'{k} تم مسح الاشتراك الاجباري')
        return True
    return False


# ======================= القفل التلقائي =======================
LOCK_KEY = lambda cid: f'{Dev_Esraa}:autolock:{cid}'
LOCK_SET = f'{Dev_Esraa}:autolockChats'
PERM_FIELDS = ['can_send_messages', 'can_send_media_messages', 'can_send_other_messages', 'can_send_polls',
               'can_add_web_page_previews', 'can_change_info', 'can_invite_users', 'can_pin_messages']
DEFAULT_PERMS = {'can_send_messages': True, 'can_send_media_messages': True, 'can_send_other_messages': True,
                 'can_send_polls': True, 'can_add_web_page_previews': True, 'can_invite_users': True}
_sched = {'started': False}
_sched_lock = Lock()


def parse_hhmm(s):
    s = (s or '').translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')).strip()
    mt = re.fullmatch(r'(\d{1,2})(?::(\d{2}))?\s*(ص|م)?', s)
    if not mt:
        return None
    h, mi, ap = int(mt.group(1)), int(mt.group(2) or 0), mt.group(3)
    if ap == 'م' and h < 12:
        h += 12
    if ap == 'ص' and h == 12:
        h = 0
    if h > 23 or mi > 59:
        return None
    return h * 60 + mi


def mins_text(v):
    return f'{int(v) // 60:02d}:{int(v) % 60:02d}'


def in_window(now_min, start, end):
    if start == end:
        return False
    if start < end:
        return start <= now_min < end
    return now_min >= start or now_min < end


def lock_chat(c, cid):
    chat = c.get_chat(cid)
    perms = chat.permissions
    saved = {f: bool(getattr(perms, f, False)) for f in PERM_FIELDS} if perms else dict(DEFAULT_PERMS)
    if not saved.get('can_send_messages'):  # مقفلة اصلاً، لا نحفظ حالة مقفلة ونفتحها بعدين
        saved = dict(DEFAULT_PERMS)
    r.hset(LOCK_KEY(cid), 'saved', json.dumps(saved))
    c.set_chat_permissions(cid, ChatPermissions())
    r.hset(LOCK_KEY(cid), 'state', 'locked')
    c.send_message(cid, '🔒 تم قفل الدردشة تلقائياً\n- راح تنفتح بالوقت المحدد ( ' + mins_text(r.hget(LOCK_KEY(cid), 'end')) + ' )')


def unlock_chat(c, cid, why=''):
    try:
        saved = json.loads(r.hget(LOCK_KEY(cid), 'saved') or '{}') or dict(DEFAULT_PERMS)
    except Exception:
        saved = dict(DEFAULT_PERMS)
    c.set_chat_permissions(cid, ChatPermissions(**{k_: v for k_, v in saved.items() if k_ in PERM_FIELDS}))
    r.hdel(LOCK_KEY(cid), 'state')
    c.send_message(cid, '🔓 تم فتح الدردشة تلقائياً' + why)


def scheduler_loop(c):
    while True:
        try:
            n = now_ksa()
            now_min = n.hour * 60 + n.minute
            for cid in [*r.smembers(LOCK_SET)]:
                cid = int(cid)
                h = r.hgetall(LOCK_KEY(cid))
                if not h:
                    r.srem(LOCK_SET, cid)
                    continue
                locked = h.get('state') == 'locked'
                enabled = h.get('enabled') == '1' and 'start' in h and 'end' in h
                want = enabled and in_window(now_min, int(h['start']), int(h['end']))
                try:
                    if want and not locked:
                        lock_chat(c, cid)
                    elif not want and locked:
                        unlock_chat(c, cid)
                except errors.FloodWait as f:
                    time.sleep(f.value)
                except Exception:
                    # البوت ما عنده صلاحيه / انطرد: لا نكرر المحاولة كل دورة
                    if locked is False and want:
                        r.hset(LOCK_KEY(cid), 'enabled', 0)
        except Exception:
            traceback.print_exc()
        time.sleep(20)


def ensure_scheduler(c):
    with _sched_lock:
        if _sched['started']:
            return
        _sched['started'] = True
    Thread(target=scheduler_loop, args=(c,), daemon=True).start()


def handle_autolock(c, m, text, k):
    uid, cid = m.from_user.id, m.chat.id
    nt = norm(text)
    mt = re.match(r'^(?:ضع|وضع|تعيين|تعين) وقت (?:القفل التلقائي|قفل الدردشه التلقائي|قفل الدردشه|القفل) (.+)$', nt)
    if mt:
        if not mod_pls(uid, cid):
            m.reply(f'{k} هذا الامر يخص ↤〖 المدير 〗فما فوق')
            return True
        rest = mt.group(1).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
        times = [t.strip() for t in re.findall(r'\d{1,2}(?::\d{2})?\s*(?:ص|م)?', rest)]
        a = parse_hhmm(times[0]) if len(times) == 2 else None
        b = parse_hhmm(times[1]) if len(times) == 2 else None
        if a is None or b is None:
            m.reply(f'{k} الصيغة : `ضع وقت القفل 23:00 06:00`\n{k} (الاول وقت القفل والثاني وقت الفتح، بتوقيت السعودية)')
            return True
        if a == b:
            m.reply(f'{k} وقت القفل ووقت الفتح لازم يختلفون')
            return True
        r.hset(LOCK_KEY(cid), mapping={'start': a, 'end': b})
        r.sadd(LOCK_SET, cid)
        m.reply(f'{k} تم تعيين القفل التلقائي\n↤ يقفل : {mins_text(a)}\n↤ يفتح : {mins_text(b)}\n↤ (توقيت السعودية)\n{k} فعله بـ `تفعيل القفل التلقائي`')
        return True
    if nt in ('تفعيل القفل التلقائي', 'تعطيل القفل التلقائي', 'القفل التلقائي'):
        if not mod_pls(uid, cid):
            m.reply(f'{k} هذا الامر يخص ↤〖 المدير 〗فما فوق')
            return True
        h = r.hgetall(LOCK_KEY(cid))
        if nt == 'القفل التلقائي':
            st = 'مفعل' if h.get('enabled') == '1' else 'معطل'
            s_, e_ = (mins_text(h['start']), mins_text(h['end'])) if 'start' in h and 'end' in h else ('غير محدد', 'غير محدد')
            m.reply(f'↤ القفل التلقائي : {st}\n↤ الوقت الان : {now_ksa().strftime("%H:%M")}\n\n↤ وقت القفل » {s_}\n↤ وقت الفتح » {e_}')
        elif nt == 'تفعيل القفل التلقائي':
            if 'start' not in h:
                m.reply(f'{k} حدد الوقت اولاً : `ضع وقت القفل 23:00 06:00`')
            else:
                try:
                    me = c.get_chat_member(cid, 'me')
                    can = getattr(me.privileges, 'can_restrict_members', True) if me.privileges else False
                except Exception:
                    can = True
                if not can:
                    m.reply(f'{k} لازم يكون عندي صلاحية حظر/تقييد الاعضاء عشان اقفل الدردشة')
                else:
                    r.hset(LOCK_KEY(cid), 'enabled', 1)
                    r.sadd(LOCK_SET, cid)
                    m.reply(f'{k} تم تفعيل القفل التلقائي')
        else:
            r.hset(LOCK_KEY(cid), 'enabled', 0)
            m.reply(f'{k} تم تعطيل القفل التلقائي' + ('\n(بتنفتح الدردشة خلال لحظات)' if h.get('state') == 'locked' else ''))
        return True
    return False


# ======================= المسح التلقائي (نفس نظام التنظيف) =======================
def handle_autoclean(m, text, k):
    nt = norm(text)
    if nt not in ('تفعيل المسح التلقائي', 'تعطيل المسح التلقائي', 'المسح التلقائي'):
        return False
    uid, cid = m.from_user.id, m.chat.id
    if not gowner_pls(uid, cid):
        m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        return True
    on = bool(r.hget(Dev_Esraa + str(cid), 'ena-clean'))
    secs = r.hget(Dev_Esraa + str(cid), 'clean-secs') or '60'
    if nt == 'المسح التلقائي':
        m.reply(f'{k} المسح التلقائي : {"مفعل" if on else "معطل"}\n{k} يمسح الوسائط بعد {secs} ثانية\n{k} لتغيير المدة : `وضع وقت التنظيف 120`')
    elif nt == 'تفعيل المسح التلقائي':
        if on:
            m.reply(f'{k} المسح التلقائي مفعل من قبل')
        else:
            r.hset(Dev_Esraa + str(cid), 'ena-clean', 1)
            m.reply(f'{k} تم تفعيل المسح التلقائي (الوسائط تنمسح بعد {secs} ثانية)')
    else:
        if not on:
            m.reply(f'{k} المسح التلقائي معطل من قبل')
        else:
            r.hdel(Dev_Esraa + str(cid), 'ena-clean')
            m.reply(f'{k} تم تعطيل المسح التلقائي')
    return True


# ======================= ضع لقب =======================
def handle_title(c, m, text, k):
    nt = norm(text)
    mt = re.match(r'^(?:ضع|وضع) لقب (.+)$', nt)
    if not mt:
        return False
    uid, cid = m.from_user.id, m.chat.id
    if not owner_pls(uid, cid):
        m.reply(f'{k} هذا الامر يخص ↤〖 المنشئ 〗فما فوق')
        return True
    rest = text.split(None, 2)[2].strip()
    target = None
    if rest.startswith('@') and len(rest.split(None, 1)) == 2:
        uname, title = rest.split(None, 1)
        try:
            target = c.get_users(uname).id
        except Exception:
            m.reply(f'{k} ما لقيت حساب بهالمعرف')
            return True
    elif m.reply_to_message and m.reply_to_message.from_user:
        target, title = m.reply_to_message.from_user.id, rest
    else:
        m.reply(f'{k} الاستخدام : بالرد `ضع لقب الملك` او `ضع لقب @يوزر الملك`')
        return True
    title = title.strip()
    if len(title) > 16:
        m.reply(f'{k} اللقب لين 16 حرف بس')
        return True
    try:
        c.set_administrator_title(cid, target, title)
        m.reply(f'{k} حطيتله لقب : {title}')
    except Exception as e:
        m.reply(f'{k} ما قدرت احط اللقب\n{k} لازم يكون مشرف انا رفعته (استخدم `رفع مشرف`) وعندي صلاحية اضافة مشرفين')
    return True


# ======================= تاك للكل / تاك بالايموجي =======================
EMOJIS = ['😀', '😎', '🥳', '🌹', '⭐', '🔥', '💙', '🍀', '🌸', '🎈', '🦋', '🍉', '🌙', '☀️', '🐼', '🍭', '🎯', '👑', '🌈', '🍓']


def handle_tag(c, m, text, k):
    nt = norm(text)
    mt = re.match(r'^(تاك|تاق|تاج) (للكل|للجميع|بالايموجي|ايموجي|بالايموجيات)(?: (.+))?$', nt)
    if not mt:
        return False
    uid, cid = m.from_user.id, m.chat.id
    emoji = mt.group(2) in ('بالايموجي', 'ايموجي', 'بالايموجيات')
    parts = text.split(None, 2)
    reason = text.split(None, 2)[2].strip() if len(parts) > 2 else ''
    if not admin_pls(uid, cid):
        m.reply(f'{k} هذا الامر يخص〚 الادمن,المدير,المنشئ,Myth 〛فقط')
        return True
    if r.get(f'{cid}:disableALL:{Dev_Esraa}'):
        m.reply('المنشن معطل')
        return True
    if r.get(f'{cid}:inMention:{Dev_Esraa}'):
        return True
    if r.get(f'{cid}:inMentionWAIT:{Dev_Esraa}'):
        m.reply(f'{k} سويت منشن من شوي تعال بعد {tm_left(r.ttl(f"{cid}:inMentionWAIT:{Dev_Esraa}"))}')
        return True
    r.set(f'{cid}:inMention:{Dev_Esraa}', 1, ex=900)  # ex: احتياط لو البوت وقف بنص المنشن
    m.reply(f'{k} بسوي منشن يحلو ، اذا تبي توقفه ارسل `/Cancel` او `ايقاف`')
    users = []
    try:
        for mm in m.chat.get_members(limit=150):
            if mm.user and not mm.user.is_deleted and not mm.user.is_bot:
                users.append(mm.user.mention)
        for i in range(0, len(users), 5):
            if not r.get(f'{cid}:inMention:{Dev_Esraa}'):
                return True
            chunk = users[i:i + 5]
            body = ' , '.join((f'{random.choice(EMOJIS)} {u}' if emoji else u) for u in chunk)
            try:
                c.send_message(cid, f'{reason}\n\n{body}' if reason else body)
            except errors.FloodWait as f:
                time.sleep(f.value)
            time.sleep(1.2)
    finally:
        r.delete(f'{cid}:inMention:{Dev_Esraa}')
        r.set(f'{cid}:inMentionWAIT:{Dev_Esraa}', 1, ex=1200)
    return True


# ======================= المعالج الرئيسي (مجموعات) =======================
@Client.on_message(filters.text & filters.group, group=52)
def adminExtraHandler(c, m):
    Thread(target=adminExtraSafe, args=(c, m)).start()


def adminExtraSafe(c, m):
    try:
        adminExtraFunc(c, m)
    except Exception:
        traceback.print_exc()


def adminExtraFunc(c, m):
    g = gate(m)
    if not g:
        return
    ensure_scheduler(c)
    text, k = g
    if handle_sub_commands(c, m, text, k):
        return
    if handle_autolock(c, m, text, k):
        return
    if handle_autoclean(m, text, k):
        return
    if handle_title(c, m, text, k):
        return
    if handle_tag(c, m, text, k):
        return


# ======================= الاذاعة (بالتوجيه / بالتثبيت) =======================
BC_MODES = {
    'اذاعة بالتوجيه': ('fwdG', 'جروبات', 'forward'),
    'اذاعة بالتوجيه بالخاص': ('fwdP', 'خاص', 'forward'),
    'اذاعة بالتثبيت': ('pinG', 'جروبات', 'pin'),
}


def bc_key(mode, uid):
    return f'{Dev_Esraa}:bc:{mode}:{uid}'


@Client.on_message(filters.private & ~filters.service, group=54)
def broadcastHandler(c, m):
    Thread(target=broadcastSafe, args=(c, m)).start()


def broadcastSafe(c, m):
    try:
        broadcastFunc(c, m)
    except Exception:
        traceback.print_exc()


def broadcastFunc(c, m):
    if not m.from_user:
        return
    uid = m.from_user.id
    if not dev2_pls(uid, uid):
        return
    k = r.get(f'{Dev_Esraa}:botkey') or '•'
    if m.text:
        t = norm(m.text)
        for label, (mode, _, _) in BC_MODES.items():
            if t == norm(label):
                for other in [v[0] for v in BC_MODES.values()]:
                    r.delete(bc_key(other, uid))
                r.set(bc_key(mode, uid), 1, ex=300)
                return m.reply(f'{k} ارسل الاذاعة الحين')
        if handle_sub_commands(c, m, m.text.strip(), k):
            return
    for label, (mode, _, kind) in BC_MODES.items():
        if not r.get(bc_key(mode, uid)):
            continue
        r.delete(bc_key(mode, uid))
        if m.text and m.text.strip() == 'الغاء':
            return m.reply(f'{k} ابشر الغيت كل شي')
        targets = r.smembers(f'enablelist:{Dev_Esraa}') if mode != 'fwdP' else r.smembers(f'{Dev_Esraa}:UsersList')
        rep = m.reply('جار الاذاعة..')
        ok = failed = 0
        for chat in targets:
            try:
                if kind == 'forward':
                    m.forward(int(chat))
                else:
                    sent = m.copy(int(chat))
                    try:
                        c.pin_chat_message(int(chat), sent.id, disable_notification=True)
                    except Exception:
                        pass
                ok += 1
            except errors.FloodWait as f:
                time.sleep(f.value)
            except Exception:
                failed += 1
            time.sleep(0.05)
        return rep.edit(f'{k} اذاعة {label.replace("اذاعة ", "")} : نجحت {ok} • فشلت {failed}')
