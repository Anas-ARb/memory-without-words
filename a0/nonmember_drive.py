"""Paper support for the write-mode option (owner 2026-11-07): what drives the non-member cells that a plateau wires in? Saved keep files only.
For every raised set-3 synapse whose presynaptic cell is not a member of the visit's memories, the pre cell's firing in that same visit is compared with its firing at the
same place on day 1 (before most recurrent learning). Pre cells that already fired at least 3 spikes in a day-1 visit to that place are counted as place-driven; the rest
as driven by what was learned since (mostly recurrent input). A write mode that suppresses recurrent input can only remove the second group.
    python -m a0.nonmember_drive
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import s1_eval as S  # noqa: E402

RUNS = (("s1", "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap8", (115, 116)), ("s12", "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12", (115,)))


def main():
    res = {}
    for folder, tag, seeds in RUNS:
        for seed in seeds:
            b = ROOT / "results" / folder / f"{tag}_s{seed}"
            z = np.load(f"{b}_keep.npz")
            k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
            run = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))
            mem = S.members(run, k["ens"])
            idx = np.searchsorted(z["s3_id"], z["syn"])
            pre = z["s3_pre"][idx].astype(np.int64)
            up = z["up"]
            ev = z["ev"]
            evs, vis = k["events"], k["visits"]
            vi, j = [], 0
            for e in evs:
                while not (vis[j]["place"] == e["place"] and vis[j]["day"] == e["day"] and vis[j]["groups"] == e["groups"]):
                    j += 1
                vi.append(j)
            vc = z["visit_counts"]
            places = np.array([v["place"] for v in vis])
            days = np.array([v["day"] for v in vis])
            day1_max = {}
            for P in set(places.tolist()):
                m = (places == P) & (days == 1)
                day1_max[P] = vc[m].max(0) if m.any() else None
            nm = up & ~np.array([mem[e][p] for e, p in zip(ev.tolist(), pre.tolist())])
            place_driven, later, no_day1 = 0, 0, 0
            for e, p in zip(ev[nm].tolist(), pre[nm].tolist()):
                d1 = day1_max[evs[e]["place"]]
                if d1 is None:
                    no_day1 += 1
                elif d1[p] >= 3:
                    place_driven += 1
                else:
                    later += 1
            n = int(nm.sum())
            res[f"{folder}_s{seed}"] = {"non_member_raises": n, "place_driven_on_day1": round(place_driven / n, 3), "not_on_day1": round(later / n, 3), "place_not_visited_day1": round(no_day1 / n, 3)}
            print(folder, seed, res[f"{folder}_s{seed}"])
    (ROOT / "results" / "nonmember_drive.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
