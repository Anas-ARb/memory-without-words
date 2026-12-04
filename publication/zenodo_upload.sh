#!/bin/bash
# Zenodo upload of the proof pack and the PDF as a PRIVATE DRAFT (owner 4 Dec). It never publishes: the token is
# created with deposit:write only, and the owner presses "Publish" on zenodo.org after checking the draft.
#   bash publication/zenodo_upload.sh draft            create the draft, reserve its DOI, print the DOI
#   bash publication/zenodo_upload.sh files PACK.zip REPORT.pdf   upload the two files into that draft
# Token: one line ZENODO_TOKEN=... in <repo>/.env.zenodo (git-ignored, written by the owner). It is read into memory,
# sent only to zenodo.org in an Authorization header via stdin (not on the command line), and never printed or logged.
# Author name and description come from publication/zenodo_meta.json (owner fills the name before the draft step).
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
API=${ZENODO_API:-https://zenodo.org/api}
STATE="$REPO/results/publication/zenodo_draft.txt"
ENVF="$REPO/.env.zenodo"
[ -f "$ENVF" ] || { echo "no .env.zenodo: the owner writes ZENODO_TOKEN=... into $ENVF"; exit 2; }
TOK=$(grep -m1 -E '^[[:space:]]*ZENODO_TOKEN[[:space:]]*=' "$ENVF" | cut -d= -f2- | tr -d '\r" ' )
[ -n "$TOK" ] || { echo "ZENODO_TOKEN line empty"; exit 2; }
Z() { printf 'Authorization: Bearer %s\n' "$TOK" | curl -sS --fail-with-body -H @- "$@"; }
case "${1:-}" in
  draft)
    META="$REPO/publication/zenodo_meta.json"
    grep -q '\[Author name\]' "$META" && { echo "fill the author name in $META first"; exit 3; }
    [ -f "$STATE" ] && { echo "a draft already exists: $(cat "$STATE")"; exit 3; }
    out=$(Z -X POST -H "Content-Type: application/json" --data @"$META" "$API/deposit/depositions")
    id=$(printf '%s' "$out" | grep -oE '"id": *[0-9]+' | head -n 1 | grep -oE '[0-9]+')
    doi=$(printf '%s' "$out" | grep -oE '"prereserve_doi": *\{[^}]*\}' | grep -oE '10\.[0-9]+/[^"]+' | head -n 1)
    bucket=$(printf '%s' "$out" | grep -oE '"bucket": *"[^"]+"' | head -n 1 | sed -E 's/.*"(https[^"]+)"/\1/')
    [ -n "$id" ] && [ -n "$bucket" ] || { echo "draft creation answer not understood (no id or bucket)"; exit 4; }
    mkdir -p "$(dirname "$STATE")"
    printf 'id=%s\ndoi=%s\nbucket=%s\n' "$id" "$doi" "$bucket" > "$STATE"
    echo "draft $id created (private); reserved DOI: ${doi:-not returned}" ;;
  files)
    [ -f "$STATE" ] || { echo "no draft yet: run 'draft' first"; exit 3; }
    bucket=$(grep '^bucket=' "$STATE" | cut -d= -f2-)
    shift
    for f in "$@"; do
      [ -f "$f" ] || { echo "missing $f"; exit 3; }
      Z --upload-file "$f" "$bucket/$(basename "$f")" > /dev/null && echo "uploaded $(basename "$f") ($(du -h "$f" | cut -f1))"
    done
    echo "files are in the PRIVATE draft; the owner checks it on zenodo.org and presses Publish" ;;
  check)   # list the draft's files with Zenodo's md5 checksums, then compare with local files given as arguments
    [ -f "$STATE" ] || { echo "no draft yet"; exit 3; }
    id=$(grep '^id=' "$STATE" | cut -d= -f2-)
    out=$(Z "$API/deposit/depositions/$id/files")
    shift
    for f in "$@"; do
      b=$(basename "$f"); loc=$(md5sum "$f" | cut -d' ' -f1)
      rem=$(printf '%s' "$out" | tr '{' '\n' | grep "\"filename\": *\"$b\"" | grep -oE '"checksum": *"[0-9a-f]{32}"' | grep -oE '[0-9a-f]{32}' | head -n 1)
      [ -n "$rem" ] && [ "$rem" = "$loc" ] && echo "MATCH     $b" || echo "DIFFERENT $b (local $loc, zenodo ${rem:-missing})"
    done ;;
  *) sed -n 2,9p "$0" ;;
esac
