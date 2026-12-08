# -*- coding: utf-8 -*-
"""
أدوات مشتركة للبلقنات المضافة من MAIKL
(utilities / bank_extra / admin_extra / fun_extra)
"""
import re, time, random
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

from config import *
from helpers.botname import strip_botname
from helpers.Ranks import *

# توقيت السعودية (UTC+3) بدون الحاجة لمكتبات اضافية
KSA = timezone(timedelta(hours=3))


def now_ksa():
    return datetime.now(KSA)


def norm(t):
    """توحيد الحروف العربية للمقارنة (أ/إ/آ->ا ، ة->ه ، ى->ي ، شيل التشكيل)"""
    t = (t or '').strip()
    t = t.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    t = t.replace('ة', 'ه').replace('ى', 'ي')
    t = re.sub(r'[\u064B-\u0652\u0640]', '', t)
    return re.sub(r'\s+', ' ', t)


def gate(m):
    """
    نفس الشروط اللي تمر عليها باقي البلقنات (تفعيل البوت، الكتم، اضافة الردود…)
    يرجع (text, k) او None لو لازم نتجاهل الرسالة.
    """
    if not m.text or not m.from_user:
        return None
    cid, uid = m.chat.id, m.from_user.id
    if not r.get(f'{cid}:enable:{Dev_Esraa}'):
        return None
    if r.get(f'{uid}:mute:{cid}{Dev_Esraa}'):
        return None
    if r.get(f'{uid}:mute:{Dev_Esraa}'):
        return None
    if r.get(f'{cid}:addCustom:{uid}{Dev_Esraa}'):
        return None
    if r.get(f'{cid}:delCustom:{uid}{Dev_Esraa}') or r.get(f'{cid}:delCustomG:{uid}{Dev_Esraa}'):
        return None
    if r.get(f'{cid}:mute:{Dev_Esraa}') and not admin_pls(uid, cid):
        return None
    if r.get(f'{cid}addCustomG:{uid}{Dev_Esraa}'):
        return None
    text = m.text
    name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
    text = strip_botname(text, name)
    if r.get(f'{cid}:Custom:{cid}{Dev_Esraa}&text={text}'):
        text = r.get(f'{cid}:Custom:{cid}{Dev_Esraa}&text={text}')
    if r.get(f'Custom:{Dev_Esraa}&text={text}'):
        text = r.get(f'Custom:{Dev_Esraa}&text={text}')
    if isLockCommand(uid, cid, text):
        return None
    k = r.get(f'{Dev_Esraa}:botkey') or '•'
    return text.strip(), k


# ---------------- تعطيل / تفعيل الميزات ----------------
def feature_off(cid, key):
    return bool(r.get(f'{cid}:disable{key}:{Dev_Esraa}'))


def handle_toggle(m, k, text, features):
    """
    features: dict  {'الطقس': 'Weather', ...}
    يتعامل مع (تعطيل X / تفعيل X). يرجع True اذا عالجها.
    """
    for pre, on in (('تعطيل ', False), ('تفعيل ', True)):
        if text.startswith(pre):
            fname = norm(text[len(pre):])
            for label, key in features.items():
                if norm(label) == fname:
                    if not admin_pls(m.from_user.id, m.chat.id):
                        m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
                        return True
                    dk = f'{m.chat.id}:disable{key}:{Dev_Esraa}'
                    if on:
                        if not r.get(dk):
                            m.reply(f'{k} {label} مفعل من قبل')
                        else:
                            r.delete(dk)
                            m.reply(f'{k} ابشر فعلت {label}')
                    else:
                        if r.get(dk):
                            m.reply(f'{k} {label} معطل من قبل')
                        else:
                            r.set(dk, 1)
                            m.reply(f'{k} ابشر عطلت {label}')
                    return True
    return False


# ---------------- الفلوس ----------------
def has_bank(uid):
    return bool(r.sismember('BankList', uid))


def bank_off(cid):
    return bool(r.get(f'{cid}:disableBank:{Dev_Esraa}'))


def get_floos(uid):
    try:
        return int(r.get(f'{uid}:Floos') or 0)
    except Exception:
        return 0


def add_floos(uid, n):
    return int(r.incrby(f'{uid}:Floos', int(n)))


@contextmanager
def user_lock(uid, name='lock', ttl=10):
    """قفل بسيط يمنع تنفيذ عمليتين فلوس بنفس اللحظة لنفس اللاعب"""
    key = f'{Dev_Esraa}:{name}:{uid}'
    got = r.set(key, 1, nx=True, ex=ttl)
    try:
        yield bool(got)
    finally:
        if got:
            r.delete(key)


def fmt(n):
    return f'{int(n):,}'


def parse_amount(s):
    """يقبل 1000 او 1,000 او ١٠٠٠"""
    s = (s or '').strip()
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')).replace(',', '').replace('،', '')
    if re.fullmatch(r'\d{1,15}', s):
        return int(s)
    return None


def tm_left(sec):
    sec = max(int(sec), 0)
    return f'{sec // 60:02d}:{sec % 60:02d}'


def pay_reward(uid, lo=1, hi=5):
    ra = random.randint(lo, hi)
    return ra, add_floos(uid, ra)


# ---------------- نسبة الحظ (يتحكم فيها المطور) ----------------
def luck_percent():
    """احتمال الفوز في الحظ والمضاربة. الافتراضي 50"""
    try:
        v = int(r.get(f'{Dev_Esraa}:luckPercent') or 50)
    except Exception:
        v = 50
    return min(max(v, 0), 100)


def luck_choice():
    return 'yes' if random.randint(1, 100) <= luck_percent() else 'no'


def kt_extra():
    """اسئلة كت اضافية: المضافة من المطور + الاسئلة الجديدة من MAIKL"""
    from helpers.maikl_data import KT_EXTRA
    return list(KT_EXTRA) + list(r.smembers(f'{Dev_Esraa}:ktExtra') or [])
