# Proposal (not run): S10c package gains on the Q6 base (2026-11-03)

**Why:** Q6 (set 3 static, D47) is the base going forward. Held-out seed 103's inhibitory gain moved 17.5% between the Q5 and Q6 bases (step 5: G_I,pop 2.295 to 1.893). The only S10c reference (step 4b) is on the Q5 base and rests on 2 seeds, with 103 30% off (weak reference, TUNING_LOG 2026-11-03).

**Protocol:** step 4b unchanged except the base: S10c, D37 + D45-off + Q5 + **Q6**, pkg_v2 in gain-measure mode (kappa_pop 0, slow rules off on S1), nursery 9003, R 8, repetition seeds default_rng([seed, 35, j]), arms s+- at +-0.1 (10% of CA3, default_rng([seed, 34])) and i4cm+- at +-0.05. Seeds 101 and 102 set the values; 103 held out. Analysis as step 4b (`a0/d46_step4.py analyse`), output to a new folder and a new file; nothing becomes a package value until declared.

**Code needed (small, harness only, version hash unchanged):** a `--q6` switch on `a0/d46_step4.py job` adding q6_set3_pstdp_off (the same dict D47 step 5 used); a job runner script. Check: `a0.d36.version()` before and after; a 1% smoke.

**Jobs:** 101 s, 101 i4cm, 102 s, 102 i4cm, 103 s = 5 jobs. 103 i4cm on the Q6 base exists (D47 step 5, `results/d47/step5/f2_s103_i4cm.json`, same base and version) and can be reused, as step 4b reused 101 s.

## Options

| Option | Jobs | Machine | Time | Cost |
|---|---|---|---|---|
| A | 5 (101, 102 set; 103 held out) | PC, one at a time | 5 x 44.5 min (measured, step 4b) = 3.7 h | 0 EUR |
| B | 5 | neura-1, one wave | about 10 min boot + about 45 to 60 min (one job's length, ESTIMATE: step-4 jobs not measured on the server) = 0.9 to 1.2 h | 0.9 to 1.2 h x 0.2452 = 0.22 to 0.29 EUR |
| C (recommended) | 9: B plus 104 and 105 on both arms (4 seeds set the values, 103 held out) | neura-1, one wave | same wall time as B (9 parallel jobs on one server) | 0.22 to 0.29 EUR; per-job server speed under 9-way load not measured, so up to about 0.35 EUR |

- **Recommendation: C.** It fixes the weak-reference problem in the same wall time and about the same cost. Under the run rules (server when it saves more than 15 min), B or C beats A by about 2.5 h.
- **Prediction (MINE, for the record if approved):** on the Q6 base, G_I,pop on 101 and 102 is 10 to 25% below step 4b's (2.949, 3.559), as 103 was (-17.5%), P 0.6. With 4 seeds, the held-out 103 is within 20% of the reference, P 0.5.

## params_pkg_s10c.json marked unsafe (done)

- `a0/params_pkg_s10c.json` holds the 800-cell G_ref,S 15.89 and G_ref,I 5.15 (D35 check f'). It is marked unsafe for S10c package runs until replaced by declared S10c values (DEVIATIONS 2026-11-03).
- **Guard (built):** `a0/d43.py` `s10c_guard`, called in `D43Runner.__init__`: an S10c (more than 800 CA3 cells) pkg_v2 run refuses while the gains' `pkg_gain_meta.from` says "800 cells", unless it is a gain measurement (`pkg_gain_measure`). Tested: S10c with kappa_pop 0.307 and the loop on: refused; S10c gain measurement (step 4 params): allowed; 800-cell pkg_v2 (`v2_params`): allowed. Model version fb12afd2 unchanged (`a0/d43.py` is not in VERSION_FILES).
- **Not covered:** the older D42 package path (pkg_v1, `a0/pkg.py` prepare) reads the same file at S10c. A guard there would change the version hash (`a0/pkg.py` is in VERSION_FILES); no S10c pkg_v1 run is planned.
