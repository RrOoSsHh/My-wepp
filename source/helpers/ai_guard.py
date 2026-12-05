"""
منطق فحص الصور بالذكاء الاصطناعي (Claude Vision).
هذا الملف بدون اعتماد على pyrogram عشان يكون سهل الاختبار.
"""
import base64
import io
import json
import os
import re

API_URL = "https://api.anthropic.com/v1/messages"
API_VERSION = "2023-06-01"

MODEL = os.environ.get("AI_GUARD_MODEL", "claude-haiku-4-5-20251001")
THRESHOLD = float(os.environ.get("AI_GUARD_THRESHOLD", "0.7"))
MAX_SIDE = 1024

CATEGORIES = {
    "sexual": "محتوى إباحي",
    "gore": "محتوى دموي / عنف شديد",
}

SYSTEM_PROMPT = (
    "You are an image moderation classifier for a Telegram group. "
    "Classify the image into exactly one category:\n"
    "- sexual: explicit nudity, sexual acts, pornography, or any sexualized content involving minors.\n"
    "- gore: graphic real-world violence, dismemberment, visible severe injury or corpses.\n"
    "- none: everything else, including swimwear, fashion, art, cartoons, memes, "
    "medical or educational images, news photos without graphic injury, screenshots, food, etc.\n"
    "Be conservative: only flag clear violations. "
    "Reply with JSON only, no other text: "
    '{"category":"sexual|gore|none","confidence":0.0}'
)


def prepare_image(raw: bytes):
    """يصغر الصورة ويحولها JPEG عشان التكلفة والسرعة. يرجع bytes أو None."""
    try:
        from PIL import Image

        img = Image.open(io.BytesIO(raw))
        img.seek(0)
        img = img.convert("RGB")
        img.thumbnail((MAX_SIDE, MAX_SIDE))
        out = io.BytesIO()
        img.save(out, format="JPEG", quality=80)
        return out.getvalue()
    except Exception:
        return None


def parse_verdict(text: str):
    """يستخرج {"category","confidence"} من رد النموذج. يرجع None لو الرد غير مفهوم."""
    if not text:
        return None
    match = re.search(r"\{.*?\}", text, re.S)
    if not match:
        return None
    try:
        data = json.loads(match.group(0))
        category = str(data.get("category", "none")).lower().strip()
        confidence = float(data.get("confidence", 0))
    except Exception:
        return None
    if category not in ("sexual", "gore", "none"):
        return None
    return {"category": category, "confidence": max(0.0, min(1.0, confidence))}


def is_violation(verdict, threshold: float = None) -> bool:
    if not verdict:
        return False
    threshold = THRESHOLD if threshold is None else threshold
    return verdict["category"] in CATEGORIES and verdict["confidence"] >= threshold


async def classify(jpeg_bytes: bytes, api_key: str, post=None):
    """
    يرسل الصورة لـ Claude ويرجع verdict أو None عند أي خطأ (fail-open: ما نحذف شي لو صار خطأ).
    post: دالة async اختيارية للاختبار: post(url, headers, payload) -> dict
    """
    payload = {
        "model": MODEL,
        "max_tokens": 60,
        "system": SYSTEM_PROMPT,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": "image/jpeg",
                            "data": base64.b64encode(jpeg_bytes).decode(),
                        },
                    },
                    {"type": "text", "text": "Classify this image."},
                ],
            }
        ],
    }
    headers = {
        "x-api-key": api_key,
        "anthropic-version": API_VERSION,
        "content-type": "application/json",
    }
    try:
        if post is None:
            import httpx

            async with httpx.AsyncClient(timeout=30) as client:
                resp = await client.post(API_URL, headers=headers, json=payload)
                if resp.status_code != 200:
                    print(f"[ai_guard] API status {resp.status_code}")
                    return None
                data = resp.json()
        else:
            data = await post(API_URL, headers, payload)
        text = "".join(
            block.get("text", "")
            for block in data.get("content", [])
            if block.get("type") == "text"
        )
        return parse_verdict(text)
    except Exception as e:
        print(f"[ai_guard] error: {e}")
        return None
