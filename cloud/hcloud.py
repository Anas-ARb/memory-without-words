"""Hetzner Cloud API helper. Loads the token from hetzner.env at run time and never prints it.

    python hcloud.py info            account check: cpx62 price per location, SSH keys, existing servers
    python hcloud.py create NAME LOCATION SSHKEY_NAME [IMAGE]   IMAGE: ubuntu-24.04 (default) or a snapshot id
    python hcloud.py list
    python hcloud.py ip NAME                      the server's IPv4 (empty if none)
    python hcloud.py snapshot NAME LABEL          snapshot the server (waits until done), old ones with LABEL removed
    python hcloud.py image LABEL                  the newest snapshot id with LABEL (empty if none)
    python hcloud.py delete NAME
"""
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

# Project copy (cloud/, 2026-12-04). Token file, first that applies (never printed): $CPM_HETZNER_ENV,
# <repo>/.env.hetzner (git-ignored), then the shared account file D:/PP/neura-cloud/hetzner.env.
_REPO = Path(__file__).resolve().parent.parent
if os.environ.get("CPM_HETZNER_ENV"):
    ENV = Path(os.environ["CPM_HETZNER_ENV"])
else:
    ENV = next((p for p in [_REPO / ".env.hetzner", Path("D:/PP/neura-cloud/hetzner.env")] if p.exists()),
               _REPO / ".env.hetzner")
API = "https://api.hetzner.cloud/v1"


def token() -> str:
    for line in ENV.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*(?:export\s+)?[A-Z_]*TOKEN\s*=\s*[\"']?([A-Za-z0-9]+)", line)
        if m:
            return m.group(1)
    raise SystemExit(f"no *TOKEN= line in {ENV.name}")


def call(method: str, path: str, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + token(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")


def server(name):
    s = [x for x in call("GET", f"/servers?name={name}")["servers"]]
    return s[0] if s else None


def wait_action(aid, limit_s=1800):
    end = time.time() + limit_s
    while time.time() < end:
        a = call("GET", f"/actions/{aid}")["action"]
        if a["status"] != "running":
            if a["status"] != "success":
                raise SystemExit(f"action {aid} {a['status']}: {a.get('error')}")
            return
        time.sleep(5)
    raise SystemExit(f"action {aid} still running after {limit_s} s")


def snapshots(label):
    return sorted(call("GET", f"/images?type=snapshot&label_selector=neura={label}")["images"],
                  key=lambda i: i["created"])


def info():
    st = call("GET", "/server_types?name=cpx62")["server_types"]
    for t in st:
        print(f"{t['name']}: {t['cores']} vCPU, {t['memory']} GB RAM, {t['disk']} GB disk, {t['cpu_type']}")
        for p in t["prices"]:
            print(f"  {p['location']}: {float(p['price_hourly']['gross']):.4f}/h, "
                  f"{float(p['price_monthly']['gross']):.2f}/month (gross)")
    print("ssh keys:", [k["name"] for k in call("GET", "/ssh_keys")["ssh_keys"]])
    print("servers:", [(s["name"], s["server_type"]["name"], s["status"]) for s in call("GET", "/servers")["servers"]])


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "info"
    if cmd == "info":
        info()
    elif cmd == "list":
        for s in call("GET", "/servers")["servers"]:
            print(s["name"], s["server_type"]["name"], s["status"], s["public_net"]["ipv4"]["ip"])
    elif cmd == "create":
        name, loc, key = sys.argv[2:5]
        image = sys.argv[5] if len(sys.argv) > 5 else "ubuntu-24.04"
        stype = os.environ.get("NEURA_SERVER_TYPE", "cpx62")          # a small type only for guard tests
        r = call("POST", "/servers", {"name": name, "server_type": stype, "location": loc,
                                      "image": int(image) if image.isdigit() else image, "ssh_keys": [key]})
        wait_action(r["action"]["id"], 600)
        s = r["server"]
        print("created", s["name"], s["public_net"]["ipv4"]["ip"])
    elif cmd == "ip":
        s = server(sys.argv[2])
        print(s["public_net"]["ipv4"]["ip"] if s else "")
    elif cmd == "snapshot":
        name, label = sys.argv[2:4]
        s = server(name)
        if not s:
            raise SystemExit("no such server")
        old = snapshots(label)
        r = call("POST", f"/servers/{s['id']}/actions/create_image",
                 {"type": "snapshot", "description": f"{label} {time.strftime('%Y-%m-%d %H:%M')}",
                  "labels": {"neura": label}})
        wait_action(r["action"]["id"])
        for i in old:
            call("DELETE", f"/images/{i['id']}")
        print("snapshot", r["image"]["id"], f"({len(old)} older removed)")
    elif cmd == "image":
        imgs = snapshots(sys.argv[2])
        print(imgs[-1]["id"] if imgs else "")
    elif cmd == "delete":
        s = server(sys.argv[2])
        if not s:
            raise SystemExit("no such server")
        r = call("DELETE", f"/servers/{s['id']}")
        if r.get("action"):
            wait_action(r["action"]["id"], 600)
        print("deleted", sys.argv[2])


if __name__ == "__main__":
    main()
