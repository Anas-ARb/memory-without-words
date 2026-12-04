"""Progress-aware limit for jobkit.sh (owner 2026-11-02, after D45: a fixed 2x-estimate limit cut a test mid-run).

Called by job_wait every poll with the job logs fetched from the server. Each finished unit (for example a lived day)
is one log line containing UNIT_PAT and "wall_s": <seconds since that job started>. Decides one action:
  EXTEND <deadline>   jobs progress: keep the server deadline ahead of the projected finish (never past the money cap)
  KEEP <deadline>     nothing to change
  KILL_STALL <dl>     every unfinished job has stalled: no new unit line for 2 x the slowest measured unit (at least
                      FLOOR_MIN), or, before any unit exists, the server's test-process CPU time has not advanced for
                      FLOOR_MIN
  KILL_CAP <dl>       the money cap is reached
Prints "<ACTION> <deadline epoch> <message or ->". State between polls lives in a small JSON file. Stdlib only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
from pathlib import Path

WALL = re.compile(r'"wall_s":\s*([0-9.]+)')


def read_jobs(d, unit_pat):
    jobs = {}
    for root, _, files in os.walk(d):
        for fn in files:
            p = Path(root) / fn
            walls = []
            for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
                if unit_pat in line:
                    m = WALL.search(line)
                    if m:
                        walls.append(float(m.group(1)))
            jobs[fn] = {"walls": walls, "mtime": p.stat().st_mtime}
    return jobs


def hm(t):
    return time.strftime("%H:%M", time.localtime(t))


def decide(jobs, st, units, t0, deadline, cap, cpu, rate, floor_min, now):
    floor_s = floor_min * 60.0
    seen = st.setdefault("seen", {})
    msgs = []
    # 2026-11-04 fix (TC false stall): cpu may be "pid:secs,pid:secs,..." (per process). Progress = any live process
    # gained over 1 s of CPU since the last poll, or a new process appeared. The old summed form fell when a round's
    # jobs ended and the next round started near 0, so no-unit jobs of a new round were judged stalled.
    if isinstance(cpu, str) and ":" in cpu:
        cur = {}
        for part in cpu.split(","):
            if ":" in part:
                pid, sec = part.split(":", 1)
                try:
                    cur[pid.strip()] = float(sec)
                except ValueError:
                    pass
        prev = st.get("cpu_pids", {})
        gained = any(pid not in prev or t > prev[pid] + 1.0 for pid, t in cur.items())
        st["cpu_pids"] = cur
        if gained:
            st["cpu_t"] = now
    elif float(cpu) > st.get("cpu", -1.0) + 1.0:
        st["cpu"], st["cpu_t"] = float(cpu), now
    st.setdefault("cpu_t", now)
    unit_times = []
    for name, j in jobs.items():
        w = j["walls"]
        unit_times += [b - a for a, b in zip([0.0] + w[:-1], w)]
        prev = seen.get(name, {"n": 0, "t": now})
        if len(w) > prev["n"]:
            prev = {"n": len(w), "t": now}
        seen[name] = prev
    slowest = max(unit_times) if unit_times else None
    stall_s = max(floor_s, 2.0 * slowest) if slowest else floor_s
    active = {k: j for k, j in jobs.items() if len(j["walls"]) < units}
    if now >= cap:
        return "KILL_CAP", deadline, f"money cap reached ({hm(cap)}): stopping; results so far come home"
    proj = []
    stalled = []
    for name, j in active.items():
        w = j["walls"]
        if w:
            per = max(w[-1] / len(w), w[-1] - (w[-2] if len(w) > 1 else 0.0))
            proj.append(seen[name]["t"] + (units - len(w)) * per * 1.25)
            if now - seen[name]["t"] > stall_s:
                stalled.append(name)
        elif now - st["cpu_t"] > floor_s:
            stalled.append(name)
    if active and len(stalled) == len(active):
        return "KILL_STALL", deadline, (f"stall: no progress in {len(stalled)} unfinished job(s) for over {stall_s / 60:.0f} min "
                                        f"(slowest unit {slowest / 60 if slowest else 0:.1f} min)")
    if stalled:
        msgs.append(f"stalled job(s) {sorted(stalled)} (others still progressing)")
    want = max([now + 900.0] + [p + 900.0 for p in proj]) if active else deadline
    new = min(cap, max(deadline, want))
    with_units = [j for j in jobs.values() if j["walls"]]       # jobs that never print units (e.g. T1-S) do not block it
    if with_units and proj and not st.get("reported"):
        fin = max(proj) if proj else now
        cost = (fin - t0 + 600.0) / 3600.0 * rate
        msgs.append(f"projection after first units: finish about {hm(fin)}, about {cost:.2f} EUR "
                    f"(cap {hm(cap)}; slowest unit {slowest / 60:.1f} min)")
        st["reported"] = True
    if new > deadline + 300.0:
        msgs.append(f"deadline extended to {hm(new)} (jobs progressing; projected finish {hm(max(proj)) if proj else '?'})")
        return "EXTEND", int(new), "; ".join(msgs) or "-"
    return "KEEP", int(deadline), "; ".join(msgs) or "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--state", required=True)
    ap.add_argument("--units", type=int, required=True)
    ap.add_argument("--t0", type=float, required=True)
    ap.add_argument("--deadline", type=float, required=True)
    ap.add_argument("--cap", type=float, required=True)
    ap.add_argument("--cpu", default="0")
    ap.add_argument("--rate", type=float, default=0.2452)
    ap.add_argument("--floor-min", type=float, default=10.0)
    ap.add_argument("--unit-pat", default='"day": ')
    ap.add_argument("--now", type=float, default=None)
    a = ap.parse_args()
    sp = Path(a.state)
    st = json.loads(sp.read_text()) if sp.exists() else {}
    act, dl, msg = decide(read_jobs(a.dir, a.unit_pat), st, a.units, a.t0, a.deadline, a.cap, a.cpu, a.rate, a.floor_min,
                          a.now if a.now is not None else time.time())
    sp.write_text(json.dumps(st))
    print(f"{act} {int(dl)} {msg}")


if __name__ == "__main__":
    main()
