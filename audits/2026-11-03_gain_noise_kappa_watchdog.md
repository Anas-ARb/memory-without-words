# G_I,pop spread, kappa_pop options, and the server watchdog (2026-11-03, no new runs)

## 1. Is the 2.5-fold G_I,pop spread real or noise?

**Limit first:** the step-4 job files store counts summed over the 8 repetitions, not per repetition, so the per-repetition SD the owner asked for cannot be computed from the existing files. What the files do allow (`a0/gain_noise.py`, `results/gain_noise.json`, DERIVED) is to rule out the measure's own noise sources: cell sampling, the count floor and low-count cells.

| Seed (Q6 base) | Mean of cells (declared) | 95% bootstrap over cells | Median of cells | Population total | Cells at floor | Mean count + / - |
|---|---|---|---|---|---|---|
| 101 | 1.514 | 1.479 to 1.550 | 1.125 | 0.892 | 0.4% | 269 / 294 |
| 102 | 2.337 | 2.290 to 2.386 | 1.729 | 1.310 | 0.3% | 265 / 303 |
| 103 (held out) | 1.893 | 1.855 to 1.932 | 1.437 | 1.156 | 0.1% | 273 / 307 |
| 104 | 1.530 | 1.493 to 1.567 | 1.151 | 0.915 | 0.4% | 271 / 297 |
| 105 | 3.773 | 3.711 to 3.836 | 2.937 | 2.232 | 0.1% | 275 / 343 |

- **Cell sampling and the floor are ruled out.** The bootstrap interval is about +-2.4% of each seed's value, against a 2.5-fold spread between seeds. Cells at the floor are 0.1 to 0.4%, and cells with fewer than 5 spikes carry under 1% of the mean.
- **The same spread shows in three different estimators** (mean of cells 1.51 to 3.77, median 1.13 to 2.94, population total 0.89 to 2.23), with the same seed order. So the spread is in the network's response, not in how the gain is summarised.
- **Where it comes from:** the + arm (more inhibition) is nearly the same on every seed (265 to 275 spikes per cell); the - arm (4.9% less inhibition) varies (294 to 343). The spread is in how strongly each network answers disinhibition, which fits a response that steepens toward the cliff at -7.5 to -9.5%.
- **What is still unknown:** whether that answer varies as much between repetitions of the same seed (network-state noise) as between seeds. The 8 repetitions share their random numbers between + and -, which removes Poisson noise but not chaotic divergence after the perturbation. **The measure is not shown to be noisy, and not shown to be clean.** Deciding it needs per-repetition counts: a harness change that saves each repetition's per-cell counts (model unchanged), then re-running 2 seeds' i4cm+- (2 jobs, about 58 min in one wave, about 0.13 EUR server share, or 2 x 44.5 min on the PC). Not run.
- Reading: until then, do not set a reference from these numbers alone.

## 2. How kappa_pop could be set at S10c (proposal, not declared)

Loop gain per day K = kappa_pop x G_I,pop. In a per-day proportional update the error is multiplied by (1 - K) each day: 0 < K < 1 converges without overshoot, 1 < K < 2 converges with overshoot (the sign flips each day), K at or above 2 diverges.

| Option | kappa_pop | K on 101 / 102 / 103 / 104 / 105 | K under 1 on every seed? |
|---|---|---|---|
| (a) per-brain calibration | 1 / G of that brain | about 1.0 on each (by construction, if the measure is clean) | yes, if the measure is clean |
| (b) conservative single value, 1 / largest gain | 0.265 | 0.401 / 0.619 / 0.502 / 0.406 / 1.000 | **yes** (105 at the limit) |
| (c) 4-seed mean | 0.437 | 0.662 / 1.021 / 0.827 / 0.669 / 1.649 | **no** (102 at 1.02, 105 at 1.65) |

- **(a) Per-brain calibration.** Cost per new brain: two step-4 jobs (s+- and i4cm+-) after its S1 day, 44.5 min each on the PC alone, or about 58 min in a server wave (0.47 EUR / 9 jobs = about 0.05 EUR per job, so about 0.10 EUR per brain). For tens to hundreds of NPC brains that is hours of compute per batch, and every calibration perturbs the network toward the cliff (-4.9% inhibition) on every brain. It also inherits whatever repetition noise item 1 leaves open.
- **(b) 1 / 3.773 = 0.265.** The only option with K at or under 1 on all 5 measured seeds. Cost: slow seeds settle slowly (K 0.4 leaves 60% of the error each day: a 30% error needs about 3.5 days to fall under 5%), which pushes settling toward the S8 limit. Near the cliff: no overshoot on any measured seed, so a correction never swings past the target into deeper disinhibition. But 105 sits exactly at 1.0, and an unmeasured seed with a larger gain would overshoot.
- **(c) 0.437.** Faster settling on average, but 102 (1.02) and 105 (1.65) overshoot. Near the cliff this is the dangerous case: when a seed's rate is low, the controller cuts set 4 by more than needed, and on a seed like 105 the next day's cut can be 65% too large. A cut that crosses -7.5 to -9.5% is a runaway (D46 step 4).
- **Recommendation (MINE):** (b), together with the controller floor or rate limit that D46 already requires, so a single day's cut can never reach the edge whatever the gain. Settle item 1 (per-repetition counts) before declaring the value, because a noisy 3.773 could be an over- or underestimate.
- **Which G:** the table uses the declared measure (mean over cells). If the controller's error is a population-total rate, the population-total gains (0.89 to 2.23) are the right ones, and every K is about 40% lower.

## 3. Server watchdog: "token MISSING"

- **What it meant:** the server's own guard (`/opt/neura/server_watchdog.py`, every minute) deletes the server through the Hetzner API when the job is idle or past its limit. It needs an API token in `/etc/neura/self.env` on the server. That file was not on the base snapshot (the design says the owner placed it once and the snapshot keeps it; it was missing on every boot in the log: 2026-11-02 19:57, 2026-11-03 03:49 and 05:47).
- **So the self-delete could not run if the PC dropped.** It would have logged "WANT DELETE ... cannot delete, server keeps billing". The PC-side teardown (jobkit `job_end`, and the PC watchdog) needs the PC alive, so a PC crash during a run would have left neura-1 billing at 0.2452 EUR/h (about 5.9 EUR a day) until someone noticed.
- **Fix (built):** `cloud.sh` `place_token` runs on every `up` before the guard is installed: if the server has no `/etc/neura/self.env`, it copies only the token line from the PC's `hetzner.env` over SSH, mode 600. The token is never printed or logged. Placed on the diagnostic server running now: the file is there (mode 600), the guard's own parser reads it, and a read-only API call from the server with it works (its own server record: neura-1, running). Backups: `cloud.sh.bak_20261103`, `jobkit.sh.bak_20261103b`.
- **Trade-off:** the account's API token now sits on the server, and in the base snapshot after the next `down` refresh. That is the original design, but it means anyone with root on the server could use the token.
- **Live test of the self-delete (not yet run, scheduled after the diagnostic):** `cloud.sh up`, then set `RESCUE=0` (skip the rescue snapshot) and a deadline 21 minutes in the past on the server, and watch from the PC, without any PC teardown, that the server deletes itself. Expected about 10 min server time, about 0.04 EUR. The rescue-snapshot step is not part of the test; a failed rescue snapshot never blocks the delete (the code goes on to delete).

## 4. Launcher wait (fixed in jobkit)

- `jobkit.sh` `job_end` now writes `neura-cloud/<job>.exit` (`rc`, end time, start time) on every exit path, and `job_wait_exit NAME [SINCE]` waits for that file. A chained launcher now waits on the first job's exit status, not on a log line. `run_frz.sh` is running now and is not edited mid-run; it is switched to `job_wait_exit` after it ends.

## 5. Intended S10c controller design (owner 2026-11-03: recorded, NOT declared until the per-repetition check settles)

- **kappa_pop option (b): 0.265** (1 / the largest measured G_I,pop, 3.773 on 105), so the loop gain is at or under 1.0 on all 5 measured seeds.
- **Which gain matches the controller:** the controller's error is E_pop = the mean over CA3 cells of ln max(rbar, floor) - ln max(r*, floor) (`a0/d43.py` line 135), a mean of per-cell log errors. That matches the declared gain, the **mean over cells** of the per-cell secant, not the population-total secant. The update is per waking window, w4 <- w4 x exp(kappa_pop x (t / T_w) x E_pop); one day's waking time is 69.5 s against T_w 72.4 s, so the day's step is about 0.96 x kappa_pop x E_pop.
- **Rate limit (proposal, sized from the cliff data):**
  - Measured: on seed 101 (Q5 base, plasticity off) set-4 cuts of -2.5, -5 and -7.5% on every CA3 cell ran clean with the peak flat; -9.5% ran away. A -4.9% cut (i4cm-) ran clean on 5 seeds x 8 repetitions (step 4b and the q6g wave). The cliff on the Q6 base is not measured (Q16).
  - **Per-day limit:** |delta ln w4| at most 0.025 per lived day (a 2.5% cut at most), split over the day's waking windows in proportion to t. That is a third of the last clean point (-7.5%) and about a quarter of the runaway point.
  - **Cumulative floor:** w4 never below exp(-0.05) x its build value (-4.9%, the largest cut measured clean on more than one seed). A per-day limit alone lets cuts add up (three days at -2.5% reach -7.5%), so the floor is what keeps the controller off the cliff.
  - With kappa_pop 0.265, the limit binds only when |E_pop| > 0.025 / (0.96 x 0.265) = about 0.098 (a 10% mean log-rate error); smaller errors are corrected by the plain rule.
- **Before declaring:** the per-repetition check (item 2) and, ideally, the cliff on a second seed on the Q6 base (Q16), because the floor and limit rest on one seed's cliff.

## 6. Security note (owner 2026-11-03)

- The self-delete token (the account's Hetzner API token) now lives on each neura server in `/etc/neura/self.env` (mode 600) and will be in the base snapshot after the next `down` refresh. Anyone with root on a server could use it for the whole account.
- **The owner will move neura to its own Hetzner project with a project-only token.** Claude does not do this, and never prints the token.
