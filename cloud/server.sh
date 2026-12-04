#!/bin/bash
# The project's cloud server, start and stop (cloud/, 2026-12-04). Replaces the shared D:/PP/neura-cloud/cloud.sh for
# this project: it ships nothing from other projects and never rewrites the shared OS snapshot.
#   bash cloud/server.sh up      create the server from the OS snapshot, install the server's own idle/time-limit guard
#   bash cloud/server.sh down    delete the server (billing stops). Launchers copy results home BEFORE calling this.
#   bash cloud/server.sh ip|list|ssh
# The code is shipped by each launcher (git archive of one commit), so a run uses only this repo.
set -e
source "$(dirname "${BASH_SOURCE[0]}")/config.sh"
KH="$CPM_STATE/known_hosts"
H() { "$CPM_PY" "$CPM_CLOUD/hcloud.py" "$@"; }
ip() { local out; out=$(H ip "$CPM_SERVER" 2>/dev/null) || { echo "Hetzner API unreachable: stopped" >&2; kill -TERM $$; exit 1; }; echo "$out"; }
S() { ssh -i "$CPM_KEY" -o BatchMode=yes -o ConnectTimeout=20 -o UserKnownHostsFile="$KH" -o StrictHostKeyChecking=accept-new "root@$(ip)" "$@"; }
say() { echo "$(date +%H:%M:%S) $*"; }
wait_ssh() { for i in $(seq 1 60); do S true 2>/dev/null && return 0; sleep 5; done; echo "no SSH after 5 min"; exit 1; }
token_file() {   # same lookup as hcloud.py; the file is never printed
  if [ -n "${CPM_HETZNER_ENV:-}" ]; then echo "$CPM_HETZNER_ENV"; return; fi
  for p in "$CPM_REPO/.env.hetzner" /d/PP/neura-cloud/hetzner.env; do [ -f "$p" ] && { echo "$p"; return; }; done
}
guard() {        # the server's own guard: kills at the deadline, deletes itself when idle or past it (server_watchdog.py)
  if ! S "test -s /etc/neura/self.env"; then
    grep -m1 -E '^[[:space:]]*(export[[:space:]]+)?[A-Z_]*TOKEN[[:space:]]*=' "$(token_file)" | tr -d '\r' | \
      S "umask 077; mkdir -p /etc/neura; chmod 700 /etc/neura; cat > /etc/neura/self.env; chmod 600 /etc/neura/self.env"
  fi
  tr -d '\r' < "$CPM_CLOUD/server_watchdog.py" | S "mkdir -p /opt/neura && cat > /opt/neura/server_watchdog.py"
  tr -d '\r' < "$CPM_CLOUD/install_watchdog.sh" | S "bash -s" | sed "s/^/$(date +%H:%M:%S) /"
}
case "${1:-}" in
  up)
    if [ -n "$(ip)" ]; then say "$CPM_SERVER is already up at $(ip)"; else
      IMG=$(H image "$CPM_IMAGE_LABEL")
      [ -n "$IMG" ] || { echo "no OS snapshot labelled neura=$CPM_IMAGE_LABEL"; exit 1; }
      H create "$CPM_SERVER" "$CPM_LOC" "$CPM_SSHKEY_NAME" "$IMG"
      ssh-keygen -R "$(ip)" -f "$KH" >/dev/null 2>&1 || true
    fi
    wait_ssh
    guard
    S "mkdir -p /run/neura && touch /run/neura/keepalive"
    say "$CPM_SERVER ready at $(ip) (about $CPM_RATE EUR an hour until 'down')" ;;
  down)
    [ -n "$(ip)" ] || { say "no server"; exit 0; }
    H delete "$CPM_SERVER"
    say "deleted; billing stopped" ;;
  ip) ip ;;
  list) H list ;;
  ssh) ssh -i "$CPM_KEY" -o UserKnownHostsFile="$KH" "root@$(ip)" ;;
  *) sed -n 2,7p "$0" ;;
esac
