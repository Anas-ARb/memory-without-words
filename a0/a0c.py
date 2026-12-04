"""A0c runner entry (DEVIATIONS.md A0c items 1 to 5). Exploratory; no recall score (D11).

    python -m a0.a0c --world 12 --seed 101 --cond main --out results/a0c/w12_s101_main.json
    python -m a0.a0c --world 12 --seed 101 --cond plastoff --out results/a0c/w12_s101_plastoff.json   # check 3b

- D13 circuit version 80c1c1fa only: refuses to start if d13.version() differs (item 1).
- The files A0c runs through but that are outside the version hash (item 2) must equal their sha256 at 92b81d3;
  their sha256 is written into every run file. A difference is a harness fault and nothing runs.
- World hash checked before every run (D6h item 9); worlds 12, 14, 18, 19, 22 and circuit seeds 101 to 105 only.
- main: the A0 battery with every lesion state under D13 (L0 resets sets 1 to 3 and keeps set 4; L1 = set 4 reset to
  3.0 mV; L2 permutes sets 1 to 3 only; per-set resets of sets 1, 2, 3).
- plastoff (check 3b): the A0b plasticity-off schedule frozen at L = 5, intact battery; the freeze records whether
  every weight equals w0, set 4 is at 3.0 mV and alpha is 0.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402
from a0 import d13 as D, runner as A  # noqa: E402

VERSION = "80c1c1fa44d820842d13d451916d834f78c1cfe545e550807dfb4360df584a1e"
WORLDS = (12, 14, 18, 19, 22)
SEEDS = (101, 102, 103, 104, 105)
PINNED = {                                   # sha256 (LF) at 92b81d3 (A0c item 2)
    "a0/runner.py": "907a167f48f15bd164e4544c620241764c64563631029f23ee0488b8cf52cc63",
    "a0/guards.py": "91c734b0e969c804d4e9c7a9595987d13421ddcaadb8f1220a46b6ce524e9dd0",
    "a0/score.py": "f28813004278b9b9028285405755ddf5caf88e85b7437e86d8cd8cda0caade48",
    "a0/d11.py": "25ae30298f21949ca4e406803ad13d7cb1250b963ba7ad4b36844d558ba61fa5",
    "a0/trace_measure.py": "88d5b7e0fa557d71cfbe8c9195b40a5e86603d5aeac9f991a7087e4443e75f84",
    "a0/worlds.py": "8aa90246d80a091f3bb19fa8a5e22b6571e4bfd7db84d868e94bb9de9b69d20b"}
A0C_FILES = ("a0/a0c.py", "a0/a0c_wave.py", "a0/a0c_verify.py", "a0/a0c_trace.py")


def lf_sha(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def integrity() -> dict:
    """Item 1 and 2: version and pinned files. SystemExit (nothing runs) on any difference."""
    v = D.version()
    if v != VERSION:
        raise SystemExit(f"A0c item 1: circuit version {v[:12]} is not 80c1c1fa: not run")
    got = {f: lf_sha(f) for f in PINNED}
    bad = [f for f in PINNED if got[f] != PINNED[f]]
    if bad:
        raise SystemExit(f"A0c item 2: harness fault, these files differ from 92b81d3: {bad}")
    return {"d13_version": v, "pinned_sha256": got, "a0c_sha256": {f: lf_sha(f) for f in A0C_FILES if (ROOT / f).exists()}}


class A0cRunner(D.D13Runner):
    def _freeze(self, L, fallback):
        super()._freeze(L, fallback)
        c = self.c
        self.out["a0"]["freeze"].update({
            "set4_all_3mV": bool(np.all(c.w[c.inh4] == 3.0)), "alpha_all_zero": bool(not np.any(c.alpha)),
            "w_equals_w0_every_synapse": bool(np.array_equal(c.w, c.w0))})


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--world", type=int, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--cond", choices=("main", "plastoff"), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--time-scale", type=float, default=1.0, help="dry runs only: output marked not a result")
    ap.add_argument("--dry-ignore-g1", action="store_true", help="dry runs only")
    a = ap.parse_args(argv)
    if a.world not in WORLDS or a.seed not in SEEDS:
        raise SystemExit("A0c uses worlds 12, 14, 18, 19, 22 and circuit seeds 101 to 105 only")
    dry = a.time_scale != 1.0 or a.dry_ignore_g1
    if a.dry_ignore_g1 and a.time_scale == 1.0:
        raise SystemExit("--dry-ignore-g1 needs a dry run (--time-scale)")
    info = integrity()
    out = Path(a.out)
    if out.exists() and not dry:
        raise SystemExit(f"{out} exists: refusing to overwrite")
    A.below_normal()
    params, sha = D.load_params()
    params = A.apply_time_scale(a.time_scale, params)
    from a0.worlds import check_hash
    world = W.build(a.world)
    check_hash(a.world, world)
    run = A0cRunner(world, params, a.seed, a.cond)
    run.dry_ignore_g1 = a.dry_ignore_g1
    run.out["a0"].update({"world": a.world, "params_sha256": sha, "code_sha256": A.code_hashes(),
                          "time_scale": a.time_scale, "dry_run": dry, **info,
                          "label": ("A0c (DEVIATIONS.md A0c), exploratory. Stage A0. Mechanism only, synthetic data. "
                                    "Not a Stage A result." + (" DRY RUN: NOT A RESULT." if dry else ""))})
    res = run.run_a0(out)
    a0 = res["a0"]
    print(json.dumps({"done": out.name, "status": a0["status"], "L": a0.get("freeze", {}).get("L"),
                      "sim_s": round(res["sim_s"], 1), "wall_s": round(res["wall_s"], 1),
                      "wall_per_sim": round(res["wall_s"] / max(res["sim_s"], 1e-9), 4),
                      "hash_checks": a0["n_hash_checks"], "states": a0["states"]}), flush=True)
    return 0 if a0["status"] != "harness_fault" else 3


if __name__ == "__main__":
    sys.exit(main())
