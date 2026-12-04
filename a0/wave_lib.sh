#!/bin/bash
# Wave kit (owner 2026-11-06): staggered starts, memory guard, per-job RSS and speed. Source it, define job_cmd, then call:
#   job_cmd() { echo "$PY -m a0.d47 job ... --seed $2 ..."; }     # args: arm seed; prints the command
#   run_wave OUT PAR STAGGER_S MIN_FREE_MB < list_of_"arm seed"_lines
# - starts one job every STAGGER_S seconds, at most PAR at a time, so builds do not stack up;
# - guard: a job starts only with at least MIN_FREE_MB available; while it waits the wave logs why, and it never kills a job;
# - each job gets OUT/rss_<arm>_s<seed>.txt (epoch, VmRSS MB, VmHWM MB, every 10 s) and a line in OUT/wave_jobs.txt
#   (arm seed start end rc wall_s peak_mb); OUT/mem_free.txt logs the lowest available memory;
# - run_wave returns nonzero if any job failed. It never swallows a failure.
wave_free_mb() { awk '/MemAvailable/{a=$2}/MemFree/{f=$2}END{print int((a?a:f)/1024)}' /proc/meminfo; }

wave_job() {
  local out=$1 arm=$2 seed=$3 t0 rc peak pid
  t0=$(date +%s)
  # shellcheck disable=SC2046
  $(job_cmd "$arm" "$seed") > "$out/job_${arm}_s${seed}.log" 2>&1 &
  pid=$!
  while kill -0 "$pid" 2>/dev/null; do
    awk -v t="$(date +%s)" '/VmRSS/{r=$2}/VmHWM/{h=$2}END{if(r)printf "%d %d %d\n",t,r/1024,h/1024}' "/proc/$pid/status" 2>/dev/null >> "$out/rss_${arm}_s${seed}.txt"
    sleep "${WAVE_SAMPLE_S:-10}"
  done
  wait "$pid"; rc=$?
  peak=$(awk '$3>p{p=$3}END{print p+0}' "$out/rss_${arm}_s${seed}.txt" 2>/dev/null)
  echo "$arm $seed $t0 $(date +%s) $rc $(( $(date +%s) - t0 )) $peak" >> "$out/wave_jobs.txt"
  return "$rc"
}

run_wave() {
  local out=$1 par=$2 stagger=$3 minfree=$4 arm seed n=0 fails=0 low=999999 f pid
  local -a pids=()
  mkdir -p "$out"
  while read -r arm seed; do
    [ -n "$arm" ] || continue
    # owner 2026-11-12 (45d lost 0.50 EUR): a stop file ends the wave; nothing new starts, running jobs are killed
    if [ -f "$out/TRIP_STOP" ] || [ -f "$out/STOP" ]; then
      echo "$(date +%s) stop file seen: not starting $arm $seed or anything after it" | tee -a "$out/mem_free.txt"
      for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null; done
      return 9
    fi
    while :; do
      if [ -f "$out/TRIP_STOP" ] || [ -f "$out/STOP" ]; then break; fi
      local live=()
      for pid in "${pids[@]}"; do
        if kill -0 "$pid" 2>/dev/null; then live+=("$pid"); else wait "$pid" || fails=$((fails + 1)); fi
      done
      pids=("${live[@]}")
      f=$(wave_free_mb); [ "$f" -lt "$low" ] && low=$f && echo "$(date +%s) lowest available ${low} MB" >> "$out/mem_free.txt"
      if [ "${#pids[@]}" -lt "$par" ] && [ "$f" -ge "$minfree" ]; then break; fi
      [ "$f" -lt "$minfree" ] && echo "$(date +%s) guard: ${f} MB available, need ${minfree}; waiting to start $arm $seed" >> "$out/mem_free.txt"
      sleep 15
    done
    if [ -f "$out/TRIP_STOP" ] || [ -f "$out/STOP" ]; then
      echo "$(date +%s) stop file seen: not starting $arm $seed or anything after it" | tee -a "$out/mem_free.txt"
      for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null; done
      return 9
    fi
    wave_job "$out" "$arm" "$seed" &
    pids+=($!)
    n=$((n + 1))
    sleep "$stagger"
  done
  for pid in "${pids[@]}"; do wait "$pid" || fails=$((fails + 1)); done
  echo "$n jobs started, $fails failed; lowest available ${low} MB" | tee -a "$out/mem_free.txt"
  [ "$fails" = 0 ]
}
