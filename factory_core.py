"""
منطق المصنع (بدون تيليجرام): تسجيل البوتات، نسخ المجلدات، تشغيل وايقاف العمليات.
يشتغل على ويندوز ولينكس بدون screen ولا sudo.
"""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import threading
import time
from pathlib import Path

import psutil
import requests

ROOT = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "source"
UPDATE_DIR = ROOT / "update"
BOTS_DIR = ROOT / "bots"

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{5,32}$")

# ملفات تخص كل بوت (ما تنسخ من المصدر ولا تنكتب فوقها بالتحديث)
RUNTIME_IGNORE = shutil.ignore_patterns(
    "__pycache__", "*.pyc", "*.session", "*.session-journal",
    "*.sqlite", "*.sqlite-journal", "config.py", "information.py",
    "token.txt", "Dev.txt", "bot.log", "clean.log", "bot.log.1", "clean.log.1",
)

MAX_LOG_BYTES = 5 * 1024 * 1024


def valid_username(name: str) -> bool:
    return bool(name) and bool(USERNAME_RE.match(name))


def clean_username(text: str) -> str:
    return (text or "").strip().lstrip("@").strip()


def get_me(token: str):
    """('ok', info) | ('invalid', None) لو التوكن غلط | ('error', None) لو مشكلة شبكة."""
    try:
        resp = requests.get(f"https://api.telegram.org/bot{token}/getMe", timeout=15)
    except requests.RequestException:
        return "error", None
    if resp.status_code in (401, 404):
        return "invalid", None
    try:
        data = resp.json()
    except ValueError:
        return "error", None
    if resp.status_code == 200 and data.get("ok"):
        return "ok", data["result"]
    return "invalid", None


def _alive(pid, ctime) -> bool:
    if not pid:
        return False
    try:
        p = psutil.Process(pid)
        if p.status() == psutil.STATUS_ZOMBIE:
            return False
        return p.is_running() and abs(p.create_time() - (ctime or 0)) < 3
    except psutil.Error:
        return False


def _kill_tree(pid):
    try:
        root = psutil.Process(pid)
        procs = root.children(recursive=True) + [root]
    except psutil.Error:
        return
    for p in procs:
        try:
            p.terminate()
        except psutil.Error:
            pass
    _, alive = psutil.wait_procs(procs, timeout=5)
    for p in alive:
        try:
            p.kill()
        except psutil.Error:
            pass


def _rmtree(path: Path):
    def onerror(func, p, exc):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except Exception:
            pass

    for _ in range(3):
        if not path.exists():
            return
        shutil.rmtree(path, onerror=onerror)
        if path.exists():
            time.sleep(1)


class Registry:
    """سجل البوتات المصنوعة في ملف JSON."""

    def __init__(self, path: Path):
        self.path = path
        self.lock = threading.RLock()
        self.data = self._load()

    def _load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                data = json.load(f)
            data.setdefault("bots", {})
            return data
        except (OSError, ValueError):
            return {"bots": {}}

    def save(self):
        with self.lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            os.replace(tmp, self.path)

    def get(self, username):
        with self.lock:
            return self.data["bots"].get(username)

    def all(self):
        with self.lock:
            return dict(self.data["bots"])

    def put(self, username, entry):
        with self.lock:
            self.data["bots"][username] = entry
            self.save()

    def remove(self, username):
        with self.lock:
            self.data["bots"].pop(username, None)
            self.save()


class BotManager:
    def __init__(self, bots_dir: Path = BOTS_DIR, source_dir: Path = SOURCE_DIR,
                 update_dir: Path = UPDATE_DIR, extra_env=None, cleaner_delay=8):
        self.bots_dir = bots_dir
        self.source_dir = source_dir
        self.update_dir = update_dir
        self.extra_env = dict(extra_env or {})
        self.cleaner_delay = cleaner_delay
        self.bots_dir.mkdir(parents=True, exist_ok=True)
        self.registry = Registry(bots_dir / "registry.json")
        self._stop_supervisor = threading.Event()

    # ---------- مساعدات ----------
    def folder(self, username) -> Path:
        if not valid_username(username):
            raise ValueError("invalid username")
        return self.bots_dir / f"@{username}"

    def exists(self, username) -> bool:
        return valid_username(username) and (
            self.registry.get(username) is not None or self.folder(username).exists()
        )

    def token_of(self, username):
        try:
            return (self.folder(username) / "token.txt").read_text(encoding="utf-8").strip()
        except OSError:
            return None

    def _spawn(self, folder: Path, script: str, logname: str):
        env = os.environ.copy()
        env.update({"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
        env.update(self.extra_env)
        logpath = folder / logname
        try:
            if logpath.exists() and logpath.stat().st_size > MAX_LOG_BYTES:
                os.replace(logpath, folder / (logname + ".1"))
        except OSError:
            pass
        kwargs = {}
        if os.name == "nt":
            kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
        else:
            kwargs["start_new_session"] = True
        with open(logpath, "ab") as log:
            proc = subprocess.Popen(
                [sys.executable, "-u", script], cwd=str(folder), env=env,
                stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, **kwargs,
            )
        try:
            ctime = psutil.Process(proc.pid).create_time()
        except psutil.Error:
            ctime = time.time()
        return proc.pid, ctime

    # ---------- انشاء وحذف ----------
    def create(self, username, bot_id, token, dev_id):
        folder = self.folder(username)
        if folder.exists():
            raise FileExistsError(username)
        try:
            shutil.copytree(self.source_dir, folder, ignore=RUNTIME_IGNORE)
            (folder / "token.txt").write_text(token.strip(), encoding="utf-8")
            (folder / "Dev.txt").write_text(str(dev_id), encoding="utf-8")
        except Exception:
            _rmtree(folder)  # ما نخلي مجلد ناقص
            raise
        entry = {
            "bot_id": str(bot_id), "username": username, "dev_id": int(dev_id),
            "created": int(time.time()), "stopped": False,
            "main_pid": None, "main_ctime": None, "clean_pid": None, "clean_ctime": None,
        }
        self.registry.put(username, entry)
        return entry

    def delete(self, username):
        self.stop(username, mark=False)
        _rmtree(self.folder(username))
        self.registry.remove(username)

    # ---------- تشغيل وايقاف ----------
    def status(self, username):
        e = self.registry.get(username)
        if not e:
            return False, False
        return (_alive(e.get("main_pid"), e.get("main_ctime")),
                _alive(e.get("clean_pid"), e.get("clean_ctime")))

    def start(self, username):
        """يرجع 'started' او 'already'. ينشغل المنظف بعد ما البوت يجهز."""
        e = self.registry.get(username)
        if not e:
            raise KeyError(username)
        main_up, clean_up = self.status(username)
        folder = self.folder(username)
        e["stopped"] = False
        if main_up:
            if not clean_up:
                self._start_cleaner_later(username)
            self.registry.put(username, e)
            return "already"
        try:
            (folder / "config.py").unlink()
        except OSError:
            pass
        pid, ctime = self._spawn(folder, "main.py", "bot.log")
        e.update(main_pid=pid, main_ctime=ctime, clean_pid=None, clean_ctime=None)
        self.registry.put(username, e)
        self._start_cleaner_later(username)
        return "started"

    def _start_cleaner_later(self, username):
        def run():
            folder = self.folder(username)
            deadline = time.time() + 90
            while time.time() < deadline and not (folder / "config.py").exists():
                time.sleep(1)
            time.sleep(self.cleaner_delay)
            e = self.registry.get(username)
            if not e or e.get("stopped"):
                return
            if _alive(e.get("clean_pid"), e.get("clean_ctime")):
                return
            if not _alive(e.get("main_pid"), e.get("main_ctime")):
                return
            pid, ctime = self._spawn(folder, "clean.py", "clean.log")
            e = self.registry.get(username) or e
            e.update(clean_pid=pid, clean_ctime=ctime)
            self.registry.put(username, e)

        threading.Thread(target=run, daemon=True).start()

    def stop(self, username, mark=True):
        """يرجع True لو كان شغال وانوقف."""
        e = self.registry.get(username)
        if not e:
            return False
        was = any(self.status(username))
        for key in ("main", "clean"):
            if _alive(e.get(f"{key}_pid"), e.get(f"{key}_ctime")):
                _kill_tree(e[f"{key}_pid"])
            e[f"{key}_pid"] = None
            e[f"{key}_ctime"] = None
        if mark:
            e["stopped"] = True
        self.registry.put(username, e)
        return was

    def restart(self, username):
        self.stop(username, mark=False)
        return self.start(username)

    def start_all(self, stagger=3.0):
        started = 0
        for username in list(self.registry.all()):
            if self.start(username) == "started":
                started += 1
                time.sleep(stagger)
        return started

    def update_all(self, restart=True):
        """ينسخ ملفات مجلد update لكل البوتات وللمصدر. يرجع عدد البوتات المحدثة."""
        if not self.update_dir.exists() or not any(self.update_dir.iterdir()):
            raise FileNotFoundError(str(self.update_dir))
        count = 0
        for username in list(self.registry.all()):
            running = any(self.status(username))
            shutil.copytree(self.update_dir, self.folder(username),
                            dirs_exist_ok=True, ignore=RUNTIME_IGNORE)
            if restart and running:
                self.restart(username)
            count += 1
        shutil.copytree(self.update_dir, self.source_dir, dirs_exist_ok=True, ignore=RUNTIME_IGNORE)
        return count

    # ---------- مراقب: يعيد تشغيل البوتات اللي وقفت لوحدها ----------
    def reconcile(self):
        revived = []
        for username, e in self.registry.all().items():
            if e.get("stopped") or not self.folder(username).exists():
                continue
            main_up, clean_up = self.status(username)
            if not main_up:
                self.start(username)
                revived.append(username)
            elif not clean_up:
                self._start_cleaner_later(username)
        return revived

    def supervise(self, interval=30):
        def loop():
            while not self._stop_supervisor.wait(interval):
                try:
                    self.reconcile()
                except Exception as exc:
                    print(f"[factory] supervisor error: {exc}")

        threading.Thread(target=loop, daemon=True).start()

    def shutdown_supervisor(self):
        self._stop_supervisor.set()

    # ---------- بيانات من Redis ----------
    def stats(self, r, username):
        e = self.registry.get(username)
        if not e:
            return 0, 0
        bid = e["bot_id"]
        return r.scard(f"enablelist:{bid}"), r.scard(f"{bid}:UsersList")

    def global_ban(self, r, user_id, on=True):
        """يطبق الحظر العام على كل البوتات (نفس مفاتيح بوت الحماية)."""
        for e in self.registry.all().values():
            bid = e["bot_id"]
            if on:
                r.set(f"{user_id}:gban:{bid}", 1)
                r.sadd(f"listGBAN:{bid}", user_id)
            else:
                r.delete(f"{user_id}:gban:{bid}")
                r.srem(f"listGBAN:{bid}", user_id)

    def wipe_redis(self, r, bot_id):
        n = 0
        for key in r.scan_iter(match=f"*{bot_id}*", count=500):
            r.delete(key)
            n += 1
        return n
