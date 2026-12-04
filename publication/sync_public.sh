#!/bin/bash
# Update the public repository (github.com/Anas-ARb/memory-without-words) from this repository's HEAD.
#   bash publication/sync_public.sh "message"
# Steps: export HEAD (committed files only) -> drop private parts -> scrub personal Windows paths -> add the
# public-only files (publication/public_overlay) and the world files -> scan for emails, keys and secret files ->
# replace the public working tree -> commit as the author (GitHub no-reply address) -> push. Refuses on any scan hit.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PUB=${PUB:-/d/PP/memory-without-words}
MSG=${1:?commit message}
[ -d "$PUB/.git" ] || { echo "public clone not found at $PUB"; exit 2; }
[ -z "$(git -C "$REPO" status --porcelain --untracked-files=no)" ] || { echo "uncommitted changes here: refusing"; exit 3; }
C=$(git -C "$REPO" rev-parse --short HEAD)
T=$(mktemp -d)
git -C "$REPO" -c core.autocrlf=false archive --format=tar HEAD | tar -xf - -C "$T"
rm -rf "$T/publication/private" "$T/docs/backlog" "$T/publication/public_overlay"
{ grep -rIlE "[Cc]:[\\/]+Users[\\/]+[A-Za-z0-9_.-]+" "$T" || true; } | while read -r f; do
  sed -i -E 's#([Cc]:[\\/]+Users[\\/]+)[A-Za-z0-9_.-]+#\1<user>#g' "$f"; done
cp -r "$REPO/publication/public_overlay/." "$T/"
mv "$T/gitignore.public" "$T/.gitignore"
mkdir -p "$T/results/worlds" && cp "$REPO/results/worlds/"* "$T/results/worlds/"
# scans (refuse on any hit). Each scan runs on its own and its OUTPUT is checked (security review 5 Dec: piping into
# "grep -q" under pipefail fails open, because the early exit makes the first grep die on SIGPIPE).
hits=$(grep -rIlE "[A-Za-z0-9._%+-]+@(gmail|outlook|hotmail|yahoo|icloud)\.[a-z]+" "$T" || true)
[ -z "$hits" ] || { echo "email address found, refusing:"; echo "$hits"; exit 4; }
hits=$(grep -rIlE "(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|xox[bp]-|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY)" "$T" || true)
[ -z "$hits" ] || { echo "key-like string found, refusing:"; echo "$hits"; exit 4; }
hits=$(find "$T" \( -iname ".env*" -o -iname "*.pem" -o -iname "*secret*" \) -print)
[ -z "$hits" ] || { echo "secret-looking file found, refusing:"; echo "$hits"; exit 4; }
# replace the public tree (keep its .git)
find "$PUB" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r "$T/." "$PUB/"
rm -rf "$T"
cd "$PUB"
git add -A
git add -f results
if git diff --cached --quiet; then echo "nothing to update"; exit 0; fi
git -c user.name="Anas M Albearoti" -c user.email="Anas-ARb@users.noreply.github.com" commit -qm "$MSG

Synced from the study repository at internal commit $C."
git push -q origin main
git log --oneline -1
