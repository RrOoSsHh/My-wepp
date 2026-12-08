# -*- coding: utf-8 -*-
"""
توسعة البنك (من MAIKL):
 • المضاربة  • المراهنة  • نسبة الحظ
 • المعرض: شراء / بيع / اهداء (سيارات، طيارات، فلل، قصور، منازل، مجوهرات) + ممتلكاتي
 • النادي (كرة القدم): انشاء نادي، ناديي، تدريب، مباراه، شراء/بيع لاعب، توب النوادي

يستخدم نفس نظام فلوس kk12:  {id}:Floos  و  BankList  و  disableBank
"""
import json, random, re, time, traceback
from threading import Thread
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from config import *
from helpers.Ranks import *
from helpers.extra_common import *

FEATURES = {'النادي': 'Club'}

# معامل تغيير كل الاسعار مرة وحدة (1 = اسعار MAIKL الاصلية)
PRICE_SCALE = 1
SELL_RATE = 0.8          # البيع بـ 80% من سعر الشراء (يمنع الربح من البيع والشراء المتكرر)
GIFT_COOLDOWN = 1800     # اهداء كل نص ساعة
MAX_QTY = 1_000_000

# (المفتاح) : (الاسم, الفئة, السعر)
SHOP = {
    'فيلار': ('سيارة فيلار', 'سيارات', 10_000_000),
    'اكسنت': ('سيارة اكسنت', 'سيارات', 9_000_000),
    'كامري': ('سيارة كامري', 'سيارات', 8_000_000),
    'النترا': ('سيارة النترا', 'سيارات', 7_000_000),
    'هايلكس': ('سيارة هايلكس', 'سيارات', 6_000_000),
    'سوناتا': ('سيارة سوناتا', 'سيارات', 5_000_000),
    'كورولا': ('سيارة كورولا', 'سيارات', 4_000_000),
    'شبح': ('طيارة شبح', 'طيارات', 1_000_000_000),
    'سفر': ('طيارة سفر', 'طيارات', 500_000_000),
    'خاصه': ('طيارة خاصة', 'طيارات', 200_000_000),
    'قصر': ('قصر', 'عقارات', 1_000_000),
    'فيلا': ('فيلا', 'عقارات', 500_000),
    'منزل': ('منزل', 'عقارات', 200_000),
    'ماسه': ('ماسة', 'مجوهرات', 1_000_000),
    'قلاده': ('قلادة', 'مجوهرات', 500_000),
    'سوار': ('سوار', 'مجوهرات', 200_000),
    'خاتم': ('خاتم', 'مجوهرات', 50_000),
}
CATEGORY_EMOJI = {'سيارات': '🚗', 'طيارات': '✈️', 'عقارات': '🏠', 'مجوهرات': '💎'}
PREFIX_WORDS = {'سياره', 'طياره', 'طائره', 'سيارة'}
SHOP_NORM = {norm(k).replace(' ', ''): k for k in SHOP}


def price_of(key):
    return int(SHOP[key][2] * PRICE_SCALE)


def parse_item(rest):
    """'سيارة كامري 3' -> ('كامري', 3) ، 'خاتم' -> ('خاتم', 1) ، غلط -> (None, qty)"""
    toks = rest.split()
    qty = 1
    if toks and parse_amount(toks[-1]) is not None:
        qty = parse_amount(toks[-1])
        toks = toks[:-1]
    toks = [t for t in toks if norm(t) not in {norm(p) for p in PREFIX_WORDS}]
    name = norm(' '.join(toks)).replace(' ', '')
    return SHOP_NORM.get(name), qty


def assets_key(uid):
    return f'{Dev_Esraa}:assets:{uid}'


def get_assets(uid):
    return {k: int(v) for k, v in r.hgetall(assets_key(uid)).items() if int(v) > 0}


# ======================= الأندية =======================
TEAMS = [  # (اسم, سعر, قوة ابتدائية)
    ('ريال مدريد', 200_000, 50), ('برشلونة', 150_000, 45), ('تشيلسي', 90_000, 40),
    ('مانشستر يونايتد', 70_000, 35), ('ليفربول', 120_000, 30), ('انتر ميلان', 30_000, 25),
    ('مانشستر سيتي', 100_000, 20), ('يوفنتوس', 40_000, 15), ('ارسنال', 20_000, 10),
]
PLAYERS = [  # (اسم, سعر, قوة مضافة)
    ('ميسي', 600_000, 15), ('رونالدو', 600_000, 15), ('نيمار', 400_000, 11), ('مبابي', 450_000, 12),
    ('بنزيما', 300_000, 9), ('صلاح', 350_000, 10), ('دي بروين', 300_000, 9), ('مودريتش', 200_000, 7),
    ('راموس', 150_000, 6), ('نوير', 120_000, 5), ('ازار', 80_000, 4), ('مهاجم شاب', 30_000, 2),
]
MAX_PLAYERS = 11
PLAYER_MAP = {norm(p[0]).replace(' ', ''): p for p in PLAYERS}


def club_key(uid):
    return f'{Dev_Esraa}:club:{uid}'


def get_club(uid):
    v = r.get(club_key(uid))
    return json.loads(v) if v else None


def save_club(uid, club):
    r.set(club_key(uid), json.dumps(club, ensure_ascii=False))
    r.sadd(f'{Dev_Esraa}:clubs', uid)


def club_power(club):
    return club['power'] + sum(PLAYER_MAP[norm(p).replace(' ', '')][2] for p in club['players']
                               if norm(p).replace(' ', '') in PLAYER_MAP)


def club_text(club):
    pl = '، '.join(club['players']) if club['players'] else 'لا يوجد'
    return (f"⚽️ ناديك : {club['name']}\n"
            f"↤ الفريق : {club['team']}\n"
            f"↤ اللقب : {club.get('motto') or 'بدون لقب'}\n"
            f"↤ القوة : {club_power(club)}\n"
            f"↤ فوز {club['w']} • تعادل {club['d']} • خسارة {club['l']}\n"
            f"↤ اللاعبين ({len(club['players'])}/{MAX_PLAYERS}) : {pl}")


def play_match(pa, pb):
    """يرجع 'w' او 'd' او 'l' للاعب الاول"""
    if random.random() < 0.15:
        return 'd'
    pa, pb = max(pa, 1), max(pb, 1)
    return 'w' if random.random() < pa / (pa + pb) else 'l'


# ======================= المراهنة =======================
def bet_key(cid):
    return f'{Dev_Esraa}:betRound:{cid}'


def get_bet(cid):
    v = r.get(bet_key(cid))
    if not v:
        return None
    b = json.loads(v)
    if time.time() - b['ts'] > 3600:  # انتهت: رجّع الفلوس للكل
        for p in b['players']:
            add_floos(p, b['amount'])
        r.delete(bet_key(cid))
        return None
    return b


def save_bet(cid, b):
    r.set(bet_key(cid), json.dumps(b))


# ======================= المعالج =======================
@Client.on_message(filters.text & filters.group, group=51)
def bankExtraHandler(c, m):
    Thread(target=bankExtraSafe, args=(c, m)).start()


def bankExtraSafe(c, m):
    try:
        bankExtraFunc(c, m)
    except Exception:
        traceback.print_exc()


def need_bank(m, k):
    if not has_bank(m.from_user.id):
        m.reply(f'{k} ماعندك حساب بنكي ارسل ↢ ( `انشاء حساب بنكي` )')
        return False
    return True


def bankExtraFunc(c, m):
    g = gate(m)
    if not g:
        return
    text, k = g
    uid, cid = m.from_user.id, m.chat.id
    nt = norm(text)

    if handle_toggle(m, k, text, FEATURES):
        return

    # ---------- نسبة الحظ (المطور فقط) ----------
    mt = re.match(r'^نسبه الحظ(?: (\d{1,3}))?$', nt)
    if mt:
        if not dev2_pls(uid, cid):
            return
        if not mt.group(1):
            return m.reply(f'{k} نسبة الحظ الحالية : {luck_percent()}%\n{k} للتغيير : `نسبة الحظ 0` الى `100`')
        v = int(mt.group(1))
        if v > 100:
            return m.reply(f'{k} النسبة من 0 الى 100')
        r.set(f'{Dev_Esraa}:luckPercent', v)
        return m.reply(f'{k} تم تعيين نسبة الحظ {v}%\n{k} (تأثر على: حظ، مضاربة)')

    # ---------- المضاربة ----------
    mt = re.match(r'^مضاربه(?: (.+))?$', nt)
    if mt and not bank_off(cid):
        if not need_bank(m, k):
            return
        if not mt.group(1):
            return m.reply(f'{k} استعمل الامر كذا :\n`مضاربه` المبلغ\n{k} الربح او الخسارة من 1% الى 90%')
        amount = parse_amount(mt.group(1))
        if amount is None or amount < 100:
            return m.reply(f'{k} الحد الادنى المسموح 100 ريال 💵')
        if r.get(f'{uid}:BankWaitMDR'):
            return m.reply(f'{k} ماتقدر تضارب الحين\n{k} تعال بعد {tm_left(r.ttl(f"{uid}:BankWaitMDR"))} دقيقة')
        with user_lock(uid) as ok:
            if not ok:
                return
            bal = get_floos(uid)
            if amount > bal:
                return m.reply(f'{k} فلوسك ماتكفي')
            pct = random.randint(1, 90)
            delta = int(amount * pct / 100)
            r.set(f'{uid}:BankWaitMDR', 1, ex=900)
            if random.randint(1, 100) <= luck_percent():
                now = add_floos(uid, delta)
                return m.reply(f'📈 مضاربة ناجحة\n↤ نسبة الربح : {pct}%\n↤ ربحت : {fmt(delta)} ريال 💵\n↤ فلوسك صارت : {fmt(now)} ريال 💵')
            now = add_floos(uid, -delta)
            return m.reply(f'📉 مضاربة فاشلة\n↤ نسبة الخسارة : {pct}%\n↤ خسرت : {fmt(delta)} ريال 💵\n↤ فلوسك صارت : {fmt(now)} ريال 💵')

    # ---------- المراهنة ----------
    mt = re.match(r'^مراهنه(?: (.+))?$', nt)
    if mt and not bank_off(cid):
        if not need_bank(m, k):
            return
        if not mt.group(1):
            return m.reply(f'{k} استعمل الامر كذا :\n`مراهنه` المبلغ\n{k} الباقين يدخلون بـ ( `اراهن` ) او الزر، والفايز واحد يستلم الكل (بعد ضريبة 10%)')
        amount = parse_amount(mt.group(1))
        if amount is None or amount < 1000:
            return m.reply(f'{k} الحد الادنى المسموح 1000 ريال 💵')
        if get_bet(cid):
            return m.reply(f'{k} فيه مراهنة شغالة بالمجموعة، ارسل `اراهن` تدخل فيها')
        with user_lock(uid) as ok:
            if not ok:
                return
            if amount > get_floos(uid):
                return m.reply(f'{k} فلوسك ماتكفي')
            add_floos(uid, -amount)
            save_bet(cid, {'owner': uid, 'amount': amount, 'players': [uid], 'ts': time.time()})
        kb = InlineKeyboardMarkup([[InlineKeyboardButton(f'ادخل الرهان ({fmt(amount)})', callback_data=f'betjoin:{cid}')]])
        return m.reply(f'🎲 بدينا مراهنة بمبلغ {fmt(amount)} ريال\n↤ اللي يبي يشارك يرسل `اراهن` او يضغط الزر\n↤ صاحب الرهان يرسل `انهاء المراهنه` للانتهاء', reply_markup=kb)

    if nt == 'اراهن' and not bank_off(cid):
        return bet_join(m, k, uid, cid, cb=False)

    if nt in ('انهاء المراهنه', 'نعم') :
        b = get_bet(cid)
        if b and b['owner'] == uid:
            return bet_finish(c, m, k, cid, b)

    if nt in ('الغاء المراهنه', 'الغاء الرهان'):
        b = get_bet(cid)
        if b and (b['owner'] == uid or admin_pls(uid, cid)):
            for p in b['players']:
                add_floos(p, b['amount'])
            r.delete(bet_key(cid))
            return m.reply(f'{k} تم الغاء المراهنة ورجعت الفلوس للكل')

    # ---------- المعرض ----------
    if nt in ('المعرض', 'معرض') and not bank_off(cid):
        out = '🏪 المعرض\n'
        for cat in ('سيارات', 'طيارات', 'عقارات', 'مجوهرات'):
            out += f'\n{CATEGORY_EMOJI[cat]} {cat}\n'
            for key, (name, ct, _) in SHOP.items():
                if ct == cat:
                    out += f'↤ {name} : {fmt(price_of(key))} ريال\n'
        out += '\n↤ شراء `سيارة كامري` 2\n↤ بيع `سيارة كامري` 1\n↤ اهداء `خاتم` 1 (بالرد)\n↤ ممتلكاتي'
        return m.reply(out)

    if nt in ('ممتلكاتي', 'ممتلكات') and not bank_off(cid):
        if not need_bank(m, k):
            return
        a = get_assets(uid)
        if not a:
            return m.reply(f'{k} ماعندك ممتلكات، شوف `المعرض`')
        out, total = '🧾 ممتلكاتك\n', 0
        for key, n in a.items():
            if key in SHOP:
                out += f'↤ {SHOP[key][0]} : {n}\n'
                total += price_of(key) * n
        return m.reply(out + f'\n↤ القيمة الاجمالية : {fmt(total)} ريال 💵')

    mt = re.match(r'^(شراء|بيع|اهداء) (.+)$', nt)
    if mt and not bank_off(cid):
        verb, rest = mt.group(1), mt.group(2)
        key, qty = parse_item(rest)
        if not key:
            # ما هي ميزة المعرض (ممكن شراء لاعب) - خله للنادي
            if not re.match(r'^لاعب', rest):
                return
        else:
            return shop_action(m, k, uid, cid, verb, key, qty)

    # ---------- النادي ----------
    if feature_off(cid, 'Club'):
        return
    if nt in ('نادي', 'النادي', 'الكره', 'كره', 'لعبه الكره'):
        return m.reply('☆ اوامر لعبة الكرة\n\n'
                       '• انشاء نادي + الاسم\n• ناديي : معلومات ناديك\n• مسح ناديي\n'
                       '• تدريب : يزيد قوة ناديك (كل 20 دقيقة)\n'
                       '• مباره : بالرد على صاحب نادي تلعب معه\n• مباره وديه : ضد نادي عشوائي\n'
                       '• اللاعبين : قائمة اللاعبين\n• شراء لاعب + الاسم\n• بيع لاعب + الاسم\n'
                       '• تغيير لقب النادي + اللقب\n• توب النوادي')

    mt = re.match(r'^(?:انشاء|بناء) نادي(?: (.+))?$', nt)
    if mt:
        if not need_bank(m, k):
            return
        name = (text.split(None, 2)[2].strip() if len(text.split(None, 2)) > 2 else '')
        if not name:
            return m.reply(f'{k} ارسل انشاء نادي + الاسم\nمثال : `انشاء نادي الفتوة`')
        if len(name) > 20 or len(name) < 2:
            return m.reply(f'{k} اسم النادي من 2 الى 20 حرف')
        if get_club(uid):
            return m.reply(f'{k} عندك نادي من قبل')
        if r.sismember(f'{Dev_Esraa}:clubNames', norm(name)):
            return m.reply(f'{k} الاسم موجود، اختر اسم ثاني')
        r.set(f'{Dev_Esraa}:clubPending:{uid}', name, ex=300)
        rows, row = [], []
        for i, (tn, tp, _) in enumerate(TEAMS):
            row.append(InlineKeyboardButton(f'{tn} • {fmt(tp)}', callback_data=f'club:{uid}:{i}'))
            if len(row) == 2:
                rows.append(row); row = []
        if row:
            rows.append(row)
        return m.reply(f'{k} اختر فريق ناديك ⚽️ (السعر يتخصم من فلوسك)', reply_markup=InlineKeyboardMarkup(rows))

    if nt in ('ناديي', 'ناديه', 'فريقي'):
        club = get_club(uid)
        return m.reply(club_text(club) if club else f'{k} ماعندك نادي، ارسل `انشاء نادي` + الاسم')

    if nt in ('مسح ناديي', 'مسح النادي', 'مسح نادي', 'مسح فريقي'):
        club = get_club(uid)
        if not club:
            return m.reply(f'{k} ماعندك نادي اصلاً')
        r.delete(club_key(uid))
        r.srem(f'{Dev_Esraa}:clubs', uid)
        r.srem(f'{Dev_Esraa}:clubNames', norm(club['name']))
        return m.reply(f'{k} تم مسح ناديك ( {club["name"]} )')

    mt = re.match(r'^تغيير لقب النادي (.+)$', nt)
    if mt:
        club = get_club(uid)
        if not club:
            return m.reply(f'{k} ماعندك نادي')
        club['motto'] = text.split(None, 3)[3].strip()[:30]
        save_club(uid, club)
        return m.reply(f'{k} تم تغيير لقب ناديك الى : {club["motto"]}')

    if nt == 'تدريب':
        club = get_club(uid)
        if not club:
            return m.reply(f'{k} ماعندك نادي')
        if r.get(f'{uid}:ClubTrain'):
            return m.reply(f'{k} لاعبينك تعبانين، التدريب بعد {tm_left(r.ttl(f"{uid}:ClubTrain"))} دقيقة')
        gain = random.randint(1, 4)
        club['power'] += gain
        save_club(uid, club)
        r.set(f'{uid}:ClubTrain', 1, ex=1200)
        return m.reply(f'{k} تدريب ممتاز 💪\n↤ زادت قوة ناديك +{gain}\n↤ القوة الان : {club_power(club)}')

    if nt == 'اللاعبين':
        out = '👟 اللاعبين\n'
        for n_, p_, w_ in PLAYERS:
            out += f'↤ {n_} : {fmt(p_)} ريال • +{w_} قوة\n'
        return m.reply(out + '\n↤ شراء لاعب `ميسي`')

    mt = re.match(r'^(شراء|بيع) لاعب (.+)$', nt)
    if mt:
        club = get_club(uid)
        if not club:
            return m.reply(f'{k} ماعندك نادي')
        pk = norm(mt.group(2)).replace(' ', '')
        p = PLAYER_MAP.get(pk)
        if not p:
            return m.reply(f'{k} ما لقيت هذا اللاعب، شوف `اللاعبين`')
        with user_lock(uid) as ok:
            if not ok:
                return
            have = [norm(x).replace(' ', '') for x in club['players']]
            if mt.group(1) == 'شراء':
                if pk in have:
                    return m.reply(f'{k} عندك هذا اللاعب')
                if len(have) >= MAX_PLAYERS:
                    return m.reply(f'{k} فريقك مكتمل ({MAX_PLAYERS} لاعبين)')
                if get_floos(uid) < p[1]:
                    return m.reply(f'{k} فلوسك ماتكفي')
                add_floos(uid, -p[1])
                club['players'].append(p[0])
                save_club(uid, club)
                return m.reply(f'{k} تم شراء {p[0]} لناديك ✅\n↤ القوة الان : {club_power(club)}')
            if pk not in have:
                return m.reply(f'{k} هذا اللاعب مو عندك')
            club['players'] = [x for x in club['players'] if norm(x).replace(' ', '') != pk]
            save_club(uid, club)
            add_floos(uid, int(p[1] * SELL_RATE))
            return m.reply(f'{k} بعت {p[0]} بـ {fmt(int(p[1] * SELL_RATE))} ريال')

    if nt in ('مباره', 'مباراه') and m.reply_to_message and m.reply_to_message.from_user:
        opp = m.reply_to_message.from_user.id
        if opp == uid:
            return m.reply(f'{k} تلعب ضد نفسك؟ 🤡')
        a, b = get_club(uid), get_club(opp)
        if not a:
            return m.reply(f'{k} ماعندك نادي')
        if not b:
            return m.reply(f'{k} الشخص هذا ماعنده نادي')
        if r.get(f'{uid}:ClubMatch'):
            return m.reply(f'{k} فريقك يرتاح، المباراة الجاية بعد {tm_left(r.ttl(f"{uid}:ClubMatch"))} دقيقة')
        r.set(f'{uid}:ClubMatch', 1, ex=600)
        res = play_match(club_power(a), club_power(b))
        for u_, cl_, rr in ((uid, a, res), (opp, b, {'w': 'l', 'l': 'w', 'd': 'd'}[res])):
            cl_['w' if rr == 'w' else 'l' if rr == 'l' else 'd'] += 1
            save_club(u_, cl_)
        if res == 'd':
            add_floos(uid, 1000); add_floos(opp, 1000)
            return m.reply(f'🤝 تعادل بين {a["name"]} و {b["name"]}\n↤ كل واحد ربح 1000 ريال')
        wn, wid = (a['name'], uid) if res == 'w' else (b['name'], opp)
        add_floos(wid, 5000)
        return m.reply(f'🏆 فاز نادي {wn} !\n↤ الجائزة : 5000 ريال')

    if nt in ('مباره وديه', 'مباراه وديه'):
        a = get_club(uid)
        if not a:
            return m.reply(f'{k} ماعندك نادي')
        if r.get(f'{uid}:ClubMatch'):
            return m.reply(f'{k} فريقك يرتاح، المباراة الجاية بعد {tm_left(r.ttl(f"{uid}:ClubMatch"))} دقيقة')
        r.set(f'{uid}:ClubMatch', 1, ex=600)
        mine = club_power(a)
        opp_name = random.choice(['الاتحاد', 'الهلال', 'النصر', 'الاهلي', 'بايرن ميونخ', 'دورتموند', 'ميلان', 'اياكس'])
        opp_pow = max(5, int(mine * random.uniform(0.7, 1.3)))
        res = play_match(mine, opp_pow)
        a['w' if res == 'w' else 'l' if res == 'l' else 'd'] += 1
        save_club(uid, a)
        prize = {'w': random.randint(1000, 3000), 'd': 500, 'l': 0}[res]
        if prize:
            add_floos(uid, prize)
        word = {'w': 'فوز 🏆', 'd': 'تعادل 🤝', 'l': 'خسارة 😔'}[res]
        return m.reply(f'⚽️ {a["name"]} ضد {opp_name}\n↤ النتيجة : {word}' + (f'\n↤ الجائزة : {prize} ريال' if prize else ''))

    if nt in ('توب النوادي', 'توب النادي', 'توب نوادي'):
        clubs = []
        for u_ in r.smembers(f'{Dev_Esraa}:clubs'):
            cl = get_club(int(u_))
            if cl:
                clubs.append(cl)
        if not clubs:
            return m.reply(f'{k} مافيه نوادي للحين')
        clubs.sort(key=lambda x: (x['w'], club_power(x)), reverse=True)
        out = '🏅 اعلى 10 نوادي\n'
        for i, cl in enumerate(clubs[:10], 1):
            out += f'{i}- {cl["name"]} ({cl["team"]}) • فوز {cl["w"]} • قوة {club_power(cl)}\n'
        return m.reply(out)


# ======================= الشراء والبيع والاهداء =======================
def shop_action(m, k, uid, cid, verb, key, qty):
    if not need_bank(m, k):
        return
    if qty < 1 or qty > MAX_QTY:
        return m.reply(f'{k} العدد من 1 الى {fmt(MAX_QTY)}')
    name = SHOP[key][0]
    with user_lock(uid) as ok:
        if not ok:
            return
        if verb == 'شراء':
            cost = price_of(key) * qty
            if get_floos(uid) < cost:
                return m.reply(f'{k} فلوسك ماتكفي ( المطلوب {fmt(cost)} ريال )')
            now = add_floos(uid, -cost)
            have = r.hincrby(assets_key(uid), key, qty)
            return m.reply(f'🧾 وصل شراء\n↤ {name} × {qty}\n↤ الاجمالي : {fmt(cost)} ريال\n↤ عندك منها : {have}\n↤ رصيدك : {fmt(now)} ريال 💵')
        have = int(r.hget(assets_key(uid), key) or 0)
        if verb == 'بيع':
            if have < qty:
                return m.reply(f'{k} ماعندك {qty} من {name}')
            r.hincrby(assets_key(uid), key, -qty)
            gain = int(price_of(key) * qty * SELL_RATE)
            now = add_floos(uid, gain)
            return m.reply(f'🧾 وصل بيع\n↤ {name} × {qty}\n↤ المبلغ : {fmt(gain)} ريال\n↤ رصيدك : {fmt(now)} ريال 💵')
        # اهداء
        if not (m.reply_to_message and m.reply_to_message.from_user):
            return m.reply(f'{k} الاهداء يكون بالرد على الشخص')
        target = m.reply_to_message.from_user.id
        if target == uid:
            return m.reply(f'{k} تهدي نفسك 🤡')
        if m.reply_to_message.from_user.is_bot or not has_bank(target):
            return m.reply(f'{k} الشخص هذا ماعنده حساب بنكي')
        if r.get(f'{uid}:GiftWait'):
            return m.reply(f'{k} ماتقدر تهدي الحين، تعال بعد {tm_left(r.ttl(f"{uid}:GiftWait"))} دقيقة')
        if have < qty:
            return m.reply(f'{k} ماعندك {qty} من {name}')
        r.hincrby(assets_key(uid), key, -qty)
        r.hincrby(assets_key(target), key, qty)
        r.set(f'{uid}:GiftWait', 1, ex=GIFT_COOLDOWN)
        return m.reply(f'🎁 تم اهداء {name} × {qty} الى {m.reply_to_message.from_user.mention}')


# ======================= المراهنة (انضمام وانهاء) =======================
def bet_join(m, k, uid, cid, cb=False, q=None):
    msg = (lambda t: q.answer(t, show_alert=True)) if cb else (lambda t: m.reply(f'{k} {t}'))
    with user_lock(cid, name='betlock') as got:   # قفل على المجموعة عشان ما يضيع لاعب لو دخلوا مع بعض
        if not got:
            return msg('حاول مرة ثانية')
        b = get_bet(cid)
        if not b:
            return msg('مافيه مراهنة شغالة')
        if uid in b['players']:
            return msg('انت داخل بالرهان من قبل')
        if not has_bank(uid):
            return msg('ماعندك حساب بنكي ارسل ( انشاء حساب بنكي )')
        with user_lock(uid) as ok:
            if not ok:
                return
            if get_floos(uid) < b['amount']:
                return msg(f'فلوسك ماتكفي ( المطلوب {fmt(b["amount"])} )')
            add_floos(uid, -b['amount'])
            b['players'].append(uid)
            save_bet(cid, b)
    if cb:
        q.answer(f'دخلت الرهان ✅ ( {len(b["players"])} لاعبين )')
    else:
        m.reply(f'{k} دخلت الرهان ✅ ( {len(b["players"])} لاعبين )')


def bet_finish(c, m, k, cid, b):
    if len(b['players']) < 2:
        return m.reply(f'{k} ما دخل احد معك للحين، ارسل `الغاء المراهنه` اذا تبي ترجع فلوسك')
    with user_lock(cid, name='betlock') as got:
        if not got:
            return m.reply(f'{k} حاول مرة ثانية')
        b = get_bet(cid)
        if not b:
            return
        r.delete(bet_key(cid))
    pot = b['amount'] * len(b['players'])
    prize = int(pot * 0.9)
    winner = random.choice(b['players'])
    add_floos(winner, prize)
    try:
        who = c.get_users(winner).mention
    except Exception:
        who = f'`{winner}`'
    return m.reply(f'🎊 فاز {who} بالرهان!\n↤ اللاعبين : {len(b["players"])}\n↤ الجائزة : {fmt(prize)} ريال 💵 (بعد ضريبة 10%)')


@Client.on_callback_query(filters.regex(r'^betjoin:-?\d+$'), group=0)
def betjoin_callback(c, q):
    cid = int(q.data.split(':')[1])
    if q.message.chat.id != cid:
        return q.answer()
    bet_join(None, '', q.from_user.id, cid, cb=True, q=q)


@Client.on_callback_query(filters.regex(r'^club:\d+:\d+$'), group=0)
def club_callback(c, q):
    _, uid, idx = q.data.split(':')
    uid, idx = int(uid), int(idx)
    if q.from_user.id != uid:
        return q.answer('هذا الزر مو لك', show_alert=True)
    name = r.get(f'{Dev_Esraa}:clubPending:{uid}')
    if not name:
        return q.answer('انتهت المهلة، ارسل انشاء نادي من جديد', show_alert=True)
    if get_club(uid):
        return q.answer('عندك نادي من قبل', show_alert=True)
    if idx >= len(TEAMS):
        return q.answer()
    tn, tp, power = TEAMS[idx]
    if r.sismember(f'{Dev_Esraa}:clubNames', norm(name)):
        return q.answer('الاسم انحجز، ارسل انشاء نادي من جديد', show_alert=True)
    with user_lock(uid) as ok:
        if not ok:
            return q.answer()
        if get_floos(uid) < tp:
            return q.answer(f'فلوسك ماتكفي ( {fmt(tp)} ريال )', show_alert=True)
        add_floos(uid, -tp)
        club = {'name': name, 'team': tn, 'power': power, 'w': 0, 'd': 0, 'l': 0, 'players': [], 'motto': ''}
        save_club(uid, club)
        r.sadd(f'{Dev_Esraa}:clubNames', norm(name))
        r.delete(f'{Dev_Esraa}:clubPending:{uid}')
    try:
        q.message.edit_text('✅ تم انشاء ناديك\n\n' + club_text(club) + f'\n↤ السعر : {fmt(tp)} ريال')
    except Exception:
        pass
    q.answer()
