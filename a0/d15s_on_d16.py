"""D15s (DEVIATIONS.md D15s, report-only, licenses nothing under D11): D15 on D16 at plant strengths 1.8 and 1.9 x w0.
a0/reach_check.py runs with D16 substituted as in a0/d15_on_d16.py; the levels, results folder and banner are set at
run time. Results go to results/reach_sweep/<V>/; the D15 files are never touched. After each seed the round draws
(P, P', G, G') must equal D15's (item 3), or the sweep stops.

    python -m a0.d15s_on_d16 run --seeds 101 102 103 --no-evaluate
    python -m a0.d15s_on_d16 run --seeds 104 105 --no-evaluate
    python -m a0.d15s_on_d16 evaluate --seeds 101 102 103 104 105
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d15_on_d16 as W  # noqa: E402

LEVELS = (1.8, 1.9)
D15_DIR = ROOT / "results" / "reach_check" / W.D16_VERSION
ROUND_KEYS = ("round", "P", "Pc", "G", "Gc")


def same_rounds(seed, out_dir):
    new = json.loads((out_dir / f"w1_s{seed}_d15.json").read_text(encoding="utf-8"))["d15"].get("rounds")
    old = json.loads((D15_DIR / f"w1_s{seed}_d15.json").read_text(encoding="utf-8"))["d15"].get("rounds")
    pick = lambda rs: [{k: r[k] for k in ROUND_KEYS} for r in rs or []]  # noqa: E731
    if pick(new) != pick(old):
        raise SystemExit(f"D15s item 3 fault: seed {seed} round draws {pick(new)} differ from D15's {pick(old)}")
    print(json.dumps({"seed": seed, "rounds_equal_d15": True, "rounds": pick(new)}), flush=True)


if __name__ == "__main__":
    W.use_d16()
    from a0 import reach_check as RC
    RC.RT = W.RT
    RC.LEVELS = LEVELS
    RC.OUT_NAME = "reach_sweep"
    RC.BANNER = [RC.BANNER[0], "D15s (D15 at 1.8 and 1.9 x w0), report-only; licenses nothing (D11)"]
    run_seed = RC.run_seed

    def checked(seed, out_dir, scale):
        run_seed(seed, out_dir, scale)
        if scale == 1.0:
            same_rounds(seed, out_dir)
    RC.run_seed = checked
    sys.exit(RC.main())
