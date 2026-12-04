"""Memory trace of one full job (owner 2026-11-05, RAM per brain). PC only, 0 EUR, no model change: runs the TC base-i g66
seed 115 job exactly as the server did, while a thread samples the Windows working set and commit every 10 s, with a
note of the last job-log line (the lived day). Output results/mem_trace/trace.json.
    python -m a0.mem_trace_job
"""
from __future__ import annotations

import io
import json
import os
import sys
import threading
import time
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
OUT = ROOT / "results" / "mem_trace"


class Tee(io.TextIOBase):
    def __init__(self, f):
        self.f, self.last = f, ""

    def write(self, s):
        self.f.write(s)
        self.f.flush()
        if s.strip():
            self.last = s.strip()[:120]
        return len(s)


def main():
    from a0.mem_inventory import rss
    OUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    samples, stop = [], threading.Event()
    log = open(OUT / "job.log", "w", encoding="utf-8")
    tee = Tee(log)
    t0 = time.time()

    def sampler():
        while not stop.is_set():
            m = rss()
            samples.append({"t_s": round(time.time() - t0, 1), "ws_mb": round(m["ws_mb"]), "private_mb": round(m["private_mb"]),
                            "peak_ws_mb": round(m["peak_ws_mb"]), "peak_private_mb": round(m["peak_private_mb"]), "last": tee.last})
            stop.wait(10.0)
    th = threading.Thread(target=sampler, daemon=True)
    th.start()
    from a0 import d47
    try:
        with redirect_stdout(tee):
            d47.job("r6a", 115, out=OUT, trigger="d36a", cf="g66", world=1001, days=5, pc1=True, rp=True, iltd=True, tc="s3")
    finally:
        stop.set()
        th.join(timeout=15)
        m = rss()
        (OUT / "trace.json").write_text(json.dumps({"samples": samples, "final": m, "wall_s": round(time.time() - t0)}, indent=0), encoding="utf-8")
        log.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
