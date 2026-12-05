#!/bin/sh
set -e

: "${BOT_TOKEN:?ضع BOT_TOKEN في ملف .env}"
: "${OWNER_ID:?ضع OWNER_ID في ملف .env}"

cd /app/source

# بيانات التشغيل تجي من المتغيرات وما تنخزن داخل الصورة
printf '%s' "$BOT_TOKEN" > token.txt
printf '%s' "$OWNER_ID" > Dev.txt
rm -f information.py config.py

# ملفات sqlite تنحفظ في /data عشان ما تضيع مع اعادة بناء الحاوية
for f in ytdb.sqlite sounddb.sqlite wsdb.sqlite; do
  ln -sf "/data/$f" "$f"
done

# تحديث مالك البوت في Redis لو تغير OWNER_ID
python - <<PY
import os, redis
r = redis.Redis(os.environ.get("REDIS_HOST", "localhost"), decode_responses=True)
r.set(os.environ["BOT_TOKEN"].split(":")[0] + "botowner", os.environ["OWNER_ID"])
PY

python main.py &
MAIN=$!
trap 'kill $MAIN 2>/dev/null' TERM INT

# main.py يكتب config.py عند التشغيل، ننتظره قبل تشغيل المنظف
i=0
while [ ! -f config.py ] && [ $i -lt 60 ]; do
  sleep 1
  i=$((i+1))
done
python clean.py &

wait $MAIN
