"""Report-only re-run of D27r (DEVIATIONS.md D27r; owner 2026-11-01): the D27r one-day learning test on S10c B01, arms B
and T, seeds 101 to 105, unchanged except that set-1 pair STDP is off on the plastic day (set 1's pair-STDP step wstep
set to 0 at construction; BTSP, the D21 gate, sum conservation, sets 2 to 4 and the read battery as D27r). Asks whether
the set-1 pair-STDP drift (D36 R5 options D, F, G) also weakened the stored trace, not only firing rates. Licenses
nothing; not a D27r result; a0/d27r.py runs unedited (runner, version and output folder substituted at run time).

    python -m a0.d27r_nostdp run --seed 101 --arm B
    python -m a0.d27r_nostdp evaluate
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d27r as R  # noqa: E402

_V0 = R.version()
TAG = "nostdp1_" + _V0[:16]


class NoSet1StdpRunner(R.D27rRunner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c = self.c
        s1 = c.plastic == 1
        c.wstep = c.wstep.copy()
        c.wstep[s1] = 0.0
        self.out.setdefault("a0", {})["set1_pair_stdp"] = "off (wstep 0 on set 1)"


def use():
    R.D27rRunner = NoSet1StdpRunner
    R.version = lambda cand_sha=R.CAND_SHA: TAG
    R.LABEL = R.LABEL + "; REPORT-ONLY RE-RUN with set-1 pair STDP off on the plastic day (owner 2026-11-01)"


def main(argv=None):
    use()
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=("B", "T"), required=True)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        R.evaluate()
        return 0
    R.A.below_normal()
    R.run_seed(a.seed, a.arm)
    return 0


if __name__ == "__main__":
    sys.exit(main())
