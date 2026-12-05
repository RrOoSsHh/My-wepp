"""اسم البوت للنداء: "ماكس امر" أو "max امر" يشتغلون مثل "امر" بدون اسم."""

# الاسم الافتراضي، ولكل اسم أسماء بديلة (انجليزي)
DEFAULT_NAME = 'ماكس'
ALIASES = {'ماكس': ('max',)}


def strip_botname(text, name):
    """يشيل اسم البوت (او بديله) من بداية الرسالة لو كانت تبدأ فيه."""
    if text.startswith(f'{name} '):
        return text.replace(f'{name} ', '')
    for alias in ALIASES.get(name, ()):
        n = len(alias) + 1
        if text[:n].lower() == f'{alias} ':
            return text[n:]
    return text
