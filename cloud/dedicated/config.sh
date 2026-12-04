#!/bin/bash
# Dedicated 24/7 server (owner 5 Dec: one always-on machine instead of a cloud server per test). Sourced by the
# scripts in cloud/dedicated/. The server is never created or deleted by these tools.
# Host: Hetzner AX42-1 (AMD Ryzen 7 PRO 8700GE, 8 cores / 16 threads, 64 GB, 2 x 512 GB NVMe), Helsinki.
CPM_REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CPM_DED="$CPM_REPO/cloud/dedicated"
CPM_DSTATE="$CPM_REPO/cloud/state/dedicated"         # git-ignored (cloud/state/)
mkdir -p "$CPM_DSTATE"
# The server's address: $CPM_DED_HOST, or the first line of cloud/state/dedicated/host (written once by hand).
CPM_DED_HOST=${CPM_DED_HOST:-$(head -n 1 "$CPM_DSTATE/host" 2>/dev/null | tr -d '\r ')}
CPM_KEY=${CPM_KEY:-$HOME/.ssh/neura_hetzner}
CPM_KH="$CPM_DSTATE/known_hosts"
CPM_ROOT=/srv/cpm                                     # on the server: runs/<name>, venv, shared
# Capacity rule: one job per physical core by default (8), so timings stay comparable; up to 12 only when a
# declaration says so (two jobs then share a core and each runs slower). Memory floor before a new job: 5 GB.
CPM_SLOTS=${CPM_SLOTS:-8}
CPM_MAX_SLOTS=12
CPM_MIN_FREE_MB=5000
# Cost reporting: the machine is a flat monthly fee. Reports give server hours used and, for comparison only,
# what the same hours would have cost on an on-demand cpx62 (0.2452 EUR/h).
CPM_MONTHLY_USD=119.00                                # 117.10 server + 1.90 IPv4, excl. VAT (owner's order page, 5 Dec)
CPM_SETUP_USD=59.00
CPM_ONDEMAND_RATE=0.2452
D() {   # run a command on the dedicated server
  [ -n "$CPM_DED_HOST" ] || { echo "no dedicated host: write its IP into $CPM_DSTATE/host" >&2; return 2; }
  ssh -i "$CPM_KEY" -o BatchMode=yes -o ConnectTimeout=20 -o UserKnownHostsFile="$CPM_KH" \
      -o StrictHostKeyChecking=accept-new "root@$CPM_DED_HOST" "$@"
}
dsay() { echo "$(date +%H:%M:%S) $*"; }
