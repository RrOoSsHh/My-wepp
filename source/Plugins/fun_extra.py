# -*- coding: utf-8 -*-
"""
ترفيه مضاف من MAIKL:
 • الثنائي  • تحزير  • امثله  • حزوره / لغز / اضف لغز  • صراحه
 • اضف سؤال كت  • افتارات / ايدت / اقتباسات (تصنيفات كثيرة)
"""
import json, random, re, time, traceback
from threading import Thread
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from config import *
from helpers.Ranks import *
from helpers.extra_common import *
from builtins import list
from helpers.maikl_data import HZORA, AMTHAL, MEDIA_SOURCES

FEATURES = {'الثنائي': 'Duo', 'تحزير': 'Tahzeer', 'الالغاز': 'Riddles', 'الامثله': 'Amthal', 'صراحه': 'Sar7a',
            'الافتارات': 'Media'}

# ======================= تحزير =======================
TAHZEER = {
    'دولة': ['السعودية', 'مصر', 'الاردن', 'الكويت', 'قطر', 'عمان', 'البحرين', 'العراق', 'سوريا', 'لبنان', 'اليمن',
             'السودان', 'المغرب', 'تونس', 'الجزائر', 'ليبيا', 'تركيا', 'اليابان', 'البرازيل', 'فرنسا', 'المانيا'],
    'حيوان': ['اسد', 'نمر', 'فيل', 'زرافة', 'حصان', 'جمل', 'ذئب', 'ثعلب', 'غزال', 'قرد', 'دب', 'ارنب', 'دجاجة',
              'بطة', 'نسر', 'صقر', 'حمامة', 'دلفين', 'حوت', 'تمساح'],
    'فاكهة': ['تفاح', 'موز', 'برتقال', 'عنب', 'فراولة', 'مانجو', 'بطيخ', 'رمان', 'تمر', 'خوخ', 'كيوي', 'اناناس'],
    'مدينة': ['الرياض', 'جدة', 'مكة', 'المدينة', 'الدمام', 'الطائف', 'ابها', 'تبوك', 'القاهرة', 'دبي', 'عمان',
              'بغداد', 'دمشق', 'بيروت', 'الكويت', 'الدوحة', 'مسقط'],
    'لاعب': ['ميسي', 'رونالدو', 'نيمار', 'مبابي', 'صلاح', 'بنزيما', 'هالاند', 'مودريتش', 'راموس', 'سواريز'],
}

GAME_TTL = 300


def game_key(cid):
    return f'{Dev_Esraa}:xgame:{cid}'


def start_game(cid, answer, kind, extra=None):
    d = {'a': answer, 'kind': kind, 'ts': time.time()}
    if extra:
        d.update(extra)
    r.set(game_key(cid), json.dumps(d, ensure_ascii=False), ex=GAME_TTL)


def get_game(cid):
    v = r.get(game_key(cid))
    return json.loads(v) if v else None


# ======================= الافتارات (ميديا من قنوات) =======================
def media_sources():
    src = {}
    for key, v in MEDIA_SOURCES.items():
        src[norm(key)] = [v['ch'], v['lo'], v['hi'], key]
        for n in v.get('names', []):
            src.setdefault(norm(n), [v['ch'], v['lo'], v['hi'], key])
    for key, val in (r.hgetall(f'{Dev_Esraa}:mediaSrc') or {}).items():  # تعديلات المطور
        try:
            ch, lo, hi = val.split(',')
            src[norm(key)] = [ch, int(lo), int(hi), key]
        except Exception:
            pass
    return src


def send_media(c, m, k, entry):
    ch, lo, hi, label = entry
    tried = set()
    for _ in range(8):
        mid = random.randint(lo, hi)
        if mid in tried:
            continue
        tried.add(mid)
        try:
            c.copy_message(m.chat.id, ch, mid, reply_to_message_id=m.id)
            return True
        except errors.FloodWait as f:
            time.sleep(f.value)
        except Exception:
            continue
    m.reply(f'{k} المصدر ما رد علي الحين، جرب بعد شوي')
    return False


# ======================= المعالج =======================
@Client.on_message(filters.text & filters.group, group=53)
def funExtraHandler(c, m):
    Thread(target=funExtraSafe, args=(c, m)).start()


def funExtraSafe(c, m):
    try:
        funExtraFunc(c, m)
    except Exception:
        traceback.print_exc()


def reward(m, k, extra=''):
    ra, fl = pay_reward(m.from_user.id)
    m.reply(f'صح عليك ✔\n{k} ربحت {ra} ريال\n{k} فلوسك : {fl} ريال 💸{extra}')


def funExtraFunc(c, m):
    g = gate(m)
    if not g:
        return
    text, k = g
    uid, cid = m.from_user.id, m.chat.id
    nt = norm(text)

    if handle_toggle(m, k, text, FEATURES):
        return

    # ---------- التحقق من جواب اللعبة الشغالة ----------
    game = get_game(cid)
    if game and nt == norm(game['a']):
        r.delete(game_key(cid))
        secs = round(time.time() - game['ts'], 1)
        return reward(m, k, f'\n{k} الوقت : {secs} ثانية')
    if game and game['kind'] == 'tahzeer' and nt == 'تلميح':
        hint = game.get('hints', 0) + 1
        a = game['a']
        if hint >= len(a):
            return m.reply(f'{k} خلاص ما بقى تلميحات')
        shown = a[:hint] + ' _' * (len(a) - hint)
        game['hints'] = hint
        r.set(game_key(cid), json.dumps(game, ensure_ascii=False), ex=GAME_TTL)
        return m.reply(f'{k} تلميح : {shown}')

    # ---------- الثنائي ----------
    if nt in ('الثنائي', 'ثنائي', 'ثنائي اليوم') and not feature_off(cid, 'Duo'):
        day = now_ksa().strftime('%Y%m%d')
        dk = f'{Dev_Esraa}:duo:{cid}:{day}'
        saved = r.get(dk)
        if saved:
            a, b = json.loads(saved)
        else:
            users = [mm.user.id for mm in m.chat.get_members(limit=200)
                     if mm.user and not mm.user.is_bot and not mm.user.is_deleted]
            if len(users) < 2:
                return m.reply(f'{k} ما لقيت اعضاء كفاية')
            a, b = random.sample(users, 2)
            r.set(dk, json.dumps([a, b]), ex=86400)
        ua, ub = c.get_users([a, b])
        return m.reply(f'💞 ثنائي اليوم\n\n{ua.mention} ❤️ {ub.mention}\n\n{k} الله يجمعهم على خير')

    # ---------- تحزير ----------
    if nt in ('تحزير', 'احزر') and not feature_off(cid, 'Tahzeer'):
        if get_game(cid):
            return m.reply(f'{k} فيه لعبة شغالة، جاوب عليها اولاً')
        cat = random.choice(list(TAHZEER))
        word = random.choice(TAHZEER[cat])
        start_game(cid, word, 'tahzeer', {'hints': 0})
        return m.reply(f'🎯 تحزير\n{k} الفئة : {cat}\n{k} عدد الحروف : {len(word.replace(" ", ""))}\n{k} اول حرف : {word[0]}\n{k} اكتب الجواب بالشات، او `تلميح` (دقيقتين وتنتهي)')

    # ---------- حزوره / لغز ----------
    if nt in ('حزوره', 'لغز', 'الغاز') and not feature_off(cid, 'Riddles'):
        if get_game(cid):
            return m.reply(f'{k} فيه لعبة شغالة، جاوب عليها اولاً')
        added = list(r.smembers(f'{Dev_Esraa}:riddles') or [])
        pool = [json.loads(x) for x in added] if (nt != 'حزوره' and added) else \
               [{'q': q, 'a': a} for a, q in HZORA.items()]
        pick = random.choice(pool)
        start_game(cid, pick['a'], 'riddle')
        return m.reply(f'🧩 {"حزورة" if nt == "حزوره" else "لغز"}\n\n{pick["q"].strip()}\n\n{k} اكتب جوابك بالشات')

    if nt.startswith('اضف لغز'):
        if not dev2_pls(uid, cid):
            return
        r.set(f'{Dev_Esraa}:addRiddle:{cid}:{uid}', json.dumps({'stage': 'q'}), ex=300)
        return m.reply(f'{k} ارسل نص اللغز (السؤال)')
    st = r.get(f'{Dev_Esraa}:addRiddle:{cid}:{uid}')
    if st:
        st = json.loads(st)
        if st['stage'] == 'q':
            r.set(f'{Dev_Esraa}:addRiddle:{cid}:{uid}', json.dumps({'stage': 'a', 'q': text}), ex=300)
            return m.reply(f'{k} ارسل الجواب')
        r.delete(f'{Dev_Esraa}:addRiddle:{cid}:{uid}')
        r.sadd(f'{Dev_Esraa}:riddles', json.dumps({'q': st['q'], 'a': text}, ensure_ascii=False))
        return m.reply(f'{k} تم اضافة اللغز ✅')
    if nt in ('مسح الالغاز', 'حذف الالغاز'):
        if not dev2_pls(uid, cid):
            return
        r.delete(f'{Dev_Esraa}:riddles')
        return m.reply(f'{k} تم مسح الالغاز المضافة')

    # ---------- امثله ----------
    if nt in ('امثله', 'كمل المثل') and not feature_off(cid, 'Amthal'):
        if get_game(cid):
            return m.reply(f'{k} فيه لعبة شغالة، جاوب عليها اولاً')
        ans, q = random.choice(list(AMTHAL.items()))
        start_game(cid, ans, 'mathal')
        return m.reply(f'📜 كمل المثل\n\n{q}\n\n{k} اكتب الكلمة الناقصة')

    # ---------- صراحه ----------
    if nt in ('صراحه', 'لعبه الصراحه') and not feature_off(cid, 'Sar7a'):
        if r.get(f'{Dev_Esraa}:sarSession:{cid}'):
            return m.reply(f'{k} فيه لعبة صراحة شغالة، ارسل `انهاء الصراحه` لانهائها')
        sess = {'owner': uid, 'players': [uid]}
        r.set(f'{Dev_Esraa}:sarSession:{cid}', json.dumps(sess), ex=3600)
        return m.reply(sar_text(sess), reply_markup=sar_markup(cid))
    if nt in ('انهاء الصراحه', 'تصفير صراحه'):
        s = r.get(f'{Dev_Esraa}:sarSession:{cid}')
        if s and (json.loads(s)['owner'] == uid or admin_pls(uid, cid)):
            r.delete(f'{Dev_Esraa}:sarSession:{cid}')
            return m.reply(f'{k} تم انهاء لعبة الصراحة')

    # ---------- اضافة سؤال كت ----------
    mt = re.match(r'^اضف (?:سؤال|اسئله) كت(?: (.+))?$', nt)
    if mt:
        if not dev2_pls(uid, cid):
            return
        if mt.group(1):
            q = text.split(None, 3)[3].strip()
            r.sadd(f'{Dev_Esraa}:ktExtra', q)
            return m.reply(f'{k} تم اضافة السؤال ✅ ( المجموع المضاف: {r.scard(f"{Dev_Esraa}:ktExtra")} )')
        r.set(f'{Dev_Esraa}:addKt:{cid}:{uid}', 1, ex=120)
        return m.reply(f'{k} ارسل السؤال الحين')
    if r.get(f'{Dev_Esraa}:addKt:{cid}:{uid}'):
        r.delete(f'{Dev_Esraa}:addKt:{cid}:{uid}')
        r.sadd(f'{Dev_Esraa}:ktExtra', text)
        return m.reply(f'{k} تم اضافة السؤال ✅')
    if nt in ('مسح اسئله كت', 'مسح اسئله الكت'):
        if not dev2_pls(uid, cid):
            return
        r.delete(f'{Dev_Esraa}:ktExtra')
        return m.reply(f'{k} تم مسح اسئلة كت المضافة')

    # ---------- الافتارات والايدت والاقتباسات ----------
    if not feature_off(cid, 'Media'):
        srcs = media_sources()
        if nt in ('افتارات', 'قائمه الافتارات'):
            names = sorted({v[3] for v in srcs.values()})
            return m.reply('🖼 التصنيفات المتوفرة\n\n' + '\n'.join(f'↤ {n}' for n in names))
        mt = re.match(r'^(?:ضع|وضع) مصدر (.+) (\S+) (\d+)$', nt)
        if mt and dev2_pls(uid, cid):
            label = mt.group(1).strip()
            ch = text.split()[-2].lstrip('@')
            r.hset(f'{Dev_Esraa}:mediaSrc', label, f'{ch},2,{int(mt.group(3))}')
            return m.reply(f'{k} تم تعيين مصدر ( {label} ) : @{ch} ( 2 → {mt.group(3)} )')
        if nt in srcs:
            if r.get(f'{Dev_Esraa}:mediaCool:{cid}:{uid}'):
                return
            r.set(f'{Dev_Esraa}:mediaCool:{cid}:{uid}', 1, ex=5)
            send_media(c, m, k, srcs[nt])
            return


# ======================= لعبة الصراحة =======================
def sar_text(sess):
    return (f'🎭 بدينا لعبة الصراحة\n↤ عدد اللاعبين : {len(sess["players"])}\n'
            f'↤ اضغط للانضمام، وصاحب اللعبة يضغط (السؤال التالي)')


def sar_markup(cid):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton('اضغط للانضمام', callback_data=f'sar:join:{cid}')],
        [InlineKeyboardButton('السؤال التالي', callback_data=f'sar:next:{cid}'),
         InlineKeyboardButton('انهاء', callback_data=f'sar:end:{cid}')],
    ])


@Client.on_callback_query(filters.regex(r'^sar:(join|next|end):-?\d+$'), group=0)
def sar_callback(c, q):
    _, act, cid = q.data.split(':')
    cid = int(cid)
    if q.message.chat.id != cid:
        return q.answer()
    key = f'{Dev_Esraa}:sarSession:{cid}'
    s = r.get(key)
    if not s:
        return q.answer('انتهت اللعبة', show_alert=True)
    sess = json.loads(s)
    uid = q.from_user.id
    if act == 'join':
        if uid in sess['players']:
            return q.answer('انت منضم من قبل')
        sess['players'].append(uid)
        r.set(key, json.dumps(sess), ex=3600)
        try:
            q.message.edit_text(sar_text(sess), reply_markup=sar_markup(cid))
        except Exception:
            pass
        return q.answer('انضميت ✅')
    if uid != sess['owner'] and not admin_pls(uid, cid):
        return q.answer('هذا الزر لصاحب اللعبة', show_alert=True)
    if act == 'end':
        r.delete(key)
        try:
            q.message.edit_text('🎭 انتهت لعبة الصراحة')
        except Exception:
            pass
        return q.answer()
    if len(sess['players']) < 2:
        return q.answer('لازم لاعبين اثنين على الاقل', show_alert=True)
    pick = random.choice(sess['players'])
    try:
        who = c.get_users(pick).mention
    except Exception:
        who = f'`{pick}`'
    from helpers.games import cut
    question = random.choice(list(cut) + kt_extra())
    try:
        q.message.reply(f'🎤 الدور على {who}\n\n{question}', reply_markup=sar_markup(cid))
    except Exception:
        pass
    q.answer()
