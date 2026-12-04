#!/bin/bash
# Installs a git pre-push hook that runs publication/leak_check.sh on every commit being pushed, in this repository
# and in the public clone (owner 5 Dec: checks before ANY push). A push is refused if any layer finds something.
#   bash publication/install_hooks.sh
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PUB=${PUB:-/d/PP/memory-without-words}
CHECK="$REPO/publication/leak_check.sh"
for R in "$REPO" "$PUB"; do
  [ -d "$R/.git" ] || { echo "skip $R (no .git)"; continue; }
  cat > "$R/.git/hooks/pre-push" <<EOF
#!/bin/bash
# Installed by publication/install_hooks.sh: leak check before every push (refuses on any finding).
EMPTY=\$(git hash-object -t tree /dev/null)
rc=0
while read -r lref lsha rref rsha; do
  [ "\$lsha" = "0000000000000000000000000000000000000000" ] && continue      # deleting a branch: nothing to check
  if [ "\$rsha" = "0000000000000000000000000000000000000000" ]; then base=\$EMPTY; else base=\$rsha; fi
  bash "$CHECK" --git "\$(git rev-parse --show-toplevel)" "\$base..\$lsha" || rc=1
done
[ \$rc = 0 ] || echo "push refused by the leak check: fix the files above (or remove them from the commits) and push again"
exit \$rc
EOF
  chmod +x "$R/.git/hooks/pre-push"
  echo "pre-push leak check installed in $R"
done
