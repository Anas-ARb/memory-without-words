#!/bin/bash
# Jobs on the dedicated server (never creates or deletes the server).
#   bash cloud/dedicated/run.sh submit NAME SERVER_SCRIPT SLOTS LIMIT_H [EXTRA_PATHS...]
#        ships HEAD (git archive, committed tree only) into /srv/cpm/runs/NAME, links the shared venv, ships the
#        extra result paths, and starts SERVER_SCRIPT (a0/*_cloud.sh style) detached under a time limit.
#        Refuses: uncommitted changes, an existing run NAME, or not enough free slots / memory.
#   bash cloud/dedicated/run.sh status [NAME]      runs, their STATUS, job day counts, load and memory
#   bash cloud/dedicated/run.sh fetch NAME         copy results/NAME home (state .pkl files excluded) to results/NAME_ded/
#   bash cloud/dedicated/run.sh stop NAME          kill the processes of one run only
source "$(dirname "${BASH_SOURCE[0]}")/config.sh"
set -uo pipefail
cmd=${1:-status}
case "$cmd" in
  submit)
    NAME=$2; SCRIPT=$3; SLOTS=$4; LIMIT_H=$5; shift 5; EXTRAS="$*"
    [ -z "$(git -C "$CPM_REPO" status --porcelain --untracked-files=no)" ] || { dsay "uncommitted changes: refusing"; exit 3; }
    [ "$SLOTS" -le "$CPM_MAX_SLOTS" ] || { dsay "SLOTS $SLOTS above the $CPM_MAX_SLOTS maximum: refusing"; exit 3; }
    D "test ! -e $CPM_ROOT/runs/$NAME" || { dsay "run $NAME already exists on the server: refusing"; exit 3; }
    used=$(D "cat $CPM_ROOT/runs/*/SLOTS_ACTIVE 2>/dev/null | awk '{s+=\$1} END {print s+0}'")
    free=$(D "free -m | awk '/^Mem:/ {print \$7}'")
    [ $((used + SLOTS)) -le "$CPM_SLOTS" ] || { dsay "slots: $used in use + $SLOTS asked > $CPM_SLOTS: refusing (wait or raise CPM_SLOTS by declaration)"; exit 4; }
    [ "$free" -ge "$CPM_MIN_FREE_MB" ] || { dsay "free memory $free MB < $CPM_MIN_FREE_MB: refusing"; exit 4; }
    C=$(git -C "$CPM_REPO" rev-parse HEAD)
    R=$CPM_ROOT/runs/$NAME
    (cd "$CPM_REPO" && git -c core.autocrlf=false archive --format=tar "$C") | D "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT && mkdir -p $R/build && ln -sfn $CPM_ROOT/venv $R/build/venv-s10c"
    [ -n "$EXTRAS" ] && (cd "$CPM_REPO" && tar -cf - $EXTRAS) | D "cd $R && tar -xf -"
    D "cd $R && echo $SLOTS > SLOTS_ACTIVE && date -u +%s > STARTED && (setsid nohup bash -c 'timeout --signal=TERM --kill-after=120 ${LIMIT_H}h bash $SCRIPT; echo \$? > EXIT_CODE; rm -f SLOTS_ACTIVE; date -u +%s > ENDED' > run.log 2>&1 &)"
    dsay "submitted $NAME (commit $C, $SLOTS slots, limit ${LIMIT_H} h)"
    echo "$(date -u +%FT%TZ) submit $NAME $C slots=$SLOTS limit=${LIMIT_H}h script=$SCRIPT" >> "$CPM_DSTATE/runs.log" ;;
  status)
    NAME=${2:-}
    D "cd $CPM_ROOT/runs 2>/dev/null || exit 0; for r in \${NAME:-*}; do [ -d \$r ] || continue; st=\$(cat \$r/results/*/STATUS 2>/dev/null | head -n 1); act=\$( [ -f \$r/SLOTS_ACTIVE ] && echo running || echo ended); days=\$(cat \$r/results/*/job_*.log 2>/dev/null | grep -c '\"day\": '); echo \"\$r: \$act; units \$days; \${st:-no STATUS yet}\"; done; echo; uptime; free -m | head -2" NAME="$NAME" ;;
  fetch)
    NAME=$2; L="$CPM_REPO/results/${NAME}_ded"
    mkdir -p "$L"
    D "cd $CPM_ROOT/runs/$NAME && tar -cf - --exclude='*_state_d*.pkl' results COMMIT STARTED ENDED EXIT_CODE run.log 2>/dev/null" > "$L/.pull.tar" \
      && tar -tf "$L/.pull.tar" > /dev/null && tar -xf "$L/.pull.tar" -C "$L" && rm -f "$L/.pull.tar" && dsay "fetched $NAME into $L" \
      || { dsay "fetch of $NAME failed"; exit 5; }
    s=$(cat "$L/STARTED" 2>/dev/null); e=$(cat "$L/ENDED" 2>/dev/null)
    [ -n "$s" ] && [ -n "$e" ] && dsay "server time $(awk "BEGIN{printf \"%.2f\", ($e-$s)/3600}") h (on-demand equivalent $(awk "BEGIN{printf \"%.2f\", ($e-$s)/3600*$CPM_ONDEMAND_RATE}") EUR; actual cost: part of the flat monthly fee)" ;;
  stop)
    NAME=$2
    D "pkill -f '$CPM_ROOT/runs/$NAME/' ; pkill -f 'runs/$NAME/' ; rm -f $CPM_ROOT/runs/$NAME/SLOTS_ACTIVE; echo stopped" ;;
  *) sed -n 2,10p "$0" ;;
esac
