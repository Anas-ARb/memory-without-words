#!/bin/bash
# Leak check before any push (owner 5 Dec: "before any push we do multiple check to make sure no leak happen").
#   bash publication/leak_check.sh <folder>              check every file in a folder (the public copy)
#   bash publication/leak_check.sh --git <repo> <range>  check the files changed in a commit range (pre-push hook)
# Five layers, each able to refuse on its own:
#   1 secret FILES by name   2 secret CONTENTS by pattern   3 long random token-like strings
#   4 personal data: any email address (GitHub no-reply and example domains allowed), the git user's own email,
#     Windows user paths   5 big files (> 50 MB)
# Exit 0 = clean, 1 = found. Only file names and the layer are printed, never a secret's value.
# This file holds no personal value: the git user's email is read at run time. Each layer scans all files in one pass.
set -uo pipefail
ALLOW_LONG="viz_data.json"                            # known base64 chart data (audits/viz/viz_data.json)
fail=0
note() { echo "LEAK CHECK layer $1: $2"; fail=1; }
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

if [ "${1:-}" = "--git" ]; then
  REPO=$2; RANGE=$3
  (cd "$REPO" && git diff --name-only --diff-filter=ACMR "$RANGE") > "$TMP/list" 2>/dev/null
  BASE="$REPO"
  OWN_EMAIL=$(git -C "$REPO" config user.email 2>/dev/null || true)
else
  BASE=$1
  (cd "$BASE" && find . -type f ! -path "./.git/*" | sed 's|^\./||') > "$TMP/list"
  OWN_EMAIL=$(git config --global user.email 2>/dev/null || true)
fi
N=$(grep -c . "$TMP/list" || true)
[ "$N" -gt 0 ] || { echo "leak check: no files to check"; exit 0; }
case "$OWN_EMAIL" in *noreply*|"") OWN_EMAIL="";; esac
cd "$BASE"
# 1 secret file names
grep -iE "(^|/)(\.env(\..*)?|[^/]*\.env|[^/]*\.pem|[^/]*\.key|[^/]*\.p12|[^/]*\.pfx|id_(rsa|ed25519|ecdsa)[^/]*|credentials[^/]*|\.netrc|\.npmrc|\.pypirc|[^/]*secret[^/]*)$" "$TMP/list" > "$TMP/l1" || true
[ -s "$TMP/l1" ] && note 1 "secret-looking file names: $(tr '\n' ' ' < "$TMP/l1")"
# 5 big files
tr '\n' '\0' < "$TMP/list" | xargs -0 -r stat -c "%s %n" 2>/dev/null | awk '$1 > 52428800 {print $2}' > "$TMP/l5"
[ -s "$TMP/l5" ] && note 5 "files over 50 MB: $(tr '\n' ' ' < "$TMP/l5")"
# text files only for the content layers (grep -I skips binaries)
G() { tr '\n' '\0' < "$TMP/list" | xargs -0 -r grep -IlE "$@" 2>/dev/null; }
# 2 secret contents
G "(sk-[A-Za-z0-9]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,}|xox[bpar]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)" > "$TMP/l2a" || true
[ -s "$TMP/l2a" ] && note 2 "API key or private key patterns: $(tr '\n' ' ' < "$TMP/l2a")"
G "(TOKEN|SECRET|PASSWORD|PASSWD|API_?KEY)[A-Z_]*[[:space:]]*=[[:space:]]*['\"]?[A-Za-z0-9/+_-]{16,}" > "$TMP/l2b" || true
[ -s "$TMP/l2b" ] && note 2 "secret-like assignments: $(tr '\n' ' ' < "$TMP/l2b")"
G "Bearer [A-Za-z0-9._-]{20,}" > "$TMP/l2c" || true
[ -s "$TMP/l2c" ] && note 2 "Bearer tokens: $(tr '\n' ' ' < "$TMP/l2c")"
# 3 long random strings: 40+ letters/digits mixing upper case, lower case and digits (pure hex hashes do not match)
G "\b[A-Za-z0-9]*([A-Z][A-Za-z0-9]*[a-z][A-Za-z0-9]*[0-9]|[A-Z][A-Za-z0-9]*[0-9][A-Za-z0-9]*[a-z]|[a-z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*[0-9]|[a-z][A-Za-z0-9]*[0-9][A-Za-z0-9]*[A-Z]|[0-9][A-Za-z0-9]*[A-Z][A-Za-z0-9]*[a-z]|[0-9][A-Za-z0-9]*[a-z][A-Za-z0-9]*[A-Z])[A-Za-z0-9]*\b" > "$TMP/l3all" || true
: > "$TMP/l3"
while read -r f; do
  [ "$(basename "$f")" = "$ALLOW_LONG" ] && continue
  grep -oE "\b[A-Za-z0-9]{40,}\b" "$f" | grep -E "[A-Z]" | grep -E "[a-z]" | grep -qE "[0-9]" && echo "$f" >> "$TMP/l3"
done < "$TMP/l3all"
[ -s "$TMP/l3" ] && note 3 "long random token-like strings: $(tr '\n' ' ' < "$TMP/l3")"
# 4 personal data
G "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" > "$TMP/l4m" || true
: > "$TMP/l4"
while read -r f; do
  grep -oE "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" "$f" | grep -viqE "noreply|@example\.(com|org)$" && echo "$f" >> "$TMP/l4"
done < "$TMP/l4m"
[ -s "$TMP/l4" ] && note 4 "email addresses: $(tr '\n' ' ' < "$TMP/l4")"
if [ -n "$OWN_EMAIL" ]; then
  tr '\n' '\0' < "$TMP/list" | xargs -0 -r grep -IliF "$OWN_EMAIL" 2>/dev/null > "$TMP/l4o" || true
  [ -s "$TMP/l4o" ] && note 4 "the git user's own email address: $(tr '\n' ' ' < "$TMP/l4o")"
fi
G "[Cc]:[\\/]+Users[\\/]+[A-Za-z0-9_.-]+" > "$TMP/l4p" || true
[ -s "$TMP/l4p" ] && note 4 "Windows user paths: $(tr '\n' ' ' < "$TMP/l4p")"
[ $fail = 0 ] && echo "leak check: clean ($N files, 5 layers)"
exit $fail
