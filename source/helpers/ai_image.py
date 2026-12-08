# -*- coding: utf-8 -*-
"""
AI image moderation core (vision judge) powered by the Gemini API:
download image -> downscale -> ask Gemini for a one-word verdict -> parse it.
Pure logic, no Telegram objects in here.
"""
import base64, io, os, time, logging, threading
from collections import deque
import requests
from config import r, Dev_Esraa

log = logging.getLogger("ai_image")

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
DEFAULT_MODEL = "gemini-2.5-flash,gemini-2.5-flash-lite"   # comma list = fallback chain
DEFAULT_MAX_WIDTH = 600
CALLS_PER_MINUTE = int(os.environ.get("AI_IMAGE_CALLS_PER_MIN", "40"))

DEFAULT_RULES = """You are an image moderation judge for a Telegram group.
Decide whether the image (and its caption, if any) violates the group rules.

Mark as VIOLATION when the image contains:
- nudity, pornography or sexually explicit / suggestive content
- graphic gore, mutilation, or extreme violence
- advertising or promotion: contact handles, phone numbers, links, QR codes,
  "join my channel/group" banners
- scams: fake investment, crypto/airdrop giveaways, gambling, loan or
  "easy money" offers, fake job offers
- illegal drugs or weapons being sold
- extremist or hate propaganda

Everything else is OK: normal photos, memes, screenshots of ordinary chats,
selfies, food, products shown without a sales pitch, news images.
When truly unsure, answer ok.

Reply with exactly one word: violation or ok."""

# Gemini blocks some content by itself; for a moderation bot that refusal is
# itself a strong "violation" signal, and we must switch the soft filters off
# so the model is allowed to look at the image at all.
SAFETY_OFF = [
    {"category": c, "threshold": "BLOCK_NONE"}
    for c in ("HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH",
              "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT")
]
BLOCK_REASONS = ("SAFETY", "PROHIBITED_CONTENT", "BLOCKLIST", "IMAGE_SAFETY")


def _setting(name, env, default=""):
    v = r.get(f"{Dev_Esraa}:aiimg:{name}")
    if v:
        return v
    return os.environ.get(env, default)


def get_cfg():
    return {
        "key": _setting("key", "GEMINI_API_KEY"),
        "models": [x.strip() for x in _setting("model", "GEMINI_MODEL", DEFAULT_MODEL).split(",") if x.strip()],
        "max_w": int(_setting("maxw", "AI_IMAGE_MAX_WIDTH", str(DEFAULT_MAX_WIDTH)) or DEFAULT_MAX_WIDTH),
    }


def load_rules():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # مجلد source
    for p in (os.path.join(base, "prompts", "image_rules.txt"), "prompts/image_rules.txt"):
        try:
            if os.path.exists(p):
                with open(p, "r", encoding="utf-8") as f:
                    t = f.read().strip()
                if t:
                    return t
        except Exception as e:
            log.warning("rules load failed: %s", e)
    return DEFAULT_RULES


_calls = deque()
_lock = threading.Lock()


def allow_call():
    """Cap on paid API calls (per minute, global)."""
    now = time.time()
    with _lock:
        while _calls and now - _calls[0] > 60:
            _calls.popleft()
        if len(_calls) >= CALLS_PER_MINUTE:
            return False
        _calls.append(now)
        return True


def prepare_image(raw, max_w=DEFAULT_MAX_WIDTH):
    """Return downscaled JPEG bytes, or None if it is not a readable image."""
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(raw))
        im.seek(0)
        if im.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", im.size, (255, 255, 255))
            im = im.convert("RGBA")
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert("RGB")
        if im.width > max_w:
            h = max(1, int(im.height * max_w / im.width))
            im = im.resize((max_w, h))
        out = io.BytesIO()
        im.save(out, "JPEG", quality=80)
        return out.getvalue()
    except Exception as e:
        log.warning("prepare_image failed: %s", e)
        return None


def parse_verdict(raw):
    """True = violation, False = ok, None = unparseable."""
    s = (raw or "").strip().lower().lstrip("\"'`*# ")
    if not s:
        return None
    if s.startswith(("violation", "violat", "yes", "spam", "unsafe", "block", "y,", "مخالف", "نعم")) or s == "y":
        return True
    if s.startswith(("ok", "no", "safe", "clean", "allowed", "n,", "not ", "سليم", "لا", "طبيعي")) or s == "n":
        return False
    return None


def _ask(cfg, model, jpeg, caption):
    """Return the model's text. If Gemini itself refused the image on safety
    grounds, return "violation"."""
    text = "Judge this image."
    if caption:
        text += "\nCaption: " + caption[:900]
    gen = {"maxOutputTokens": 32, "temperature": 0}
    if "2.5" in model and "pro" not in model:
        gen["thinkingConfig"] = {"thinkingBudget": 0}   # keep the whole budget for the answer
    payload = {
        "systemInstruction": {"parts": [{"text": load_rules()}]},
        "contents": [{"role": "user", "parts": [
            {"text": text},
            {"inline_data": {"mime_type": "image/jpeg",
                             "data": base64.b64encode(jpeg).decode()}},
        ]}],
        "generationConfig": gen,
        "safetySettings": SAFETY_OFF,
    }
    resp = requests.post(
        GEMINI_URL.format(model=model),
        headers={"x-goog-api-key": cfg["key"], "Content-Type": "application/json"},
        json=payload, timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()
    block = (data.get("promptFeedback") or {}).get("blockReason")
    if block:
        return "violation" if block in BLOCK_REASONS else ""
    cands = data.get("candidates") or []
    if not cands:
        return ""
    c0 = cands[0]
    parts = (c0.get("content") or {}).get("parts") or []
    out = "".join(p.get("text", "") for p in parts).strip()
    if not out and c0.get("finishReason") in BLOCK_REASONS:
        return "violation"
    return out


def judge(raw_image, caption=""):
    """
    True  -> violation
    False -> ok
    None  -> could not judge (no key / rate limit / API error). Callers must
             treat None as "do nothing" (fail-open) so an outage never deletes
             innocent images.
    """
    cfg = get_cfg()
    if not cfg["key"]:
        log.warning("ai_image: no Gemini API key configured")
        return None
    jpeg = prepare_image(raw_image, cfg["max_w"])
    if not jpeg:
        return None
    if not allow_call():
        log.warning("ai_image: rate limit reached, skipping")
        return None
    for model in cfg["models"]:          # Gemini model fallback chain
        try:
            v = parse_verdict(_ask(cfg, model, jpeg, caption))
            if v is not None:
                return v
            log.warning("ai_image: unparseable verdict from %s", model)
        except Exception as e:
            # never log the exception object itself: requests puts the URL in it
            log.warning("ai_image: model %s failed: %s", model, type(e).__name__)
    return None
