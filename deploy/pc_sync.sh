#!/usr/bin/env bash
# PC side (Windows Task Scheduler, daily, or by hand): pull the VPS queue, download the audio
# (YouTube needs this residential IP), transcribe + diarize + name on the GPU, update the
# database on the VPS, rebuild the site and publish it to gerritsxd.com/discurso/.
set -u
cd "$(dirname "$0")/.."
VPS=ubuntu@gerritsxd.com
PY=.venv/Scripts/python.exe
mkdir -p logs data
exec >> logs/pc_sync.log 2>&1
echo "== $(date -u +%FT%TZ)"
# one sync at a time (the scheduled task fires every 2 h; a long GPU run can outlast that)
# The lock holds the owner's pid: a lock left behind by a shutdown or crash is taken over
# (it blocked every sync from 30 Oct to 10 Nov 2026 before this check existed).
LOCK=data/pc_sync.lock
if ! mkdir "$LOCK" 2>/dev/null; then
  OWNER=$(cat "$LOCK/pid" 2>/dev/null)
  if [ -n "$OWNER" ] && grep -qa pc_sync "/proc/$OWNER/cmdline" 2>/dev/null; then
    echo "another pc_sync is running (pid $OWNER); skip"; exit 0
  fi
  echo "stale lock (owner ${OWNER:-unknown} is gone); taking over"
fi
echo $$ > "$LOCK/pid"
trap 'rm -rf data/pc_sync.lock' EXIT
scp -q "$VPS:discurso/data/queue.csv" data/queue.csv || echo "queue pull failed, using local copy"
$PY -u src/fetch.py                              # the original M0 inventory (no-op once done)
[ -f data/queue.csv ] && $PY -u src/fetch.py --inventory data/queue.csv
# channel uploads beyond the RSS window (PC only): once a day, slow, YouTube rate-limits bursts
if [ ! -f data/backfill.stamp ] || [ "$(cat data/backfill.stamp)" != "$(date +%F)" ]; then
  $PY -u src/backfill_channels.py --since "${BACKFILL_SINCE:-2026-09-01}" && date +%F > data/backfill.stamp
fi
[ -f data/queue_backfill.csv ] && $PY -u src/fetch.py --inventory data/queue_backfill.csv
[ -f data/manual.csv ] && $PY -u src/fetch.py --inventory data/manual.csv --allow-shorts   # hand-added rows (Shorts allowed)
$PY -u src/gpu_runner.py --max-hours "${GPU_MAX_HOURS:-1.5}"       # GPU work, one at a time; pauses while a game runs; the next sync continues
$PY -u src/dedup.py                              # same event from two sources: keep one
scp -q config/exclude.txt "$VPS:discurso/config/exclude.txt"
# database on the VPS: push the item files, rebuild archivo.db (the API reads it live)
tar cf - -C data items | ssh "$VPS" 'mkdir -p ~/discurso/data && tar xmf - -C ~/discurso/data && cd ~/discurso && python3 -I src/build_db.py && set -a && . ~/armario/.env && set +a && python3 -I src/score_quotes.py && python3 -I src/tag_claims.py && python3 -I src/check_insults.py && python3 -I src/attack_graph.py && python3 -I src/find_contradictions.py && python3 -I src/check_attribution.py && python3 -I src/tone.py && python3 -I src/export_data.py'
$PY -I src/export_site.py
# publish: upload to a fresh dir, then swap, so visitors never see a half-copied site
tar czf - -C site . | ssh "$VPS" 'set -e; W=/var/www/gerritsxd; rm -rf $W/discurso.new; mkdir -p $W/discurso.new;
  tar xzmf - -C $W/discurso.new; rm -rf $W/discurso.old; [ -d $W/discurso ] && mv $W/discurso $W/discurso.old;
  mv $W/discurso.new $W/discurso; rm -rf $W/discurso.old'
echo "published"
