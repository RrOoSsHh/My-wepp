# -*- coding: utf-8 -*-
"""
أدوات مضافة من MAIKL:
الطقس • الاذان • التقويم • الزخرفة • الحاسبة • حساب العمر • معنى الاسم • النبذة • قوقل • قولي

ملاحظة: كل الميزات تشتغل بدون مفاتيح API او مواقع خارجية ميتة:
 - الطقس: open-meteo   - الاذان: aladhan   - الباقي محلي
"""
import ast, math, random, re, requests, traceback
from threading import Thread
from urllib.parse import quote
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from config import *
from helpers.Ranks import *
from helpers.extra_common import *
from helpers.maikl_data import BIO_M, BIO_F

FEATURES = {
    'الطقس': 'Weather', 'الاذان': 'Adhan', 'التقويم': 'Calendar', 'الزخرفه': 'Zkhrf',
    'الحاسبه': 'Calc', 'حساب العمر': 'Age', 'معنى الاسم': 'NameMean', 'النبذه': 'Bio',
    'قوقل': 'Google', 'قولي': 'SayIt',
}

DAYS_AR = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']  # weekday(): الاثنين=0
MONTHS_AR = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
HIJRI_AR = ['محرم', 'صفر', 'ربيع الأول', 'ربيع الآخر', 'جمادى الأولى', 'جمادى الآخرة', 'رجب', 'شعبان', 'رمضان',
            'شوال', 'ذو القعدة', 'ذو الحجة']

# ======================= الطقس =======================
WCODES = {
    0: 'صافي ☀️', 1: 'غالباً صافي 🌤', 2: 'غائم جزئياً ⛅', 3: 'غائم ☁️', 45: 'ضباب 🌫', 48: 'ضباب كثيف 🌫',
    51: 'رذاذ خفيف 🌦', 53: 'رذاذ 🌦', 55: 'رذاذ كثيف 🌦', 56: 'رذاذ متجمد 🌧', 57: 'رذاذ متجمد 🌧',
    61: 'مطر خفيف 🌧', 63: 'مطر 🌧', 65: 'مطر غزير 🌧', 66: 'مطر متجمد 🌧', 67: 'مطر متجمد غزير 🌧',
    71: 'ثلج خفيف ❄️', 73: 'ثلج ❄️', 75: 'ثلج كثيف ❄️', 77: 'حبات ثلج ❄️',
    80: 'زخات مطر 🌦', 81: 'زخات مطر 🌦', 82: 'زخات مطر قوية ⛈', 85: 'زخات ثلج ❄️', 86: 'زخات ثلج كثيفة ❄️',
    95: 'عاصفة رعدية ⛈', 96: 'عاصفة رعدية مع برد ⛈', 99: 'عاصفة رعدية شديدة ⛈',
}


def get_weather(city):
    g = requests.get('https://geocoding-api.open-meteo.com/v1/search',
                     params={'name': city, 'count': 1, 'language': 'ar'}, timeout=12).json()
    res = g.get('results')
    if not res:
        return None
    p = res[0]
    w = requests.get('https://api.open-meteo.com/v1/forecast', params={
        'latitude': p['latitude'], 'longitude': p['longitude'], 'timezone': 'auto', 'forecast_days': 1,
        'current': 'temperature_2m,apparent_temperature,relative_humidity_2m,pressure_msl,weather_code,wind_speed_10m',
        'daily': 'temperature_2m_max,temperature_2m_min',
    }, timeout=12).json()
    cur = w['current']
    place = p.get('name', city)
    if p.get('country'):
        place += f"، {p['country']}"
    return (f"• الطقس في : {place}\n"
            f"- الحالة : {WCODES.get(cur.get('weather_code'), 'غير معروفة')}\n"
            f"- درجة الحرارة : {round(cur['temperature_2m'])}° (الاحساس {round(cur['apparent_temperature'])}°)\n"
            f"- العظمى / الصغرى : {round(w['daily']['temperature_2m_max'][0])}° / {round(w['daily']['temperature_2m_min'][0])}°\n"
            f"- الرطوبة : {cur['relative_humidity_2m']}%\n"
            f"- الرياح : {round(cur['wind_speed_10m'])} كم/س\n"
            f"- الضغط : {round(cur['pressure_msl'])} hPa")


# ======================= الاذان =======================
def to12(t):
    m = re.match(r'(\d{1,2}):(\d{2})', t or '')
    if not m:
        return t
    h, mi = int(m.group(1)), m.group(2)
    suf = 'ص' if h < 12 else 'م'
    h = h % 12 or 12
    return f'{h}:{mi} {suf}'


def get_adhan(city):
    j = requests.get('https://api.aladhan.com/v1/timingsByAddress', params={'address': city}, timeout=12).json()
    if j.get('code') != 200:
        return None
    t = j['data']['timings']
    meta = j['data'].get('meta', {})
    tz = meta.get('timezone', '')
    return (f"• اوقات الاذان في : {city}\n"
            f"- الفجر : {to12(t['Fajr'])}\n- الشروق : {to12(t['Sunrise'])}\n- الظهر : {to12(t['Dhuhr'])}\n"
            f"- العصر : {to12(t['Asr'])}\n- المغرب : {to12(t['Maghrib'])}\n- العشاء : {to12(t['Isha'])}"
            + (f"\n- التوقيت : {tz}" if tz else ''))


# ======================= التقويم =======================
def to_hijri(dt):
    try:
        from hijri_converter import Gregorian
        h = Gregorian(dt.year, dt.month, dt.day).to_hijri()
        return h.year, h.month, h.day
    except Exception:
        j = requests.get(f'https://api.aladhan.com/v1/gToH/{dt.day:02d}-{dt.month:02d}-{dt.year}', timeout=10).json()
        h = j['data']['hijri']
        return int(h['year']), int(h['month']['number']), int(h['day'])


def calendar_text():
    n = now_ksa()
    hy, hm, hd = to_hijri(n)
    return (f"• الساعة : {to12(n.strftime('%H:%M'))}\n"
            f"• اليوم : {DAYS_AR[n.weekday()]}\n"
            f"• التاريخ الميلادي : {n.year}/{n.month}/{n.day}  ({n.day} {MONTHS_AR[n.month - 1]} {n.year})\n"
            f"• التاريخ الهجري : {hy}/{hm}/{hd}  ({hd} {HIJRI_AR[hm - 1]} {hy}هـ)")


# ======================= الزخرفة =======================
NO_JOIN = set('ادذرزوؤءةىإأآ ')


def tatweel(s):
    out = ''
    for i, ch in enumerate(s):
        out += ch
        nxt = s[i + 1] if i + 1 < len(s) else ''
        if ch not in NO_JOIN and re.match(r'[\u0621-\u064A]', ch) and re.match(r'[\u0621-\u064A]', nxt or ' ') \
                and nxt != ' ':
            out += 'ـ'
    return out


def _alpha(upper, lower):
    def f(s):
        o = ''
        for ch in s:
            if 'A' <= ch <= 'Z':
                o += chr(upper + ord(ch) - 65)
            elif 'a' <= ch <= 'z':
                o += chr(lower + ord(ch) - 97)
            else:
                o += ch
        return o
    return f


SMALLCAPS = dict(zip('abcdefghijklmnopqrstuvwxyz', 'ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢ'))
LATIN_STYLES = [
    _alpha(0x1D4D0, 0x1D4EA),  # bold script
    _alpha(0x1D56C, 0x1D586),  # bold fraktur
    _alpha(0x1D5D4, 0x1D5EE),  # sans bold
    _alpha(0x1D608, 0x1D622),  # sans italic
    _alpha(0x1D670, 0x1D68A),  # monospace
    _alpha(0x24B6, 0x24D0),  # circled
    lambda s: ''.join(SMALLCAPS.get(c.lower(), c) for c in s),
]
AR_STYLES = [
    lambda s: tatweel(s),
    lambda s: f'꧁༺ {s} ༻꧂',
    lambda s: f'❝ {tatweel(s)} ❞',
    lambda s: f'•「 {s} 」•',
    lambda s: f'⚘ {tatweel(s)} ⚘',
    lambda s: f'★彡 {s} 彡★',
    lambda s: f'⋆｡˚ {s} ˚｡⋆',
    lambda s: f'♛ {tatweel(s)} ♛',
    lambda s: f'✦ {s} ✦',
    lambda s: f'⟦ {tatweel(s)} ⟧',
    lambda s: f'🌹 {s} 🌹',
    lambda s: f'⚜ {tatweel(s)} ⚜',
]


def decorate(text):
    outs = []
    if re.search(r'[A-Za-z]', text):
        outs += [f(text) for f in LATIN_STYLES]
    if re.search(r'[\u0600-\u06FF]', text) or not outs:
        outs += [f(text) for f in AR_STYLES]
    return outs


# ======================= الحاسبة =======================
def safe_eval(expr):
    e = expr.replace('×', '*').replace('÷', '/').replace('^', '**')
    e = re.sub(r'√\s*(\d+(?:\.\d+)?)', r'sqrt(\1)', e).replace('√', 'sqrt')
    if not re.fullmatch(r'[0-9+\-*/().sqrt ]+', e) or len(e) > 80:
        raise ValueError('bad')

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return n.value
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.UAdd, ast.USub)):
            v = ev(n.operand)
            return v if isinstance(n.op, ast.UAdd) else -v
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add): return a + b
            if isinstance(n.op, ast.Sub): return a - b
            if isinstance(n.op, ast.Mult): return a * b
            if isinstance(n.op, ast.Div): return a / b
            if isinstance(n.op, ast.Pow):
                if abs(b) > 1000 or abs(a) > 1e6:
                    raise ValueError('big')
                return a ** b
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'sqrt' \
                and len(n.args) == 1 and not n.keywords:
            v = ev(n.args[0])
            if v < 0:
                raise ValueError('neg')
            return math.sqrt(v)
        raise ValueError('bad')

    v = ev(ast.parse(e, mode='eval'))
    if isinstance(v, complex):
        raise ValueError('complex')
    if isinstance(v, float):
        if v != v or v in (float('inf'), float('-inf')):
            raise ValueError('inf')
        v = int(v) if v == int(v) and abs(v) < 1e15 else round(v, 10)
    return v


CALC_ROWS = [
    [('AC', 'ac'), ('DEL', 'del'), ('(', 'lp'), (')', 'rp')],
    [('^', 'pow'), ('√', 'sqrt'), ('٪÷', 'div0'), ('÷', 'div')],
    [('7', '7'), ('8', '8'), ('9', '9'), ('×', 'mul')],
    [('4', '4'), ('5', '5'), ('6', '6'), ('-', 'sub')],
    [('1', '1'), ('2', '2'), ('3', '3'), ('+', 'add')],
    [('0', '0'), ('.', 'dot'), ('=', 'eq'), ('x', 'noop')],
]
CALC_CHARS = {'pow': '^', 'sqrt': '√', 'div': '÷', 'mul': '×', 'sub': '-', 'add': '+', 'lp': '(', 'rp': ')', 'dot': '.'}


def calc_markup(uid):
    rows = []
    for row in CALC_ROWS:
        btns = []
        for label, key in row:
            if key in ('div0', 'noop'):
                continue
            btns.append(InlineKeyboardButton(label, callback_data=f'calc:{uid}:{key}'))
        rows.append(btns)
    return InlineKeyboardMarkup(rows)


@Client.on_callback_query(filters.regex(r'^calc:\d+:\w+$'), group=0)
def calc_callback(c, q):
    _, uid, key = q.data.split(':')
    if q.from_user.id != int(uid):
        return q.answer('هذي الحاسبة مو لك، اطلب حاسبتك بـ ( الحاسبه )', show_alert=True)
    rk = f'{Dev_Esraa}:calc:{q.message.chat.id}:{q.message.id}'
    expr = r.get(rk) or ''
    if key == 'ac':
        expr = ''
    elif key == 'del':
        expr = expr[:-1]
    elif key == 'eq':
        if not expr:
            return q.answer()
        try:
            expr = str(safe_eval(expr))
        except ZeroDivisionError:
            expr = ''
            q.answer('ما تقدر تقسم على صفر', show_alert=True)
        except Exception:
            expr = ''
            q.answer('العملية غير صحيحة', show_alert=True)
    else:
        ch = CALC_CHARS.get(key, key)
        if len(expr) >= 60:
            return q.answer('طويلة مرة', show_alert=True)
        expr += ch
    if expr:
        r.set(rk, expr, ex=900)
    else:
        r.delete(rk)
    try:
        q.message.edit_text(f"🧮 الالة الحاسبة\n\n`{expr or '0'}`", reply_markup=calc_markup(uid))
    except Exception:
        pass
    q.answer()


# ======================= حساب العمر =======================
ZODIAC = [(1, 20, 'الجدي'), (2, 19, 'الدلو'), (3, 21, 'الحوت'), (4, 20, 'الحمل'), (5, 21, 'الثور'), (6, 22, 'الجوزاء'),
          (7, 23, 'السرطان'), (8, 23, 'الأسد'), (9, 23, 'العذراء'), (10, 23, 'الميزان'), (11, 22, 'العقرب'),
          (12, 22, 'القوس'), (13, 20, 'الجدي')]


def zodiac(mth, d):
    for m_, d_, name in ZODIAC:
        if (mth, d) < (m_, d_):
            return name
    return 'الجدي'


def season(mth):
    return 'الشتاء' if mth in (12, 1, 2) else 'الربيع' if mth in (3, 4, 5) else 'الصيف' if mth in (6, 7, 8) else 'الخريف'


def days_in_month(y, m_):
    import calendar
    return calendar.monthrange(y, m_)[1]


def age_text(d, mth, y):
    from datetime import datetime, date
    n = now_ksa()
    try:
        b = date(y, mth, d)
    except ValueError:
        return None
    today = n.date()
    if b > today or y < 1900:
        return None
    yy, mm, dd = today.year - b.year, today.month - b.month, today.day - b.day
    if dd < 0:
        mm -= 1
        pm = today.month - 1 or 12
        py = today.year if today.month > 1 else today.year - 1
        dd += days_in_month(py, pm)
    if mm < 0:
        yy -= 1
        mm += 12
    total_days = (today - b).days
    # عيد الميلاد القادم
    try:
        nb = date(today.year, mth, d)
    except ValueError:  # 29 فبراير
        nb = date(today.year, 3, 1)
    if nb <= today:
        try:
            nb = date(today.year + 1, mth, d)
        except ValueError:
            nb = date(today.year + 1, 3, 1)
    left = (nb - today).days
    hijri_age = round(total_days / 354.367, 1)
    return (f"• عمرك الميلادي : {yy} سنة و {mm} شهر و {dd} يوم\n"
            f"• عمرك الهجري : {hijri_age} سنة تقريباً\n"
            f"• عمرك بالأشهر : {yy * 12 + mm:,}\n"
            f"• عمرك بالأسابيع : {total_days // 7:,}\n"
            f"• عمرك بالأيام : {total_days:,}\n"
            f"• عمرك بالساعات : {total_days * 24 + n.hour:,}\n"
            f"• ولدت يوم : {DAYS_AR[b.weekday()]}\n"
            f"• فصل الميلاد : {season(mth)}\n"
            f"• برجك : {zodiac(mth, d)}\n"
            f"• عيد ميلادك القادم بعد : {left} يوم")


DATE_RE = re.compile(r'^(\d{1,2})\s*[/\-.]\s*(\d{1,2})\s*[/\-.]\s*(\d{4})$')


def parse_date(s):
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')).strip()
    mt = DATE_RE.match(s)
    return (int(mt.group(1)), int(mt.group(2)), int(mt.group(3))) if mt else None


# ======================= معنى الاسم =======================
_NAMES_RAW = """
محمد:الكثير الحمد، الذي تُحمد خصاله
احمد:الأكثر حمداً لله، والأجدر بالحمد
محمود:المحمود المثنى عليه
علي:الرفيع العالي القدر
عمر:العمارة والحياة الطويلة
عثمان:ولد الحبارى (طائر)، وقيل الحية الصغيرة
خالد:الباقي الخالد
سعد:السعادة والحظ الحسن
سعود:جمع سعد، اليُمن والبركة
فهد:الحيوان المفترس المعروف بالسرعة والرشاقة والقوة
سلطان:الحاكم، صاحب السلطة والنفوذ
فيصل:الحاكم الذي يفصل بين الحق والباطل، والسيف القاطع
عبدالله:العابد لله
عبدالرحمن:عبد الرحمن، العابد لله الرحمن
عبدالعزيز:عبد العزيز، العابد لله العزيز
ناصر:المعين والمؤيد
نايف:العالي المرتفع، والزائد
تركي:المنسوب إلى الترك
بندر:الميناء، وقيل التاجر (اسم فارسي الأصل)
سلمان:السالم من العيوب، من السلامة
فارس:راكب الفرس، والشجاع
راشد:المهتدي إلى الحق وسبيل الصواب
ماجد:الشريف الكريم صاحب المجد
يوسف:اسم نبي كريم من أصل عبري، قيل معناه الله يزيد
ابراهيم:اسم نبي كريم، قيل معناه أبو الجماهير
اسماعيل:اسم نبي كريم، ومعناه يسمع الله
يعقوب:اسم نبي كريم، وهو أيضاً ذكر الحجل
ادم:أبو البشر، وسمي بذلك لأنه خُلق من أديم الأرض
نوح:اسم نبي كريم
موسى:اسم نبي كريم
عيسى:اسم نبي كريم
سليمان:اسم نبي كريم
داود:اسم نبي كريم
يحيى:اسم نبي كريم، ومعناه الحي
زياد:الزيادة والنماء
زيد:الزيادة والنماء والخير
حمد:الثناء والشكر
حمزة:الأسد، الشديد القوي
حسن:الجميل الطيب
حسين:تصغير حسن، الجميل
طلال:المطر الخفيف، والبهاء والرونق
نواف:العالي المرتفع
مشعل:من يحمل الشعلة، المنير
منصور:المنتصر المؤيد بالنصر
مبارك:الذي حلّت فيه البركة
سالم:الناجي السليم من الآفات
صالح:الطيب غير الفاسد
صقر:طائر جارح معروف بقوته وحدة بصره
عادل:المنصف الذي يحكم بالعدل
عامر:المعمور، الحي العامر
ياسر:المتيسر السهل
يزيد:الذي يزداد وينمو
وليد:المولود حديثاً، الصغير
هشام:الكرم والسخاء
هاني:السعيد المطمئن
انس:الأنس والألفة والمودة
اسامه:الأسد
ايمن:الأكثر يُمناً وبركة
باسل:الشجاع
بدر:القمر عند اكتماله
جابر:الذي يجبر الكسر، المعين
جاسم:الضخم الكبير الجسم
جمال:الحسن والبهاء
حاتم:الحاكم القاطع بالأمر، ويرمز للكرم
رائد:القائد الذي يتقدم قومه ويستكشف لهم
رامي:الذي يرمي بالسهم
رياض:جمع روضة، البساتين
سامي:العالي الرفيع
شاكر:الذي يشكر النعمة
طارق:الطارق، ونجم الصبح
عدنان:المقيم، وهو جد العدنانيين
عماد:السند، وما يقوم عليه البيت
غازي:المجاهد المقاتل
فراس:الأسد، ومن الفراسة
فواز:الفائز
كريم:السخي الجواد
معاذ:الملتجأ المحمي
مهند:السيف الهندي
نبيل:الشريف الكريم ذو الشأن
هادي:الذي يرشد إلى الطريق
هيثم:فرخ العقاب، الصقر الصغير
وائل:الناجي الملتجئ
مالك:المالك، صاحب الملك
بسام:كثير الابتسام
ثامر:صاحب الثمر
جلال:العظمة والهيبة
حازم:الضابط للأمور ذو الرأي الحصيف
خليل:الصديق الصادق
شهاب:النجم المتوهج
قاسم:المقسِّم، العادل في القسمة
ممدوح:المحمود المثنى عليه
نادر:القليل الوجود، الثمين
نافع:المفيد
هلال:القمر في أول الشهر
وسام:الجمال والعلامة المميزة
فاطمه:المفطومة عن الرضاع
عائشه:الحية، صاحبة العيش الراضية
مريم:العابدة، وهو اسم السيدة العذراء عليها السلام
خديجه:المولودة قبل أوانها
زينب:شجرة حسنة المنظر طيبة الرائحة
نوره:المضيئة المنيرة، من النور
نور:الضياء
ساره:السيدة، والتي تسر الناظرين
هاجر:المهاجرة، وهي زوجة إبراهيم عليه السلام
اسماء:جمع اسم، السمو والرفعة
اروى:أنثى الوعل (تيس الجبل)، وتدل على الارتواء
لمى:سمرة محببة في الشفتين
ريم:الظبي الأبيض الخالص البياض
ريما:الظبية البيضاء
هند:مئة من الإبل، اسم عربي قديم
لينا:النعومة واللطف والرقة
دانه:اللؤلؤة الكبيرة
جود:الكرم والسخاء
شهد:العسل
رهف:الرقيق الناعم اللطيف
غاده:الفتاة الناعمة اللينة
هيا:الاستعداد، وكلمة حث على الشيء
لولوه:اللؤلؤة
الجوهره:الحجر الكريم النفيس
منيره:المضيئة التي تنشر النور
مها:بقر الوحش، ويُشبَّه بها جمال العيون
سمر:الحديث الليلي الممتع
سلمى:السالمة من العيوب
سلوى:التعزية والسلو عن الهموم
ليلى:من الليل، اسم عربي قديم
رنا:النظر المتأمل بإعجاب
رنيم:الصوت الجميل الرخيم
جنى:الثمر الناضج
جميله:الحسناء
حنان:الرحمة والعطف
حصه:النصيب والقسمة
عبير:الرائحة الطيبة الزكية
عهد:الوعد والميثاق
غلا:ارتفاع قدر الشيء وعزته
مروه:الحجارة البيضاء الصلبة، وهي جبل بمكة
منى:الأمنيات
ندى:قطرات الماء على النبات صباحاً، والكرم
نجلاء:الواسعة العينين
هدى:الرشاد والدلالة على الخير
هبه:العطية
وفاء:الالتزام بالعهد
ياسمين:زهرة بيضاء عطرة
يارا:الصديقة (اسم فارسي الأصل)
امل:الرجاء
امنه:ذات الأمان والاطمئنان
ايمان:التصديق واليقين
بسمه:الابتسامة
بشرى:الخبر السار
جواهر:جمع جوهرة
ديمه:المطر الدائم الهادئ
رزان:الرزينة الرصينة
رغد:سعة العيش وطيبه
زهره:الوردة، والجمال
سجى:السكون والهدوء
شذى:الرائحة الطيبة
شيماء:ذات الشيمة والأخلاق الحسنة
لجين:الفضة
مرام:الغاية والمقصد المطلوب
ميسون:الجميلة الوجه
نوف:العلو والارتفاع والزيادة
نجود:الأرض المرتفعة
اريج:الرائحة الطيبة
بدور:جمع بدر، البدور المنيرة
رحمه:الرأفة والعطف
سديم:الضباب الرقيق
عاليه:الرفيعة المرتفعة
فرح:السرور
فجر:بداية النهار
ملاك:المخلوق النوراني، وتدل على الطهر
وجدان:الشعور والإحساس
ورود:جمع وردة
وعد:العهد
سلسبيل:الماء العذب السلس، وهي عين في الجنة
جنه:البستان، ودار النعيم
تهاني:جمع تهنئة
"""
NAMES = {}
for _l in _NAMES_RAW.strip().split('\n'):
    _n, _m = _l.split(':', 1)
    NAMES[norm(_n).replace(' ', '')] = _m.strip()


def name_meaning(name):
    k = norm(name).replace(' ', '')
    if k in NAMES:
        return NAMES[k]
    if k.startswith('ال') and k[2:] in NAMES:
        return NAMES[k[2:]]
    return None


# ======================= المعالج الرئيسي =======================
@Client.on_message(filters.text & filters.group, group=50)
def utilitiesHandler(c, m):
    Thread(target=utilitiesSafe, args=(c, m)).start()


def utilitiesSafe(c, m):
    try:
        utilitiesFunc(c, m)
    except Exception:
        traceback.print_exc()


def utilitiesFunc(c, m):
    g = gate(m)
    if not g:
        return
    text, k = g
    uid, cid = m.from_user.id, m.chat.id
    nt = norm(text)

    if handle_toggle(m, k, text, FEATURES):
        return

    # ---------- الطقس ----------
    mt = re.match(r'^(?:الطقس|طقس) (.+)$', nt)
    if mt and not feature_off(cid, 'Weather'):
        wait = m.reply(f'{k} لحظة اجيب الطقس…')
        try:
            res = get_weather(text.split(None, 1)[1].strip())
        except Exception:
            res = None
        return wait.edit(res or f'{k} ما لقيت هالمدينة، تأكد من الاسم')

    # ---------- الاذان ----------
    mt = re.match(r'^(?:الاذان|اذان) (.+)$', nt)
    if mt and not feature_off(cid, 'Adhan'):
        wait = m.reply(f'{k} لحظة اجيب الاوقات…')
        try:
            res = get_adhan(text.split(None, 1)[1].strip())
        except Exception:
            res = None
        return wait.edit(res or f'{k} ما لقيت هالمدينة، تأكد من الاسم')

    # ---------- التقويم ----------
    if nt in ('التقويم', 'تقويم') and not feature_off(cid, 'Calendar'):
        try:
            return m.reply(calendar_text())
        except Exception:
            return m.reply(f'{k} تعذر جلب التقويم الحين')

    # ---------- الزخرفة ----------
    mt = re.match(r'^زخرفه (.+)$', nt)
    if mt and not feature_off(cid, 'Zkhrf'):
        src = text.split(None, 1)[1].strip()
        if len(src) > 30:
            return m.reply(f'{k} الزخرفة لين 30 حرف بس')
        outs = decorate(src)
        body = '\n'.join(f'{i}- `{o}`' for i, o in enumerate(outs, 1))
        return m.reply(f'↤ قائمة الزخرفة\n━━━━━━━━\n{body}')

    # ---------- الحاسبة ----------
    if nt in ('الحاسبه', 'اله حاسبه', 'الاله الحاسبه', 'حاسبه') and not feature_off(cid, 'Calc'):
        return m.reply('🧮 الالة الحاسبة\n\n`0`', reply_markup=calc_markup(uid))

    # ---------- حساب العمر ----------
    mt = re.match(r'^احسب (?:عمري|العمر)(?: (.+))?$', nt)
    if mt and not feature_off(cid, 'Age'):
        if mt.group(1):
            d = parse_date(mt.group(1))
            res = age_text(*d) if d else None
            return m.reply(res or f'{k} صيغة العمر خطأ\nمثال: `احسب عمري 20/2/2002`')
        r.set(f'{cid}:ageWait:{uid}{Dev_Esraa}', 1, ex=60)
        return m.reply(f'{k} ارسل تاريخ ميلادك بهالصيغة :\nيوم/شهر/سنة\nمثال : `20/2/2002`')
    if r.get(f'{cid}:ageWait:{uid}{Dev_Esraa}'):
        d = parse_date(text)
        if d:
            r.delete(f'{cid}:ageWait:{uid}{Dev_Esraa}')
            res = age_text(*d)
            return m.reply(res or f'{k} صيغة العمر خطأ\nمثال: `20/2/2002`')

    # ---------- معنى الاسم ----------
    mt = re.match(r'^معني (?:الاسم|اسم) (.+)$', nt)  # norm يحول ى->ي
    if mt and not feature_off(cid, 'NameMean'):
        name = mt.group(1).strip()
        mean = name_meaning(name)
        if not mean:
            return m.reply(f'{k} ما عندي معنى لهالاسم للحين')
        return m.reply(f'• الاسم : {name}\n• المعنى : {mean}')

    # ---------- النبذة ----------
    if nt in ('نبذه', 'اعطني بايو') and not feature_off(cid, 'Bio'):
        kb = InlineKeyboardMarkup([[InlineKeyboardButton('شباب', callback_data=f'bio:{uid}:m'),
                                    InlineKeyboardButton('بنات', callback_data=f'bio:{uid}:f')]])
        return m.reply(f'{k} اختر نوع النبذة', reply_markup=kb)

    # ---------- قوقل ----------
    mt = re.match(r'^قوقل (.+)$', nt)
    if mt and not feature_off(cid, 'Google'):
        q = text.split(None, 1)[1].strip()
        kb = InlineKeyboardMarkup([[InlineKeyboardButton(
            'اضغط هنا', url='https://www.google.com/search?q=' + quote(q) + '&hl=ar')]])
        return m.reply(f'{k} اضغط على الزر عشان تشوف نتايج بحثك :\n{q[:100]}', reply_markup=kb)

    # ---------- قولي ----------
    mt = re.match(r'^(?:قولي|قول) (.+)$', nt)
    if mt and not feature_off(cid, 'SayIt'):
        said = text.split(None, 1)[1].strip()[:1000]
        return m.reply(said, parse_mode=ParseMode.DISABLED)


@Client.on_callback_query(filters.regex(r'^bio:\d+:[mf]$'), group=0)
def bio_callback(c, q):
    _, uid, kind = q.data.split(':')
    if q.from_user.id != int(uid):
        return q.answer('هذا الزر مو لك', show_alert=True)
    lst = BIO_M if kind == 'm' else BIO_F
    kb = InlineKeyboardMarkup([[InlineKeyboardButton('نبذة ثانية', callback_data=q.data)]])
    try:
        q.message.edit_text(random.choice(lst), reply_markup=kb)
    except Exception:
        pass
    q.answer()
