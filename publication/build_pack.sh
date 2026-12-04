#!/bin/bash
# Builds the proof pack (owner 4 Dec: publish an evidence pack with the real data, plus a PDF). Copies only; runs no
# model, test or scorer. Output: results/publication/proof_pack_<date>/ (results/ is git-ignored) and a .zip of it.
#   bash publication/build_pack.sh [YYYY-MM-DD]
# Contents (see publication/PACK_README.md, copied in as README.md):
#   records/   every declaration, report, score file and log of decisions (audits/), plus the project records
#   timeline/  git evidence that each declaration was committed before its result
#   data/headline_67e/   raw saved outputs behind the headline table (5 seeds: gated, L1 baseline, IL reference)
#   check/     check_headline.py: recomputes the headline table from data/ with numpy only
#   MANIFEST_SHA256.txt  SHA-256 of every file in this pack
# Personal paths (C:\Users\<name>) are replaced by C:\Users\<user> in text copies. No secret files are read or copied.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
D=${1:-$(date +%Y-%m-%d)}
P="$REPO/results/publication/proof_pack_$D"
[ -e "$P" ] && { echo "exists: $P (remove it first)"; exit 1; }
mkdir -p "$P"/{records,timeline,data/headline_67e/{gated,L1,il},check}
C=$(git rev-parse HEAD)

# 1. records: audits (declarations, reports, scores, OWNER_QUEUE rulings, AGENT_LOG) + project records + fact table
cp -r audits "$P/records/"
cp DEVIATIONS.md TUNING_LOG.md TESTS_DECLARED.md REPORT.md RESEARCH_QUEUE.md "$P/records/"
mkdir -p "$P/records/facts" && cp facts/facts.csv facts/data_stats.csv facts/README.md "$P/records/facts/"
# (facts/papers/ is NOT copied: third-party papers are not ours to redistribute)
find "$P/records" -type f \( -name "*.md" -o -name "*.json" -o -name "*.csv" -o -name "*.txt" \) -print0 \
  | xargs -0 sed -i -E 's#([Cc]:[\\/]+Users[\\/]+)[A-Za-z0-9_.-]+#\1<user>#g'

# 2. timeline: first commit of every audit file (time, commit), and the full audit history
git log --reverse --diff-filter=A --format='COMMIT %H %cI' --name-only -- audits \
  | awk '/^COMMIT/ {c=$2; t=$3; next} NF {print t "," c "," $0}' > "$P/timeline/audit_files_first_commit.csv"
git log --format='%H %cI %s' -- audits > "$P/timeline/audit_history.txt"
echo "$C" > "$P/timeline/pack_built_from_commit.txt"
# GitHub's own server-side record of every push (time, branch, commit before and after): cannot be backdated locally
GH_REPO_PATH=$(git remote get-url origin | sed -E 's#.*github.com/##; s#[.]git$##')
gh api --paginate "repos/$GH_REPO_PATH/activity?per_page=100&direction=asc" \
  --jq '.[] | [.timestamp, .activity_type, .ref, .before, .after] | @tsv' > "$P/timeline/github_push_log.tsv"

# 3. headline data (Item 67e working design): gated runs, their L1 baselines, IL references (no *_run.json, no percell)
I67E=results/i67e_cloud/results/i67e
R45C=results/ca3sel_45c_cloud/results/ca3sel_45c
I31=results/i31_cloud/results/i31
W2=results/w2_cloud/results/w2
cpk() { mkdir -p "$2"; for f in "$1"/*.json "$1"/*_keep.npz; do case "$f" in *_run.json) ;; *) cp "$f" "$2/";; esac; done; }
for ws in "1170 117 ref_L1w_117 $W2" "1170 119 ref_L1w_119 $I31/ilw_119" "1001 128 ref_L1_128 $I31/il_128" \
          "1001 127 ref_L1_127 $I31/il_127" "1170 120 ref_L1w_120 $I31/ilw_120"; do
  set -- $ws; w=$1; s=$2; ref=$3; ild=$4
  cpk "$I67E/rm_${w}_${s}" "$P/data/headline_67e/gated/w${w}_s${s}"
  cpk "$R45C/$ref" "$P/data/headline_67e/L1/w${w}_s${s}"
  mkdir -p "$P/data/headline_67e/il/w${w}_s${s}"
  cp "$ild/r6a_q10_q5_q6_a36_cfg66_w${w}_d5_pc1_rp_il_s${s}.json" "$P/data/headline_67e/il/w${w}_s${s}/"
done
cp publication/check/check_headline.py publication/check/make_figures.py "$P/check/"
cp publication/PACK_README.md "$P/README.md"

# 4. manifest of the pack itself
(cd "$P" && find . -type f ! -name MANIFEST_SHA256.txt -print0 | sort -z | xargs -0 sha256sum) > "$P/MANIFEST_SHA256.txt"
du -sh "$P"
find "$P" -type f | wc -l
