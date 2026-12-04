#!/bin/bash
# Cloud settings for this project (cloud/, 2026-12-04: the project's cloud tools live inside the repo).
# Sourced by server.sh and jobkit.sh. Paths come from this file's location, so the repo can move.
# Outside the repo on purpose (secrets never go into git): the SSH key and the Hetzner token file (see hcloud.py).
CPM_REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CPM_CLOUD="$CPM_REPO/cloud"
CPM_STATE="$CPM_CLOUD/state"            # logs, lock, exit files, known_hosts (git-ignored)
mkdir -p "$CPM_STATE"
CPM_SERVER=${NEURA_SERVER:-neura-1}     # the Hetzner account's server name (the account-wide idle guards know it)
CPM_LOC=${CPM_LOC:-fsn1}
CPM_SSHKEY_NAME=${CPM_SSHKEY_NAME:-neura-hetzner}   # key name registered in the Hetzner account
CPM_KEY=${CPM_KEY:-$HOME/.ssh/neura_hetzner}
CPM_IMAGE_LABEL=${CPM_IMAGE_LABEL:-base}           # OS snapshot to boot from (read only: this project never rewrites it)
CPM_RATE=${CPM_RATE:-0.2452}            # EUR per hour, cpx62
CPM_REMOTE=${CPM_REMOTE:-/srv/PP/cell-place-memory}
# Python for the PC-side helpers only (hcloud.py, jobkit_progress.py: standard library, no project packages).
if [ -z "${CPM_PY:-}" ]; then
  for p in "$CPM_REPO/build/venv/Scripts/python.exe" "$LOCALAPPDATA/Programs/Python/Python311/python.exe" \
           /c/Users/$USERNAME/AppData/Local/Programs/Python/Python311/python.exe; do
    [ -x "$p" ] && { CPM_PY="$p"; break; }
  done
fi
CPM_PY=${CPM_PY:-python}
