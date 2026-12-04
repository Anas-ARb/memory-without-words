#!/usr/bin/env python3
"""Server-side guard for neura servers (owner 2026-10-30): the server deletes itself through the Hetzner API even when
the owner's PC is off or the local job script died. Runs every minute from a systemd timer (neura-watchdog.timer).

Busy  = a test process runs (python from a venv, brian2's standalone 'main', anything matching BUSY_RE)
        or /run/neura/keepalive was touched in the last IDLE_MIN minutes (cloud.sh up/sync/down touch it).
Idle  : no busy sign for IDLE_MIN (15) minutes  -> rescue snapshot (label neura=rescue), then delete this server.
Limit : /run/neura/deadline holds an epoch (the job's 2x expected end, written by jobkit.sh). Past it, every test
        process is killed (the PC side should then bring results home and delete); past it + GRACE_MIN (20) minutes
        the server deletes itself whatever runs.
State lives in /run (tmpfs, empty after every boot), so a value frozen into a snapshot can never fire on a new server;
the first IDLE_MIN minutes after boot count as busy (cloud.sh up sends code then).
Token: /etc/neura/self.env (a *TOKEN= line, mode 600, placed by the owner by hand once; the snapshot keeps it).
Log: /var/log/neura-watchdog.log. Stdlib only.
"""
import json
import os
import re
import signal
import subprocess
import time
import urllib.request
from pathlib import Path

IDLE_MIN = int(os.environ.get("NEURA_IDLE_MIN", "15"))
GRACE_MIN = 20
RUN = Path("/run/neura")
TOKEN_FILE = Path("/etc/neura/self.env")
CONF = Path("/etc/neura/watchdog.conf")             # optional: RESCUE=0 skips the rescue snapshot
LOG = Path("/var/log/neura-watchdog.log")
API = "https://api.hetzner.cloud/v1"
META = "http://169.254.169.254/hetzner/v1/metadata/instance-id"
BUSY_RE = r"[v]env[^ ]*/bin/python|[d]5_stdp_standalone|[/]main$|[n]eura-test-busy"


def log(msg):
    with LOG.open("a") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")


def token():
    if not TOKEN_FILE.exists():
        return None
    for line in TOKEN_FILE.read_text().splitlines():
        m = re.match(r"\s*(?:export\s+)?[A-Z_]*TOKEN\s*=\s*[\"']?([A-Za-z0-9]+)", line)
        if m:
            return m.group(1)
    return None


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + token(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


def wait_action(aid, limit_s):
    end = time.time() + limit_s
    while time.time() < end:
        a = call("GET", f"/actions/{aid}")["action"]
        if a["status"] != "running":
            return a["status"]
        time.sleep(5)
    return "timeout"


def busy_pids():
    out = subprocess.run(["pgrep", "-f", BUSY_RE], capture_output=True, text=True).stdout.split()
    return [int(p) for p in out if int(p) != os.getpid()]


def self_delete(why):
    if not token():
        log(f"WANT DELETE ({why}) but no token in {TOKEN_FILE}: cannot delete, server keeps billing")
        return
    # 2026-12-04 (security review): the marker is kept only after a delete was sent. Any failure before that (metadata
    # lookup, all delete attempts) removes it, so the next one-minute run tries again instead of skipping forever.
    # A marker older than 45 min (longer than the 30 min rescue-snapshot wait) is treated as stale and retried too.
    mark = RUN / "deleting"
    if mark.exists() and time.time() - mark.stat().st_mtime < 2700:
        return
    mark.touch()
    sent = False
    try:
        sent = _self_delete(why)
    finally:
        if not sent:
            mark.unlink(missing_ok=True)


def _self_delete(why):
    sid = urllib.request.urlopen(META, timeout=10).read().decode().strip()
    log(f"self-delete server {sid}: {why}")
    rescue = "RESCUE=0" not in (CONF.read_text() if CONF.exists() else "")
    try:
        if rescue:
            subprocess.run(["sync"])
            r = call("POST", f"/servers/{sid}/actions/create_image",
                     {"type": "snapshot", "description": f"rescue {time.strftime('%Y-%m-%d %H:%M')} {why}"[:200],
                      "labels": {"neura": "rescue"}})
            log(f"rescue snapshot {r['image']['id']}: {wait_action(r['action']['id'], 1800)}")
    except Exception as e:                       # a failed snapshot never keeps the server alive
        log(f"rescue snapshot failed: {e!r}")
    for attempt in range(5):
        try:
            call("DELETE", f"/servers/{sid}")
            log("delete sent")
            return True
        except Exception as e:
            log(f"delete attempt {attempt + 1} failed: {e!r}")
            time.sleep(30)
    log("all delete attempts failed: marker removed, next run retries")
    return False


def main():
    RUN.mkdir(parents=True, exist_ok=True)
    now = time.time()
    lb = RUN / "last_busy"
    if not lb.exists():                          # first run after boot: grace
        lb.write_text(str(now))
        log(f"boot: watching (idle {IDLE_MIN} min, token {'present' if token() else 'MISSING'})")
    pids = busy_pids()
    ka = RUN / "keepalive"
    if pids or (ka.exists() and now - ka.stat().st_mtime < IDLE_MIN * 60):
        lb.write_text(str(now))
    dl = RUN / "deadline"
    if dl.exists():
        deadline = float(dl.read_text().strip() or 0)
        if now > deadline + GRACE_MIN * 60:
            return self_delete(f"job limit passed {int((now - deadline) / 60)} min ago")
        if now > deadline and pids and not (RUN / "killed").exists():
            (RUN / "killed").touch()
            log(f"job limit passed: killing test processes {pids}")
            for p in pids:
                try:
                    os.kill(p, signal.SIGTERM)
                except ProcessLookupError:
                    pass
    idle_s = now - float(lb.read_text())
    if idle_s > IDLE_MIN * 60:
        self_delete(f"idle {int(idle_s / 60)} min")


if __name__ == "__main__":
    main()
