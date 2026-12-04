#!/bin/bash
# Project copy (cloud/, 2026-12-04) of D:/PP/neura-cloud/jobkit.sh; only the paths changed (config.sh).
# Cost safety for every cloud job script (owner 2026-10-30). Source it, then:
#   job_begin NAME EXPECTED_MIN      trap on EXIT/ERR/INT/TERM/HUP: the server is ALWAYS brought down (results synced
#                                    home first) on success, failure or crash; limit = 2 x EXPECTED_MIN
#   job_up                           server.sh up, then the deadline is written on the server (its own guard enforces it
#                                    even if this PC dies: kill at the limit, self-delete 20 min later)
#   job_wait "REMOTE TEST" [STEP_S]  polls until REMOTE TEST (a shell test run on the server) succeeds; past the limit
#                                    it kills the server's test processes and returns 124 (the trap then syncs + downs)
#   S ...                            ssh to the server
# JOB_DOWN (default: server.sh down) can be swapped for a test server. A job that hands the server to a next job sets
# JOB_KEEP_UP=1 just before a clean exit; any failure still brings it down.
source "$(dirname "${BASH_SOURCE[0]}")/config.sh"
HERE="$CPM_STATE"   # logs, lock, exit and progress files (git-ignored)
KH="$CPM_STATE/known_hosts"
JOB_SERVER=${JOB_SERVER:-$CPM_SERVER}
JOB_DOWN=${JOB_DOWN:-"bash $CPM_CLOUD/server.sh down"}
JOB_UP=${JOB_UP:-"bash $CPM_CLOUD/server.sh up"}
JOB_RATE=${JOB_RATE:-$CPM_RATE}
PYH="$CPM_PY"
job_ip() { "$PYH" "$CPM_CLOUD/hcloud.py" ip $JOB_SERVER 2>/dev/null; }
S() { ssh -i "$CPM_KEY" -o BatchMode=yes -o ConnectTimeout=20 -o UserKnownHostsFile=$KH \
      -o StrictHostKeyChecking=accept-new "root@$(job_ip)" "$@"; }
jsay() { echo "$(date +%H:%M:%S) [$JOB_NAME] $*" >> "$JOB_LOG"; }

# 2026-11-08 (RCU 8b fetch loss): the server's idle guard (server_watchdog.py, 15 min without a test process or a keepalive
# touch) deleted the server in the middle of a 1.3 GB results copy, because nothing ran on it during the copy. While the PC
# launcher lives it now touches the keepalive every 60 s (started in job_up, stopped in job_end after the copies); if the PC
# dies the loop dies with it and the guard still works. job_pull copies one remote folder into a local tar file with up to
# 3 tries, checks the tar is whole, then unpacks it; a job whose own copy succeeded skips the duplicate copies in job_end.
job_ka_start() {
  ( while :; do S "mkdir -p /run/neura && touch /run/neura/keepalive" >/dev/null 2>&1; sleep 60; done ) &
  JOB_KA_PID=$!
}
job_ka_stop() { [ -n "${JOB_KA_PID:-}" ] && kill "$JOB_KA_PID" 2>/dev/null; JOB_KA_PID=""; }

job_pull() {   # job_pull REMOTE_PARENT NAME LOCAL_PARENT
  local rp=$1 nm=$2 lp=$3 t
  mkdir -p "$lp"
  t="$lp/.pull_${nm}.tar"
  for try in 1 2 3; do
    S "touch /run/neura/keepalive" >/dev/null 2>&1
    if S "tar -C $rp -cf - $nm" > "$t" && tar -tf "$t" >/dev/null 2>&1 && tar -xf "$t" -C "$lp"; then
      rm -f "$t"; JOB_FETCHED=1
      jsay "pulled $nm home into $lp (try $try)"; return 0
    fi
    jsay "pull of $nm failed (try $try)"; sleep 30
  done
  rm -f "$t"; return 1
}

job_end() {
  local rc=$?
  trap - EXIT ERR INT TERM HUP
  local mins=$(( ($(date +%s) - JOB_T0) / 60 ))
  if [ "${JOB_KEEP_UP:-0}" = 1 ] && [ $rc = 0 ]; then
    job_ka_stop
    jsay "clean exit after $mins min; server kept up for the next job"
  else
    jsay "exit code $rc after $mins min: bringing results home and the server down"
    [ "${JOB_FETCHED:-0}" = 1 ] && JOB_FETCH_REMOTE="" && jsay "results already home; duplicate copies skipped"
    if [ "${JOB_FETCHED:-0}" != 1 ] && [ -n "$(job_ip)" ] && type job_fetch >/dev/null 2>&1; then job_fetch >> "$JOB_LOG" 2>&1 || jsay "job_fetch failed"; fi
    # owner 2026-11-01: every compared run file comes home before the server goes. A job that sets JOB_FETCH_REMOTE (a
    # results directory on the server) and JOB_FETCH_LOCAL gets the whole tree copied home here, on every exit path.
    # owner 2026-11-02: only the job's own folder; a bare ".../results" (the whole tree, snapshot leftovers included) is refused
    case "${JOB_FETCH_REMOTE:-}" in */results|*/results/) jsay "JOB_FETCH_REMOTE is the whole results tree: refused (set the job's own folder)"; JOB_FETCH_REMOTE="";; esac
    if [ -n "${JOB_FETCH_REMOTE:-}" ] && [ -n "${JOB_FETCH_LOCAL:-}" ] && [ -n "$(job_ip)" ]; then
      mkdir -p "$JOB_FETCH_LOCAL"
      S "tar -C $(dirname "$JOB_FETCH_REMOTE") -cf - $(basename "$JOB_FETCH_REMOTE")" | tar -xf - -C "$JOB_FETCH_LOCAL"         && jsay "full results tree home in $JOB_FETCH_LOCAL" || jsay "full results fetch FAILED"
    fi
    job_ka_stop
    if [ -n "$(job_ip)" ]; then $JOB_DOWN >> "$JOB_LOG" 2>&1 || jsay "DOWN FAILED: the PC watchdog takes it down after 10 idle min"; fi
    [ -z "$(job_ip)" ] && jsay "server gone; billing stopped" || jsay "WARNING: $JOB_SERVER still exists"
  fi
  local up_h; up_h=$(awk "BEGIN{printf \"%.2f\", $mins/60}")
  jsay "job time ${up_h} h, about $(awk "BEGIN{printf \"%.2f\", $mins/60*$JOB_RATE}") EUR at $JOB_RATE EUR/h"
  echo "rc $rc end $(date +%s) start $JOB_T0" > "$HERE/$JOB_NAME.exit"   # owner 2026-11-03: chained launchers wait on this
  job_unlock
  exit $rc
}

# Reviewer 2026-11-12 23:10 (47b void run: two orphan watchers launched one wave twice, 0.61 EUR lost): single-instance lock.
# One launcher at a time on this PC (one server at a time): $HERE/launch.lock holds the owner PID, taken atomically
# (noclobber). A live holder means refuse; a dead holder's lock is stale and replaced. A billing neura-* server already
# in the Hetzner list (live API, not a log) also means refuse, unless the job is the declared next link of a chain
# (JOB_ALLOW_LIVE=1, set only after a JOB_KEEP_UP=1 job). Refusals exit BEFORE the EXIT trap is set, so a refused
# launcher can never fetch from or take down another launcher's server. job_end releases the lock it owns.
JOB_LOCK=$HERE/launch.lock
job_lock() {
  local who
  if ! ( set -o noclobber; echo $$ > "$JOB_LOCK" ) 2>/dev/null; then
    who=$(cat "$JOB_LOCK" 2>/dev/null)
    if [ -n "$who" ] && kill -0 "$who" 2>/dev/null; then
      echo "$(date +%H:%M:%S) [$1] REFUSED: launcher PID $who holds $JOB_LOCK" | tee -a "${JOB_LOG:-$HERE/$1.log}" >&2; exit 75
    fi
    rm -f "$JOB_LOCK"
    ( set -o noclobber; echo $$ > "$JOB_LOCK" ) 2>/dev/null || { echo "$(date +%H:%M:%S) [$1] REFUSED: lock race" | tee -a "${JOB_LOG:-$HERE/$1.log}" >&2; exit 75; }
  fi
  if [ "${JOB_ALLOW_LIVE:-0}" != 1 ]; then
    local live; live=$("$PYH" "$CPM_CLOUD/hcloud.py" list 2>&1); local rc=$?
    if [ $rc != 0 ] || echo "$live" | grep -q "^neura-"; then
      rm -f "$JOB_LOCK"
      echo "$(date +%H:%M:%S) [$1] REFUSED: a server already exists or the list failed (rc $rc): $live" | tee -a "${JOB_LOG:-$HERE/$1.log}" >&2; exit 75
    fi
  fi
}
job_unlock() { [ "$(cat "$JOB_LOCK" 2>/dev/null)" = "$$" ] && rm -f "$JOB_LOCK"; return 0; }

job_begin() {
  JOB_NAME=$1; JOB_EXPECTED_MIN=$2; JOB_LIMIT_MIN=$((2 * $2)); JOB_T0=$(date +%s)
  JOB_LOG=${JOB_LOG:-$HERE/$JOB_NAME.log}
  JOB_DEADLINE=$((JOB_T0 + JOB_LIMIT_MIN * 60))
  job_lock "$JOB_NAME"
  trap job_end EXIT
  trap 'jsay "command failed at line $LINENO (rc $?)"' ERR
  trap 'jsay "interrupted"; exit 130' INT TERM HUP
  jsay "begin: expected $JOB_EXPECTED_MIN min, hard limit $JOB_LIMIT_MIN min (until $(date -d @$JOB_DEADLINE +%H:%M))"
}

job_up() {
  $JOB_UP >> "$JOB_LOG" 2>&1 || { jsay "up failed"; exit 2; }
  [ -n "$(job_ip)" ] || { jsay "up reported success but no $JOB_SERVER exists"; exit 2; }
  S true || { jsay "no SSH to $JOB_SERVER"; exit 2; }
  S "mkdir -p /run/neura && echo $JOB_DEADLINE > /run/neura/deadline && rm -f /run/neura/killed && touch /run/neura/keepalive"
  jsay "server up; deadline written on the server"
  job_ka_start
}

# owner 2026-11-02 (after D45, a fixed 2x-estimate limit cut a test mid-run): a job script that sets JOB_PROGRESS_GLOB
# (remote glob of its per-job logs) and JOB_UNITS (units per job, e.g. lived days; each finished unit is one log line
# with '"day": ' and "wall_s") gets a progress-aware limit (jobkit_progress.py): the deadline on the server is extended
# while jobs progress; a kill happens only on a stall (no new unit line for 2 x the slowest measured unit, at least
# JOB_STALL_FLOOR_MIN; before any unit, test-process CPU time flat for that long) or at the money cap JOB_CAP_EUR
# (default 1.0 EUR, minus 10 min for fetch and teardown); results come home on every exit path (job_end). The projected
# finish and cost are logged once every job has its first unit. Without JOB_PROGRESS_GLOB the fixed limit applies.
JOB_CAP_EUR=${JOB_CAP_EUR:-2.0}   # owner 2026-11-03: 2 EUR cap (was 1.0)
JOB_STALL_FLOOR_MIN=${JOB_STALL_FLOOR_MIN:-10}

job_wait() {
  local test=$1 step=${2:-60}
  if [ -z "${JOB_PROGRESS_GLOB:-}" ]; then
    while true; do
      S "$test" 2>/dev/null && return 0
      if [ "$(date +%s)" -gt "$JOB_DEADLINE" ]; then
        jsay "over the hard limit ($JOB_LIMIT_MIN min): killing the server's test processes"
        S "pkill -f '[v]env[^ ]*/bin/python|[d]5_stdp_standalone'" || true
        return 124
      fi
      sleep "$step"
    done
  fi
  local cap=$((JOB_T0 + $(awk "BEGIN{printf \"%d\", $JOB_CAP_EUR / $JOB_RATE * 3600 - 600}")))
  local st=$HERE/.$JOB_NAME.progress.json pd=$HERE/.$JOB_NAME.plogs out act rest dl msg cpu
  rm -f "$st"
  jsay "progress-aware limit on: units $JOB_UNITS per job, stall floor $JOB_STALL_FLOOR_MIN min, money cap $(date -d @$cap +%H:%M) ($JOB_CAP_EUR EUR)"
  while true; do
    S "$test" 2>/dev/null && return 0
    # owner 2026-11-12 (45d lost 0.50 EUR): a stop file on the server ends the run at once (kill, fetch, down)
    if [ -n "${JOB_FETCH_REMOTE:-}" ] && S "ls $JOB_FETCH_REMOTE/TRIP_STOP $JOB_FETCH_REMOTE/STOP 2>/dev/null | grep -q ." 2>/dev/null; then
      jsay "STOP: stop file on the server ($(S "cat $JOB_FETCH_REMOTE/trip.txt 2>/dev/null | tail -n 1")): killing all jobs, bringing results home, server down"
      S "pkill -f '[i][0-9][0-9a-z]*_cloud.sh'; pkill -f '[v]env[^ ]*/bin/python|[d]5_stdp_standalone'" || true
      return 127
    fi
    rm -rf "$pd"; mkdir -p "$pd"
    S "tar -cf - $JOB_PROGRESS_GLOB 2>/dev/null" 2>/dev/null | tar -xf - -C "$pd" 2>/dev/null
    cpu=$(S "ps -eo pid,times,args | grep '[v]env[^ ]*/bin/python' | awk '{printf \"%s:%s,\", \$1, \$2}'" 2>/dev/null || echo 0)   # per process (2026-11-04 fix)
    out=$("$PYH" "$CPM_CLOUD/jobkit_progress.py" --dir "$pd" --state "$st" --units "$JOB_UNITS" --t0 "$JOB_T0"           --deadline "$JOB_DEADLINE" --cap "$cap" --cpu "${cpu:-0}" --rate "$JOB_RATE" --floor-min "$JOB_STALL_FLOOR_MIN")
    act=${out%% *}; rest=${out#* }; dl=${rest%% *}; msg=${rest#* }
    [ -n "$msg" ] && [ "$msg" != "-" ] && jsay "$msg"
    case "$act" in
      EXTEND) JOB_DEADLINE=$dl; S "echo $dl > /run/neura/deadline" || jsay "deadline write FAILED" ;;
      KILL_STALL|KILL_CAP) S "pkill -f '[v]env[^ ]*/bin/python|[d]5_stdp_standalone'" || true
                           [ "$act" = KILL_CAP ] && return 126 || return 125 ;;
    esac
    sleep "$step"
  done
}

# owner 2026-11-03: a launcher that must start after another job waits on that job's exit-status file (written by job_end
# on every exit path), not on a log line. job_wait_exit NAME [SINCE_EPOCH]: prints that job's rc once NAME.exit has an
# end time at or after SINCE_EPOCH (default now, so a file from an earlier run is ignored).
job_wait_exit() {
  local nm=$1 since=${2:-$(date +%s)} f="$HERE/$1.exit"
  while :; do
    if [ -f "$f" ]; then
      local end; end=$(awk '{print $4}' "$f")
      if [ -n "$end" ] && [ "$end" -ge "$since" ]; then awk '{print $2}' "$f"; return 0; fi
    fi
    sleep 60
  done
}
