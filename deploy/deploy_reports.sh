#!/usr/bin/env bash
# One-off: ship the "¿Algún error?" reports (POST /api/report) to the VPS.
# Copies api.py + reports.py, adds the nginx route with its own per-IP limit (6/min),
# restarts the API, then rebuilds and publishes the site (pc_sync's last two steps).
set -euo pipefail
cd "$(dirname "$0")/.."
VPS=ubuntu@gerritsxd.com
scp -q src/api.py src/reports.py "$VPS:discurso/src/"
ssh "$VPS" 'bash -s' <<'REMOTE'
set -euo pipefail
F=/etc/nginx/sites-available/gerritsxd
if ! grep -q "api/report" "$F"; then
  sudo cp "$F" ~/discurso/nginx-gerritsxd.backup-$(date +%Y%m%d%H%M)
  sudo python3 - "$F" <<'PY'
import sys
p = sys.argv[1]; s = open(p).read()
zone = "limit_req_zone $binary_remote_addr zone=discurso_api:2m rate=10r/s;\n"
anchor = "    location = /discurso/api/ask {"
block = """    location = /discurso/api/report {
        access_log off;
        limit_req zone=discurso_report burst=3 nodelay;
        limit_req_status 429;
        proxy_pass http://127.0.0.1:8431/api/report;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        client_max_body_size 4k;
    }
"""
assert s.count(zone) == 1 and s.count(anchor) == 1
s = s.replace(zone, zone + "limit_req_zone $binary_remote_addr zone=discurso_report:1m rate=6r/m;\n")
open(p, "w").write(s.replace(anchor, block + anchor))
PY
  sudo nginx -t
  sudo systemctl reload nginx
fi
sudo systemctl restart discurso-api
sleep 1
systemctl is-active discurso-api
REMOTE
PY=.venv/Scripts/python.exe
$PY -I src/export_site.py
tar czf - -C site . | ssh "$VPS" 'set -e; W=/var/www/gerritsxd; rm -rf $W/discurso.new; mkdir -p $W/discurso.new;
  tar xzmf - -C $W/discurso.new; rm -rf $W/discurso.old; [ -d $W/discurso ] && mv $W/discurso $W/discurso.old;
  mv $W/discurso.new $W/discurso; rm -rf $W/discurso.old'
code=$(curl -s -o /dev/null -w "%{http_code}" -X POST -H "Content-Type: application/json" -d '{"kind":"x"}' https://gerritsxd.com/discurso/api/report)
echo "published; bad-request probe returned $code (400 = route live)"
