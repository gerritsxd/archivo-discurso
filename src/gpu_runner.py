"""Process the downloaded appearances on the PC GPU, but give the GPU back when Gerrit plays.

    .venv\\Scripts\\python -u src\\gpu_runner.py [--once] [--max-hours 12]

Runs process.py one appearance at a time (--only <id>). Before each one, and every 10 s while it
runs, it checks whether the GPU is wanted elsewhere:
  - a game is running (any process started from a game library folder: Steam, Epic, Riot, Xbox,
    GOG, EA, Ubisoft; extra names and exceptions in config/gpu_guard.json), or
  - before starting: less free video memory than the job needs (another program is using it).
If so it stops the current appearance at once (the 8 GB card cannot hold both), waits until the
GPU is free again for a while, and starts that appearance over. Work files written in the last
seconds before the stop are removed, so a half-written transcript is never reused.

Order: appearances from the campaign period (since 2026-10-05) first, newest first; then the
backfill, newest first. Only one runner at a time (lock file). Exits when nothing is left.
Log: logs/gpu_runner.log. State for the resume checks: data/gpu_runner_status.json.
"""
import argparse
import ctypes
import json
import msvcrt
import subprocess
import sys
import time
from ctypes import wintypes
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, WORK, ITEMS = ROOT / "data" / "raw", ROOT / "data" / "work", ROOT / "data" / "items"
PY = sys.executable
GUARD = ROOT / "config" / "gpu_guard.json"
STATUS = ROOT / "data" / "gpu_runner_status.json"
LOCK = ROOT / "data" / "gpu_runner.lock"
CAMPAIGN_START = "2026-10-05"
NEED_MB = 5000        # large-v3 float16 peaks at ~4.2 GB, plus pyannote
POLL_S = 10
FREE_FOR_S = 120      # the GPU must stay free this long before (re)starting
GAME_DIRS = ["\\steamapps\\common\\", "\\epic games\\", "\\riot games\\", "\\xboxgames\\",
             "\\gog galaxy\\games\\", "\\gog games\\", "\\ea games\\", "\\ubisoft game launcher\\games\\"]
NOT_GAMES = ["\\epic games\\launcher\\"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def log(msg):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S}  {msg}"
    print(line, flush=True)
    with open(ROOT / "logs" / "gpu_runner.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def status(**kw):
    kw["updated"] = datetime.now().isoformat(timespec="seconds")
    STATUS.write_text(json.dumps(kw, ensure_ascii=False, indent=1), encoding="utf-8")


def guard_config():
    try:
        c = json.loads(GUARD.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        c = {}
    return ([s.lower() for s in c.get("extra_game_exes", [])],
            [s.lower() for s in c.get("not_games", [])])


# ---------------------------------------------------------------- what is running

_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_psapi = ctypes.WinDLL("psapi", use_last_error=True)
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000


def process_paths():
    arr = (wintypes.DWORD * 4096)()
    needed = wintypes.DWORD()
    if not _psapi.EnumProcesses(arr, ctypes.sizeof(arr), ctypes.byref(needed)):
        return []
    paths = []
    buf = ctypes.create_unicode_buffer(1024)
    for pid in arr[:needed.value // ctypes.sizeof(wintypes.DWORD)]:
        h = _k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not h:
            continue
        size = wintypes.DWORD(len(buf))
        if _k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
            paths.append(buf.value)
        _k32.CloseHandle(h)
    return paths


def game_running():
    """Name of a running game, or None."""
    extra, not_games = guard_config()
    for p in process_paths():
        low = p.lower()
        name = low.rsplit("\\", 1)[-1]
        if name in not_games or any(s in low for s in NOT_GAMES):
            continue
        if name in extra:
            return p.rsplit("\\", 1)[-1]
        if any(d in low for d in GAME_DIRS):
            return p.rsplit("\\", 1)[-1]
    return None


def free_mb():
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.total,memory.used", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=20).stdout
        total, used = (int(x) for x in out.strip().splitlines()[0].split(","))
        return total - used
    except Exception:
        return None


def busy(job_running):
    g = game_running()
    if g:
        return f"juego: {g}"
    if not job_running:
        f = free_mb()
        if f is not None and f < NEED_MB:
            return f"poca memoria de vídeo libre ({f} MB)"
    return None


# ---------------------------------------------------------------- the queue

def pending():
    excl = ROOT / "config" / "exclude.txt"
    skip = {l.split("#")[0].strip() for l in excl.read_text(encoding="utf-8").splitlines()} if excl.exists() else set()
    ids = [d.name for d in RAW.iterdir()
           if (d / "audio.wav").exists() and (d / "meta.json").exists() and d.name not in skip
           and not (ITEMS / f"{d.name}.json").exists()]
    # campaign first (newest first), then the backfill (newest first); ids start with the date
    return sorted(ids, key=lambda i: (i[:10] >= CAMPAIGN_START, i), reverse=True)


def failed_before(iid):
    return (WORK / iid / "runner_failed").exists()


def kill_tree(p):
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    try:
        p.wait(timeout=30)
    except subprocess.TimeoutExpired:
        pass


def drop_fresh_work(iid, since):
    """Remove work files written just before the stop: they may be half-written."""
    for f in (WORK / iid).glob("*.json"):
        if f.stat().st_mtime >= since:
            f.unlink(missing_ok=True)


def wait_free(reason):
    status(state="paused", reason=reason)
    log(f"pausa: {reason}")
    free_since = None
    while True:
        time.sleep(POLL_S)
        r = busy(job_running=False)
        if r:
            free_since = None
            continue
        free_since = free_since or time.time()
        if time.time() - free_since >= FREE_FOR_S:
            log("GPU libre otra vez")
            return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-hours", type=float, default=12, help="stop after this long (the next run continues)")
    args = ap.parse_args()
    (ROOT / "logs").mkdir(exist_ok=True)
    lock = open(LOCK, "a+")
    try:
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        print("another gpu_runner is already running; exiting")
        return
    t_end = time.time() + args.max_hours * 3600
    done = failed = 0
    while time.time() < t_end:
        todo = [i for i in pending() if not failed_before(i)]
        if not todo:
            break
        iid = todo[0]
        r = busy(job_running=False)
        if r:
            wait_free(r)
            continue
        status(state="running", item=iid, left=len(todo), done=done)
        log(f"empieza {iid} (quedan {len(todo)})")
        t0 = time.time()
        p = subprocess.Popen([PY, "-u", str(ROOT / "src" / "process.py"), "--only", iid],
                             stdout=open(ROOT / "logs" / "process_runner.log", "a", encoding="utf-8"),
                             stderr=subprocess.STDOUT, cwd=ROOT)
        stopped = None
        while p.poll() is None:
            time.sleep(POLL_S)
            stopped = busy(job_running=True)
            if stopped:
                kill_tree(p)
                drop_fresh_work(iid, time.time() - 3 * POLL_S)
                log(f"parado {iid}: {stopped}; se repetirá")
                break
        if stopped:
            wait_free(stopped)
            continue
        if (ITEMS / f"{iid}.json").exists():
            done += 1
            log(f"hecho {iid} en {time.time() - t0:.0f} s")
        else:
            failed += 1
            (WORK / iid).mkdir(parents=True, exist_ok=True)
            (WORK / iid / "runner_failed").write_text(datetime.now().isoformat(), encoding="utf-8")
            log(f"FALLO {iid}: ver logs/process_runner.log y data/work/{iid}/process.log (no se reintenta)")
    left = len([i for i in pending() if not failed_before(i)])
    status(state="idle", done=done, failed=failed, left=left)
    log(f"fin: {done} hechas, {failed} fallidas, {left} pendientes")


if __name__ == "__main__":
    main()
