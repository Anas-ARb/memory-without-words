# STATE 2026-12-04 (newest; read first, then the 2026-12-02 handoff block below)

- **Repo is standalone** (own .git; old D:\PP\cell-place-memory and -a0-d47 copies are no longer used; all branches on GitHub). **Cloud tools are inside the repo:** `cloud/server.sh`, `cloud/jobkit.sh`, `cloud/hcloud.py`, launchers in `cloud/launchers/`, state/logs in `cloud/state/` (git-ignored). Use these, not D:\PP\neura-cloud. Python for PC-side helpers: system Python 3.11 (stdlib only). Template launchers: `cloud/launchers/run_speed2.sh`, `run_verify.sh`.
- **Fast noise adopted (owner 4 Dec; reviewer conditions: no mixing, and any "bar met" claim re-confirmed on exact noise):** every NEW wave job adds `--noise zig` (2.15x faster; equivalence passed over 5 seeds, audits/2026-12-04_speed2_report.md). Code default stays exact (the 47b bit-identity gate still runs flag-off). New reference = the zig working-design runs (results/speed1_cloud/.../z_*, results/speed2_cloud/.../z_*). Never compare zig runs with exact-noise runs; re-run any other arm with zig first. Reports state the noise used. See DEVIATIONS.md 2026-12-04.
- **Item 74 done:** 74a/74c diagnostics; 74b (switch test) not supported: holding inhibition high trades recall for precision; day-10 IL reference now exists (results/i74b_cloud/.../ilref_*, exact noise). Reviewer question queued: selective inhibition (onto non-core cells) as the next design question; 2A on hold.
- **Published (owner):** Zenodo 10.5281/zenodo.24839824 (report PDF, proof pack, fingerprints of all 88 GB) and a LinkedIn post. Sources in `publication/`; private answer kit `publication/private/QA_KIT.md` (never publish). Corrections = a new Zenodo version + errata.
- **Money:** CUMULATIVE restarted 4 Dec (invoice paid). 4 Dec spend 1.20 EUR; owner envelope 2.0 EUR, hard stop 1.80: 0.60 left.
- **Rules added today:** nothing runs on the PC (owner 4 Dec), research must open and quote its sources (audits/research/prompt_rules.txt; Gemini runs search-only and is verified by a Claude agent).

---

# HANDOFF FOR A NEW MODEL (written 2026-12-02; state as of 23 Nov 13:59, nothing has run since). READ THIS BLOCK FIRST

Everything below this block is older history (newest first). This block is self-contained: a model that reads only this block can start work.

## 0. What this project is
- **Goal:** a spiking hippocampus model (EC, DG, CA3, CA3 interneurons, CA1) that lives simulated days in a small world (places, events such as bite, danger, meal, sale, talk, sleep), forms memory cores in CA3, and later recalls them from a place cue. "Memory Without Words": no labels, no scripts; everything must come from connections and learning.
- **Current question:** can recall reach the owner's bar (recall >= 0.60 for ordinary memories, >= 0.75 for strong ones, strict precision >= 0.88, wrong-place guard G2 <= 1.25) and can a memory be added to and updated? Not yet: recall of strong memories is about 0.44 to 0.61 under the working design.

## 1. Where things are
- **Repo:** `D:\PP\cell-place-memory-a0`, branch `stage-a0`, origin `https://github.com/Anas-ARb/cell-place-memory.git`. Last commit 292f809 (Item 71 Stage 2 report). Uncommitted at hand-off: `audits/OWNER_QUEUE.md` (the reviewer's 23 Nov 13:59 entry) plus this HANDOFF block; commit both.
- **Python (numba):** `D:\PP\cell-place-memory\build\venv\Scripts\python.exe`. Run modules as `python -m a0.<name>` from the repo root.
- **Model code:** `cpm/` (circuit; e.g. `cpm/circuit.py`), `a0/` (444 files: job drivers, scorers, cloud scripts). Main job driver `a0/d45.py` (CRLF line endings: patch it with a Python script, not sed), cue/recall stage `a0/cue30.py`, checkpoints `a0/ckpt.py`, world builder used through `W.build` in d45.
- **Records:** `DEVIATIONS.md` (every model change, newest at the end), `TUNING_LOG.md`, `TESTS_DECLARED.md`, `RESEARCH_QUEUE.md`, `REPORT.md`, `facts/` (fact library: grep `facts/facts.csv` before any literature search, cite fact ids).
- **Per-item files:** `audits/<date>_item<N>_declared.md` (written BEFORE any number), `audits/<date>_item<N>_report.md`, scores in `audits/scores/<date>/score<N>.json`.
- **Work queue:** `audits/OWNER_QUEUE.md` (read it from the BOTTOM). `audits/AGENT_LOG.md` is the agent's running log for the reviewer.
- **Cloud tools:** `D:\PP\neura-cloud\` (`run_<item>.sh` launchers built on jobkit, `cloud.sh`, `hcloud.py`, `ccx.sh`, `combined_cap.sh`). Server list check: `/d/PP/neura-brain-v2/venv/Scripts/python.exe /d/PP/neura-cloud/hcloud.py list`.
- **Owner-facing summary:** the claude.ai artifact "Memory Without Words" (nine progress bars; overall 41.7% by its formula). Re-count: `audits/2026-11-23_item70_scoreboard.md`.

## 2. How work flows (roles)
- **Owner** (the user): decides money, scope and design adoption. Replies are short; the owner works on several projects at once on the same PC.
- **Reviewer** (a separate Claude session): writes APPROVED items, rulings and questions into `audits/OWNER_QUEUE.md`. The coding agent wakes it with the RemoteTrigger `trig_01Xy3UNiybWjH3yUUt4xq9xJ` (action `run`; only its stored prompt is passed, body text is dropped, so put the content in OWNER_QUEUE first).
- **Coding agent (you):** runs APPROVED items in order without stopping. Open design or money questions go into OWNER_QUEUE plus the trigger, NOT a question dialog to the owner (owner rule 23 Nov: "Next time ask the session").
- **Per item:** declaration file (lines, predictions with probabilities, the 5 brain-way lines, cost cap, timing) committed before any number -> run -> scorer -> report with Brier scores -> commit + push -> send the report file to the owner (SendUserFile) -> append to AGENT_LOG and OWNER_QUEUE -> fire the reviewer trigger.

## 3. Hard rules (owner; breaking them has cost money or trust before)
- **No runs on the PC (23 Nov):** "Stop running test on the PC. We don't have enough memory." No jobs, smokes, preflights or resume checks locally. The PC only edits, commits, launches cloud launchers, fetches results and runs light offline scorers on saved files.
- **Cloud:** Hetzner cpx62 `neura-1`, 0.2452 EUR/h, via `neura-cloud/run_*.sh` (jobkit: progress-aware money cap, stop file, stall kill). Up to 8 jobs per cpx62 (TC-size jobs: 6). After every wave: server deleted AND `hcloud.py list` checked empty. Never lose data to the cap; a launcher takeover (kill the PC watch by PID, attach a `run_*_t.sh <T0 epoch>`) only with the reviewer's/owner's approval and within the cap. Never edit a running script (bash reads as it goes): write a new file.
- **Launch hygiene:** the launcher refuses uncommitted changes, so commit first. Check `ps`, wave logs, results folders and the cloud list before a launch (orphan watchers have double-launched). Check `pgrep` patterns in a copied launcher (Item 70D lost 0.02 EUR to a stale pattern). Cloud scripts must `source "$REPO/a0/wave_lib.sh"` (Item 71 Stage 2 attempt 1 lost 0.02 EUR).
- **Science rules:** declare lines and predictions before any number; Brier-score every prediction; never retune or move a line after results (report ambiguity instead); show arithmetic for every time and cost figure; give the expected wall time before every launch; label each number IN/OUT of its target; five brain-way lines in every declaration (region; separate module; what happens if missing; recall imperfect/salient; connections, not scripts); research before any fix (literature, working examples first); published mechanisms re-implemented from equations with credit.
- **Cost reporting:** every report gives TODAY and CUMULATIVE spend.
- **Writing:** no em or en dashes anywhere. Write Python files with the Write tool (backslash heredocs get mangled in this shell).
- **Security:** never read `.env*` or secret files, never print tokens. Never send the owner's email to any outside service (no Unpaywall, no email in a User-Agent or URL); say this in every research-agent prompt. Research agents read the web only: no downloads, no accounts, no emails. Downloads need owner approval. Leave the owner's apps alone (check that AION2 and DD2 are not hurt before launches); kill only your own processes by PID.
- **Agent use:** reading/search/research goes to Sonnet agents; coding stays on the main model.

## 4. Science state (what is established)
- **Working design for recall (owner adopted, 21 Nov):** the two-feature monitor gate, Item 67e: `a0/cue30.py --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25` (+ `--save-replay`). Guard G2 10 of 10; recall gain +0.046 to +0.065; strict 0.883 to 0.934; strong-memory recall 0.44 to 0.61 (bar NOT reached).
- **Guard G2:** core mean at wrong places / IL reference median; line 1.25. The IL reference runs are 5-day runs (`a0/score47c.py` RUNS), so G2 is only comparable for 5-day runs.
- **Gap filler (cortex-like, offline, `a0/score68.py`, THETA 0.5):** learns co-activity from recall sets and fills cores. With 3 to 4 re-exposures it adds +0.20 to +0.27 (70B). 70D, 9 seeds: gain 9 of 9, strict >= 0.86 only 6 of 9 (robustness NOT met); misses are on world 1001, and come mostly from the gated recall itself (28 to 43 wrong cells per cue), not from the filler (70E). No theta fixes both lines.
- **Replay sources:** four rest-replay routes failed (69 to 69d: all-or-none or runaway; P3's TM constants U 0.2 / tau_f 1500 ms / tau_d 20 ms facilitate). Lived place-cued recalls are rare: 0 to 1 per strong memory in 5 days (70A).
- **Ordinary memories (73B):** 95% form cores; tagging-window share 21 to 50%. Design note `audits/2026-11-23_item73_ordinary_design.md` lists candidates A, B, C (C = inhibitory plasticity for precision); none adopted.
- **Update test (Item 71 Stage 2, cloud, 10 lived days, 3 seeds x test/control):** "updated" 0 of 3. Old memory KEPT (test within 0.05 of control on 6 of 6, a real positive); new content recalled on only 1 of 6. Real new finding: precision erodes with lived time even in the control (strict 0.86 to 0.95 at day 5 -> 0.74 to 0.89 at day 10). The day-10 G2 values (1.40 to 2.32) are NOT interpretable (5-day IL reference); the guard line stays unchanged and U3 is unscored until a day-10 IL reference exists.
- **Scoreboard:** nothing moves; bar 9 (adding and updating) stays 25%.

## 5. Open, owner-only decisions (NOT queued; do not start any of them without a queued APPROVED item)
1. A new cap of about 0.6 EUR for a day-10 IL reference (IL arm for 10 days, 3 seeds, one server, about 2.2 to 2.5 h, about 0.55 to 0.65 EUR).
2. The precision-erosion question as a design (e.g. candidate C, inhibitory plasticity, from Item 73).
3. Closing the loop (putting the filler inside the circuit).
- **Money:** the owner's 23 Nov envelope was 1.50 EUR with a hard stop at 1.30; 0.98 spent (70D 0.32 + 71 Stage 2 0.66), so 0.32 left before the hard stop. Ask whether that envelope still applies. CUMULATIVE spend about 21.60 EUR. No server is running (last check 23 Nov 13:55; re-check with `hcloud.py list`).
- **Reviewer's last word (OWNER_QUEUE, 23 Nov 13:59):** "Agent: idle". So the correct first action is: read OWNER_QUEUE from the bottom; if nothing new is APPROVED, stay idle and say so.

## 6. Tools and harnesses built most recently (for re-use)
- `a0/m2.py` + `NEURA_M2=test|control`, `NEURA_M2_DAY0` (default 5), `NEURA_M2_FORCE` (smokes only): adds a changed event at each test place after DAY0 (control strips it). Hooked in `a0/d45.py` right after `world = W.build(...)`. `a0/cue30.py` writes M2 cue trials as keys `m{j}_*` and `m2meta`.
- Scorers (light, offline, allowed on the PC): `a0/score70a.py` to `score70e.py`, `score71s2.py`, `score73b.py`.
- Cloud scripts: `a0/i70d_cloud.sh`, `a0/i71s2_cloud.sh`; launchers `neura-cloud/run_i70d.sh`, `run_i71s2.sh`, takeover `run_i71s2_t.sh`.
- Rest-replay harness (parked): `a0/rest69.py` (STD, ABORT_FULL), `a0/rest69_rung1.py` (env NEURA_BAND_LO, NEURA_REST_STD, NEURA_ABORT_FULL, NEURA_STEP, NEURA_MAX_STEPS).

## 7. Known traps
- A checkpoint holding a memory-gate window closure resumes only at its last lived day (`a0/ckpt.py`): day-5 states cannot be resumed to day 10; use straight N-day runs.
- 1% scale runs a 1-day smoke with no state and no memory cores (`a0/d45.py` ~line 376): useless for resume or memory checks.
- `a0/trip47b.py` (tripwire) cannot parse 10-day file names (IndexError on the "d5" tag); its declared behaviour on error is "wave not stopped".
- PC memory reaper kills background watcher shells (not cloud jobs). Do not restart watches on your own; check OWNER_QUEUE by hand when asked.
- PC vs cloud JSON summaries can differ in the last digit; arrays are bit-identical (ruled harmless 19 Nov).
- In world 1170, "sale@1" already happened once on day 4, so it is not purely new content in the update test.

## 8. Latest reports to read first (in this order)
1. `audits/OWNER_QUEUE.md` (bottom ~60 lines)
2. `audits/2026-11-23_item71s2_report.md`, `audits/2026-11-23_item71_update_plan.md`
3. `audits/2026-11-23_item70_scoreboard.md`
4. `audits/2026-11-23_item70d_report.md`, `audits/2026-11-23_item70e_report.md`
5. `audits/2026-11-23_item73_ordinary_design.md`, `audits/2026-11-23_item73b_report.md`
6. `audits/2026-11-20_item67e_report.md` (working design)

---

# REFERENCE ARM DECLARED, MODEL CHANGES STOPPED (2026-11-07 evening; read this first)

- **Reference arm (DIAGNOSTIC):** g66d50 = memory-level gate (`--memory-gate`, an oracle: MODEL-ASSUMPTION) + danger salience gain 5.0 (`--cf g66d50`), cap 12, TC s3, base i, cue30. On the mean of 2 exact draws at x 0.75 it passes strict and adjusted on both seed groups: 0.522 / 0.925 and 0.535 / 0.933 (adjusted 0.978 / 0.982). G1 and G2 are 8 of 8 on both draws, G3 IN, g1 quiet. danger@1 259 cells (3.2%), bite@4 225 (2.8%). Bite recruits 0.449 on seeds 115 to 118. `audits/2026-11-07_d50_result.md`.
- **The combined arm (gate + g66d34) also passes strict on the exact stream**, now with g1 quiet exact (0.031 / 1.8).
- **Owner 2026-11-07: model changes stop here.** Next is the owner's choice from `audits/2026-11-07_identity_sources_list.md` (where memory identity could come from without labels; log-only tests listed, nothing run). Key fact: DG gets only EC place input in the model (`cpm/circuit.py:125`).
- **Non-oracle step 1a:** the best local rule reached 15% of the oracle's gain; stopped as declared (`audits/2026-11-07_local_rule_design.md`).
- **Identity tests (2026-11-07 late, log-only and logger runs, 0 EUR):** 1a: identity present in the event ensembles. 1b proxy and 1b proper (few-ms): killed (best 0.598). 2: killed at the line. 3a: killed. Anti-tag: passes all declared controls on seeds 116 and 117, but reads as freshness (likely schedule-made, one world). Candidate rule proposed, NOT built. Next needs the owner: log precision estimate, second world, Sonnet biology check. `audits/2026-11-07_id1bms_antitag_result.md`.
- **Tools:** `a0/mmcx_eval.py` (exact draws), `a0/permem_eval.py` (per memory), `a0/local_est.py` (log-based rule estimates).

# STATE 2026-11-07 (read this first)

- **Owner rule on speed (2026-11-07): speed up only what leaves the results identical.** Anything touching the kernel must give bit-identical output on one seed against the unchanged path (same machine), or state a tolerance and get the owner's approval first. Live noise stays a screening tool; anything near a line is confirmed on the exact stream. Kernel work (plastic path, sum normalisation, multi-core, GPU) waits for owner approval.
- **Pre-agreed branches (owner 2026-11-07):** S1 separates (AUC >= 0.80, both seeds) AND MG reaches recruited >= 0.4 and precision >= 0.85 on any arm: write the burst gate on paper and run it as a diagnostic wave, within 2 EUR per run. No separation, or MG misses strict by far (no arm at recruited >= 0.4 with precision >= 0.75): stop and report. No other model change without the owner.
- **Every job now keeps everything** (`a0/keep.py`). PC: 3 jobs at once after the >= 4 GB free check.

- **Version d616c87c.** Lean is the wave default (`--study` for the full path). `--noise zig` off by default, screening only; results and near-line calls confirmed on the exact stream. 16 jobs fit one cpx62 with a 60 s stagger (`a0/wave_lib.sh`).
- **Standing rules (`a0/gates.py`):** provisional G3 slope with the old G3 beside it for two waves; noise SD and N-of-8 ranges in every table; near-line arms get 2 extra exact seeds (16 jobs per arm).
- **Target cue (`audits/2026-11-07_target_cue.md`):** CX ii recruits about half the uncued core, precision 0.65; TC i keeps precision 0.96, recruits 6%. No state has both.
- **R34 done (`audits/2026-11-07_r34_result.md`):** rank 3 + rank 4 fail: 0 of 8 at every cap and drive. Cap and drive slide along one trade-off; cap 8 x 0.75 gives recruited 0.513, precision 0.620, false 140 (23 allowed). Cap 16 worse, runaway 2 of 8. Exact-stream confirmation skipped (cannot change the verdict; recorded).
- **FC done (`audits/2026-11-07_fc_false_cells.md`):** false cells are other memories' core cells (636 of 636), with true-like inputs and the same set-4 loss; threshold test 132 vs 23 allowed, so which synapses are strong must change. Literature: 0 comparable counts at scale.
- **FO done (`audits/2026-11-07_fo_origin.md`):** 82% of strong inputs onto false cells were made in other visits, 15% for true cells; bridges 53% vs 45%. Strict OUT (0.585), adjusted OUT (0.720, false 79 vs 24). Tiny models: no counted zero with shared cells.
- **MG done (`audits/2026-11-07_mg_result.md`):** member gate: strict 0 of 8; closest cap 16 x 1.0, 0.438 and 0.836; adjusted cap 16 x 0.75 0.586 and 0.950. Neither branch fired; burst gate not started.
- **MG12 done (`audits/2026-11-07_mg12_result.md`):** cap 12 x 0.75 adjusted 0.537 / 0.980 with G1, G3 IN, fails G2 on danger only (5 of 8). Strict OUT (0.83). Resume from day 5 works (305 s vs 1,936 s). 16 jobs at 20 s fit (8 GB free).
- **Next, awaiting the owner:** S12, membership/gating/DG/overlap literature with Opus checks, readout line (D) all reported. Local membership design (set-2 event input plus burst threshold) is bounded, not estimated; it needs a model change.
- **Speed next:** the plastic path in the kernel.

# MEMORY AND SPEED DONE (2026-11-06; read this first)

- **Memory:** `audits/2026-11-06_memory_root_cause.md`. Cause r.masks; switch --lean (default off); peak 1.68 GB (build), running 1.43 GB; identical simulation output; 16 jobs fit a cpx62 with staggered starts (PC figures; Linux wave not run).
- **Speed:** `audits/2026-11-06_realtime_speed.md`. Recall 2.7 x; normal draw about 78%; 0.60 x without it (timing only).
- **Ledger:** `a0/resource_ledger.py`, `results/resource_ledger.txt`; preflight prints LEDGER CHANGED; re-run at every stage and region.
- **PENDING OWNER DECISIONS:** (1) lean as default (version changes); (2) one 16-job staggered wave as Linux proof, about 0.3 EUR; (3) accept a statistical tolerance for cheap noise, or keep identity at about 1.5 x; (4) CA3 line: ranks 1 and 2 of the working-examples note (literature criteria; which target) and rank 3 (about 0.75 EUR) still wait.
- **Cost rule (owner):** anything that needs reading goes to Sonnet agents; coding on Opus.

# TC DONE (2026-11-05 00:15; read this first)

- **Order of the 2026-11-04 evening, all done:**
  - CX option (c) (`audits/2026-11-04_cx_option_c.md`): the base-ii "4.9% false recall" reason was withdrawn; no default base.
  - CELLREC (`audits/2026-11-04_cellrec_result.md`).
  - Dendritic literature (`audits/2026-11-04_dendritic_literature.md`, F1433 to F1457).
  - Q19 queued.
  - TC declared, built, run and scored (`audits/2026-11-05_tc_result.md`).
- **TC outcome:** no completion anywhere; specificity restored (G1 and G2 8 of 8 in all arms); W about 0.5.
- **PENDING OWNER DECISION:** (a) the dendritic step (clustered plasticity needed); (b) salience-dependent capture (literature first); (c) a capture-share sweep 0.25 to 0.57 on base i.
- **Cloud lessons (in DEVIATIONS and memory):**
  - The jobkit_progress false stall at round boundaries is fixed (per-process CPU).
  - TC-size jobs peak at 4.2 to 4.6 GB, so at most 6 at a time on a cpx62.
  - Hetzner limits raised 2026-11-18 (shared 40, dedicated 16): the CCX43 is no longer blocked by cores; still not by the 640 GB snapshot (build it from ubuntu-24.04).
- **Tools:** `a0/tc_merge.py`, `a0/tc_cloud.sh` TC_JOBS / TC_PAR / TC_ARMS, `neura-cloud/run_tc*.sh`, `combined_cap.sh`.

# CX DONE (2026-11-04 17:40; read this first, then the block below)

- **CX result:** `audits/2026-11-04_cx_result.md`; DEVIATIONS CX result line. Commits from 1f6ec80 onward are pushed. No server is running.
- **Outcome:** base ii (normalisation off) upper-bound cue 5 of 8 PASS, the first unforced completion. Steady and partial cues still 0 of 8. Base i 0 of 8. RR in ii fell to 5 of 8, with false recall 4.9%.
- **PENDING OWNER DECISION:** (a) realistic two-population consolidation (literature: about 30% kept, tau at least 42 d; rest tau about 1 d); (b) the dendritic step for the steady and partial cues; (c) analyse the RR drop first (no run).
- **Cloud:** limits raised 2026-11-18 (shared vCPU 40, dedicated 16): big waves can go on one CCX43 (64 GB, first use needs a 1% bit-identity smoke vs cpx62) or on two cpx62 at once. CCX43 tool: /d/PP/neura-cloud/ccx.sh (neura-x, plain ubuntu + guard + uv, no snapshot); jobkit JOB_SERVER=neura-x JOB_UP/JOB_DOWN=ccx.sh JOB_RATE=0.5216. Tools: `cloud.sh` NEURA_SERVER; `hcloud.py` NEURA_SERVER_TYPE; `combined_cap.sh`; `a0/cx_merge.py`.


# RESUME HERE (2026-11-04 15:45; session closed by the owner; start a fresh session from this block)

**Repo and branch:** D:\PP\cell-place-memory-a0, branch stage-a0, pushed to origin (last commit "IL result ..."). Python with numba: D:\PP\cell-place-memory\build\venv\Scripts\python.exe. Server: neura-1 (Hetzner cpx62, 0.2452 EUR/h) via D:\PP\neura-cloud\run_<name>.sh launchers (jobkit; progress-aware limit; cap 2 EUR per run). No server is running; billing is stopped.

**Where the science stands (all in DEVIATIONS.md, newest entries at the end; audits/2026-11-0x_*.md per step):**
- **Model line in use (diagnostics, not adopted):** CF (event ensemble 7%, salience gain on eligibility: bite/danger 6.6, meal/sale 2, talk/sleep 1), Q6c (set-3 p 5.7% at 2.98 mV), Q6b (plateau-gated set-3 BTSP with the activity threshold).
  - **RP (repeated plateaus plus Li's binary Q6b rule) is a CANDIDATE for the base (owner),** since it lifted full-cue recall from 5 of 8 to 7 of 8.
  - The repeat world is w1001 (bite at field_4, danger at smithy_1 on days 1 to 4; day 5 is the next-day probe day).
- **Recall:** full-cue recall at CA1r(G) works (RR rule): 5 of 8 (CF/CP), 7 of 8 (RP, false 4.3%), 8 of 8 (NR, false 11.6%; IL, false 12.8% / 8.5%). Set-3 normalisation gives specificity.
- **Completion (owner: REQUIRED; the A0 limit is the current state, not final):** no condition completes a core with learned weights. Tests: CP, CP2, PC1 (partial cue), BS0 (bursts), XD (2 x 2), RP, NR, IL. Best unforced upper-bound rise: +0.55 (IL base ii), against a line of 1.0. Only the XD override of own-core W to 1.0 reached the line.
  - **Diagnosis:** recruited global CA3i inhibition holds the other half down; the excitation is near its learned maximum.
  - **Literature:** no evidence that real inhibition spares a 3 to 5% assembly (Rolotti 2022 density limit). Kim and Kim 2025's selectivity needs sparse engrams.
- **Last result:** IL (coincidence iLTD at CA3i -> CA3, Udakis 2020; plateau-gated; floor 0.5; 6-day restore). Core inhibition only reaches about 0.78 by day 5 (decay restores it), CA3i recruitment rises, false recall rises. 0 of 8 in both bases.

**PENDING OWNER DECISION (nothing is declared or running):** after IL, choose one of:
1. A dendritic step: literature first (CA3 two-compartment models, NMDA spike thresholds; F1331 to F1334), then a declared proposal.
2. A stronger iLTD variant (slower restore so the 0.5 floor is reached; likely more false recall).
3. Stop the completion line for this stage.

Also open: the B1R CA1 readout at 12.4 Hz (on file, paused); the fixed ensemble -> CA1r -> EC5 -> event relay chain is non-biological and 7 to 25 x short (unchanged, to be replaced later); the neutral-talk game-design question.

**Standing rules added this session (also in memory):**
- Clean-export preflight smoke before every server launch (`a0/preflight_smoke.sh`, wired into each run_*.sh; needs 4 GB free on the PC).
- Push to origin with every progress commit (GitHub has had intermittent 500s: retry in the background, do not block).
- Each run in its own process for bit-identity checks (two runs in one process differ).
- Any silencing blocks spikes outright, never a voltage hold.
- Long or multi-job runs go on the server.
- The launcher refuses with uncommitted changes, so commit HANDOFF.md before launching.

**How to evaluate or rerun the recent steps:** `python -m a0.<name>_eval` (cp, cp2, rr, pc1, bs0, xd, rp, nr, il); checks `python -m a0.<name>_check`; launchers `bash /d/PP/neura-cloud/run_<name>.sh`.

**Facts library:** facts/facts.csv 1,404 rows (F1297 to F1404 added this session); data_stats S0103 to S0112 (hc-3 awake CA3 bursts: about 2.2 spikes per burst). Papers indexed in facts/papers/INDEX.md (Kim and Kim 2025, Knierim 2016, O'Reilly 2014, Vardalakis 2023, Li 2024 full).

---

# Handoff (2026-11-03; D47 closed by the owner; start a fresh session from here)

**Decision state**
- D46 is closed, with step 4 FAIL accepted.
- D47 accepted by the owner (no runaway on 4 of 4 seeds with set-3 STDP off). Step 5 is held until the re-declared step 4. The full D47 report is not written yet (the follow-ups are in `audits/2026-11-02_d47_followups.md`).
- **HN1 BUILT** (owner decision 1): per-cell CA3/CA3i counts per day, wake/sleep/probe, in `a0/d45.py` `hn1_attach` (wraps the job's c.run, since sleep replay bypasses _run; recorded in DEVIATIONS). Version fb12afd2 before and after. 1% smoke seed 111 (`results/hn1_smoke/`): per-cell sums equal the population rows exactly; run bit-identical to D47's cloud smoke.
- **Option A** (decision 2) and **step 4 at +-0.05** (decision 3) declared in DEVIATIONS; the margin cliff and the controller floor requirement added to the D46 open items (decision 4).

**Run status**
- **D47 chain:** DONE 22:36 (`results/d47/STATUS`, `chain.log`).
  - C1 to C6 PASS (`results/d47/checks.json`).
  - Step 2: 104, 105, 106, 107 closed on S7, S8, S7, S7; D46 had S7 on all four (`step2.json`).
  - neura-1 step 3 + O2 at commit 0dee0d3: gated PASS (`results/d47/evaluate3.json`; files in `results/d47_cloud/`).
- **Margin sweep:** done 22:42 (`results/d46/margin/sweep.json`). No runaway at 0, -2.5, -5 or -7.5%; CA3 peak flat at 0.64 to 0.67 Hz; the -9.5% arm (step 4) ran away. The edge lies between -7.5% and -9.5%, with no graded rise before it.
- **Option A DONE (2026-11-03 00:06, about 0.28 EUR, server deleted):** 0 runaways in 8 (P 0.7 MATCHED), gate (c) fails 8 of 8 (P 0.8 MATCHED), HN1 row check PASS on all 8. Raw P7 flags 4 of 8 (117, 118, 119, 122: +27 to +30% or -19 to -20% day changes), all drifts under the owner's pre-result rule (peak 1-s 0.67 to 0.69 Hz, control 0.64 to 0.67). Bumps are waking only (HN1). With D47: 0 in 12, P 0.032 if the switch did nothing. `results/d47a_cloud/results/d47a/evaluate_a.json`; TUNING_LOG 2026-11-03. HN1 whole-session spread against hc-3 (Q14) not yet computed.
- **Step 4 at +-0.05 DONE (2026-11-03 02:40, PC, 0 EUR):** no runaway on any arm; G_I,pop 2.949 / 3.559 / held-out 2.295 (101/102/103); kappa_pop 0.307; G_ref,S 11.58; K_pop(103) 0.705 (report-only). Owner prediction (measurable on 101 to 103, P 0.6) MATCHED. `results/d46/step4b/analysis.json`, `a0/params_q5_s10c_gains.json`.
- **Step 5 (D47 P10) DONE (2026-11-03 03:32, PC, 0 EUR):** K_pop(103) 0.582 on the Q6 base against 0.705 (step 4b), ratio 0.825: IN 0.8 to 1.2, P10 (P 0.8) MATCHED, near the lower edge. `results/d47/step5.json`.
- **Weak reference (owner):** S10c gain rests on 101 and 102; 103 is 30% off. kappa_pop 0.307 / kappa_S 0.0432 not package values until declared. `a0/params_pkg_s10c.json` still holds 800-cell G_ref,S and G_ref,I (TUNING_LOG 2026-11-03).
- **Nothing is running.** neura-1 deleted (no servers listed).

**Owner order 2026-11-03 (D47 closed):** 1 HN1 spread (DONE), 2 full D47 report, 3 propose Q6-base S10c gains + guard on a0/params_pkg_s10c.json, 4 queue (CA3 inhibition change speed literature; second-seed cliff on Q6; Q6b from Li 2024, owner supplies the PDF).
- **Item 1 DONE:** `audits/2026-11-03_hn1_spread.md`, `results/hn1_spread.json` (`a0/hn1_spread.py`). CA3 days 1-4: log10 SD 0.405 IN (hc-3 0.409), share < 0.1 Hz 0.118 IN low half (0.217), p95/p5 24.2 IN (16.8); days 3-4 widen past hc-3 (p95/p5 85 to 92 OUT). Sleep 21 s/day: sleep counts Poisson at a common rate, so wake-vs-sleep per cell is not testable; sleep adds no cell-specific quiet cells. CA3i log10 SD 0.082 OUT (hc-3 0.45 to 0.56): interneurons nearly uniform.
- **Item 2 DONE:** `audits/2026-11-03_d47_report.md`. 11 of 14 matched; misses P4 (T1-S moved +0.33 and -0.17 Hz, band 0.15), P8 (gate (c) 0 of 4), P9 (day-4 ens/other 1.92 to 2.06, limit 1.4). P2 MATCHED (set 3 exactly 1.0 on 12 seeds), P6 MATCHED.
- **Item 3 DONE (proposal, not run):** `audits/2026-11-03_q6_s10c_gains_proposal.md`. A: PC 5 jobs 3.7 h 0 EUR; B: neura-1 0.9 to 1.2 h, 0.22 to 0.29 EUR; C (recommended): add 104, 105 for 4 reference seeds, same wall time, up to about 0.35 EUR. Needs a `--q6` switch on a0/d46_step4.py (not built). params_pkg_s10c.json marked UNSAFE; guard `a0/d43.py` s10c_guard built and tested (version unchanged).
- **Item 4 DONE (queued, not now):** RESEARCH_QUEUE Q15 (CA3 inhibition change speed, for the controller rate limit), Q16 (cliff on a second seed, Q6 base), Q13 status (Q6b waits for the owner's Li 2024 PDF).

**Owner order 2026-11-03 (second):** 1 option C gains on the Q6 base (RUNNING), 2 redistribution literature + diagnostic proposal (no runs), 3 queue Q17 (interneuron heterogeneity), Q18 (sleep).
- **Item 1 (gains) DONE, see below:** neura-1, `neura-cloud/run_q6g.sh`, log `neura-cloud/q6g.log`, results to `results/q6g_cloud/`; 9 jobs, 8 at a time (3.27 GB each, 32 GB server); ETA 1.7 to 2.2 h, 0.42 to 0.54 EUR, 1 EUR cap. At home: copy `results/d47/step5/f2_s103_i4cm.json` into the fetched folder with q6 true, then `python -m a0.d46_step4 analyse --q6 --step-i 0.05 --ref-seeds 101,102,104,105 --out <folder>`; per-job server time from `times.txt`.
- **Item 3 DONE (queued, not now):** RESEARCH_QUEUE Q17 (CA3 interneuron heterogeneity; Claude's cliff hypothesis), Q18 (sleep length and sleep rates).
- **Item 2 DONE (no runs):** literature audits/2026-11-03_redistribution_literature.md (Karlsson and Frank 2008: CA3 population rate flat about 0.3 Hz over 5 to 6 days; Mizuseki and Buzsaki 2013: CA1 13.3% of cells give 50% of spikes; Priestley 2022: new-field probability about 60% then under 40% over 3 days [corrected 2026-11-03: that figure is the share of new fields classed BTSP-like (Fig. 5E), not a plateau or new-field probability; Priestley measures new fields accumulating exponentially over trials, tau 3.9 (familiar) to 6.4 (novel) trials]; Rolotti 2022: inhibition-mediated competition). Code check: set-1 BTSP already is Milstein eq. 1 (soft cap, W-dependent depression), so that hypothesis is rejected; open: no familiarity fall in plateau probability, no plateau competition, no acting homeostat. Proposal audits/2026-11-03_redistribution_diagnostic_proposal.md (arms B BTSP frozen, F all frozen from day 2, seeds 115 to 118, about 0.28 EUR, R1 to R4). World day 3 has 10 of 12 event visits. Awaiting the owner.
- **Cost cap now 2 EUR (owner 2026-11-03):** jobkit default JOB_CAP_EUR 2.0 for new launches; the running q6g launch keeps 1 EUR (set at launch; its estimate is 0.42 to 0.54 EUR).

**Owner order 2026-11-03 (third):** 1 run the redistribution diagnostic after the gains wave (cap 2 EUR); 2 owner-added predictions recorded (DEVIATIONS); 3 per-cell stability report (DONE); 4 Li 2024 STAR Methods when the PDF is in the repo.
- **Items 2 and 3 DONE:** predictions in DEVIATIONS. Stability (audits/2026-11-03_hn1_spread.md, last section): Spearman wake day 1 vs 2 0.706 IN, day 1 vs 4 0.488 OUT (reference 0.57 to 0.89 is within-day); day-4 top 1% in day-1 top 10%: 0.625 (chance 0.10): concentration grows on cells that started high.
- **Item 1 BUILT, launch queued:** freeze arms in a0/d45.py (smokes pass; version unchanged); neura-cloud/run_frz.sh waits for the gains launcher to exit, then one new neura-1 wave (8 jobs, about 70 min, about 0.28 EUR, cap 2 EUR); log neura-cloud/frz.log, results to results/frz_cloud/. ON arm = option A files 115 to 118. "Why this run" section at the top of audits/2026-11-03_redistribution_diagnostic_proposal.md.
- **Item 4 waits:** Li 2024 PDF not yet in the repo.
- **Owner checks 2026-11-03:** arm B freezes BTSP and the sum normalisation together (the normalisation runs every plastic call; recorded). When the gains wave ends: record measured per-job server times (results/q6g_cloud/.../times.txt) and use them for every future cloud estimate (proposal 0.22 to 0.35 EUR, projection 0.69).
- **Q6-base gains DONE (08:44, 0.47 EUR, server deleted):** G_I,pop 101 1.514, 102 2.337, 104 1.530, 105 3.773 (ref 2.288, kappa_pop 0.437); held-out 103 K_pop 0.827. Predictions: 101 and 102 10 to 25% below step 4b MISSED (-48.7%, -34.3%); 103 within 20% MATCHED. G_I,pop varies 2.5-fold across seeds (single-cell secants agree within about 3%): still a weak reference, not a package value. Per-job server time 57 to 59 min at 8 parallel (TUNING_LOG, memory rule).

**Owner order 2026-11-03 (fourth, no new runs):** audits/2026-11-03_gain_noise_kappa_watchdog.md.
- **Gain noise:** per-rep counts are not stored, so within-seed SD cannot be computed. Cell sampling (bootstrap about +-2.4%) and the floor (0.1 to 0.4% of cells) ruled out; median and population-total estimators show the same 2.5-fold spread and seed order; the spread is in the response to disinhibition (- arm 294 to 343 spikes per cell, + arm 265 to 275). Repetition noise undecided: needs a per-rep harness change + 2 jobs (not run).
- **kappa_pop options (proposal):** (b) 0.265 keeps K at or under 1 on all 5 seeds (0.40 to 1.00); (c) 0.437 gives 0.66 to 1.65 (102, 105 over 1); (a) per-brain about 0.10 EUR and 2 jobs per brain. Recommendation (b) + the controller floor or rate limit, after the per-rep check.
- **Watchdog:** token MISSING meant the server could not delete itself if the PC dropped. Fixed: cloud.sh place_token on every up (token line only, mode 600, never printed); placed on the running diagnostic server, parsed, read-only API call OK. Live self-delete test pending after the diagnostic (about 0.04 EUR). Trade-off: token on the server and in the next base snapshot.
- **Launcher wait:** jobkit job_end writes neura-cloud/<job>.exit; job_wait_exit waits on it. run_frz.sh to be switched after it ends.

**Owner order 2026-11-03 (fifth):** 1 live self-delete test after the diagnostic (neura-cloud/test_selfdelete.sh, ready); 2 per-rep check BUILT (smoke OK, version unchanged), runs after the test: neura-cloud/run_gainrep.sh, about 1.1 h, about 0.27 EUR, then python -m a0.gain_reps; 3 intended design recorded (kappa_pop 0.265, per-day limit 0.025, floor -4.9%; mean-of-cells gain matches E_pop), not declared; 4 security note recorded (owner moves neura to its own Hetzner project).

**Owner changes 2026-11-03 (sixth):** per-rep check on the PC (not the server); then Q16 on seed 105, Q6 base (cuts 0, -4.9, -6, -7.5, -9.5%), report-only, prediction runaway at -7.5% or less P 0.55; if runaway at -6% or less, floor and daily step shrink. Chain built: a0/pc_gainrep_q16_chain.sh (start after the diagnostic results are home; log results/pcchain.log, STATUS results/pcchain.STATUS). run_gainrep.sh (server) not used.
- **Redistribution diagnostic DONE (09:16, about 0.12 EUR, server deleted):** continued set-1 BTSP plus its sum normalisation causes the redistribution and the cue fading; not the schedule, not the decay (audits/2026-11-03_redistribution_diagnostic_result.md). R1 MISSED (twice), R2 (twice), R3, R4 MATCHED. Next by the declared table: a BTSP bound from the literature (familiarity-dependent plateau probability, plateau competition) with Q6b, declared before any build. Day bumps occur frozen too.
- **Running:** PC chain (per-rep 101, 105 then Q16 on 105; results/pcchain.log); self-delete test on neura-1 (neura-cloud/selfdelete_test.log).

**Owner order 2026-11-03 (seventh):** split BTSP from its sum normalisation.
- **Self-delete test PASS** (09:21, server deleted itself about 1 min after arming; no servers listed after).
- **Item 1 DONE:** audits/2026-11-03_sum_normalisation_literature.md. No support for strict per-cell sum conservation at hippocampal synapses: Royer and Pare 2003 is amygdala, "little change in total weight" (ABSTRACT-ONLY); no EC-to-CA3 or EC-to-CA1 sum study found. Milstein 2021 (VERIFIED, full text): BTSP "appears to be inherently stable", no normalisation; network stability from inhibition lowering plateau probability. Oh 2015 (VERIFIED, CA1): neighbour spines shrink 21 to 28%, only within about 3.4 um and after more than 3 potentiated spines; reviews: balance is a population average, not exact. Homeostatic scaling about 2%/h up, 0.6%/h down. Hypothesis: the model pull (rate 0.5 per window) is far stronger than any measured mechanism.
- **Item 2 RUNNING (owner 2026-11-03: N does not wait for the PC chain):** arm N (freeze norm), neura-cloud/run_frzn.sh launched after the self-delete test with no servers listed; one wave of 4, about 30 min, about 0.11 EUR; log neura-cloud/frzn.log; predictions in DEVIATIONS. Evaluate with a0/frz_eval.py extended to N.
- **Per-rep check DONE (PC, 10:06):** sums equal q6g bit for bit; within-seed SE of the 8-rep G_I,pop 0.68 (101) and 1.33 (105) against between-seed SD 0.93: too noisy to set a reference (TUNING_LOG). Q16 DONE (10:25): seed 105, Q6 base, no runaway at any cut up to -9.5% (peak 0.64 to 0.67 Hz); prediction MISSED; shrink rule not triggered; seed and base confounded against 101 / Q5.
- **Arm N DONE (10:30, about 0.26 EUR, server deleted):** N like ON and worse (ens/other 2.76 to 2.97, p95/p5 131 to 138, cue 0.084 to 0.088): BTSP itself drives the erosion; normalisation is a partial brake. Next by the owner table: plateau probability falling with familiarity, or plateau competition. Plateau counter broken (fix before reuse). Launcher incident recorded (DEVIATIONS).

**Owner order 2026-11-03 (eighth, no new runs):** audits/2026-11-03_plateau_trigger.md.
- **101 on Q6 at -9.5%: runaway** (prediction MISSED): edge seed-dependent; controller limits essential.
- **Item 1 DONE:** counter fixed (circuit plat_n in HN1, ca3_plateaus in the npz); old counter read the D36a log, empty in R6a. Smoke: 256 plateaus on 255 ensemble cells; bit-identical.
- **Item 2 DONE:** R6a uses the D18 threshold trigger (cpm/circuit_d18.py 141, 177): ensemble cells only, driven by event input, fixed per cell, no familiarity fall-off, once per window. D36a (only with d36_set2: T1-S, step 4): pw = 1 - exp(-h m t), m rises with own event drive, one-shot per memory and place (formed).
- **Item 3 DONE (proxy):** top 1% are 100% ensemble cells; ensembles (about 13% of CA3) carry 0.62 to 0.76 of spikes on days 3-4 in ON vs 0.29 to 0.47 frozen. Exact per-cell counts need a run (about 0.26 EUR), not run.
- **Item 4 DONE (proposal, not declared):** audits/2026-11-03_btsp_bound_proposal.md. B1 familiarity: P_fire = exp(-n_cg / 4) (Priestley tau 3.9 to 6.4 trials, VERIFIED; mapping MINE). B2 inhibition gate: P_fire = 1 - R_g / 0.5, 0 above (Milstein Eq. 19 to 20, VERIFIED; slope NOT VERIFIED, linear stand-in). Harness-first test (c.thr per window), seeds 115 to 118; option 1: ON-C + B1 + B2, 12 jobs, about 2.2 h, about 0.54 EUR (recommended); option 2: B1 + B2, about 0.27 EUR. Predictions P-B1a/b, P-B2a, P-B12, P-ONC. Bound is a prerequisite for Q6b. Owner decision needed: D18 trigger or D36a as the base trigger. Correction: Priestley 60%/40% is the BTSP-like share of new fields, not a plateau probability.

**Owner order 2026-11-03 (ninth):** 1 base trigger D36a (recorded; D18 retired after A36 passes); 2 A36 test BUILT (parameters only, version unchanged, declared as a model change; q, h, k, clip calibrated at 800 cells only; T1 at S10c in band in T1-S form; A36 params equal T1-S), launching: neura-cloud/run_a36.sh, 8 jobs, about 1.2 h, about 0.29 EUR, results to results/a36_cloud/; 3 B1/B2 stay proposals; Priestley corrected in 4 files.
- **A36 DONE (12:45, about 0.28 EUR, server deleted):** no drift but no place-to-event association in 4 days (A36 per-memory ens/other 0.79 to 1.11 vs D18 1.3 to 2.8); A36 plateaus about 1/50 of D18. Owner rule: A36 weakens learning, so options go to the owner: (a) D36a with a higher rate, (b) D18 + B1 or B2, (c) D36a + B1 instead of one-shot formed. Fix the learning readout first (cue mean did not track learning). D18 stays in use until decided. ON-C equals option A bit for bit. audits/2026-11-03_a36_result.md.

**Owner order 2026-11-03 (tenth, no runs):** audits/2026-11-03_a36_limits.md.
- **Item 1 DONE:** no bug (expected 53 to 56, observed 42 to 57). Binding: event windows per (memory, place) (15 of 19 pairs see 1 window) x hazard (pw 0.142): about 2.5 plateau cells per pair; q-pool 16% used. q-binding prediction MISSED.
- **Item 2 DONE:** plateau cells learn (at their place 60 to 73 vs 21 to 25 for non-plateau ensemble cells, 5 elsewhere; 83 to 90% above); association invisible by dilution (about 2.5 of 120). Prediction MATCHED.
- **Item 3 DONE:** audits/2026-11-03_cells_per_memory_literature.md: Luboeinski 2021 recall fails at 100, threshold 150, works 200+ (p 0.1; about 15 assembly inputs per cell); CA3 active per room 0.14 (Alme 2014), 18% per session (Vazdarjanova 2004); CA3 9% of fields on lap 1 (Dong 2021). Model: 120 per memory, 12 own-ensemble recurrent inputs.
- **Proposal (not declared):** audits/2026-11-03_learning_option_proposal.md: Q6b on D36a with ev_ens 200, after the PDF fixes the gating side (decisive: postsynaptic only would not cure the dilution). No p*/h inside the printed range (CA1 0.017 to 0.025, CA3 band 0.006 to 0.013) gets near 150 to 200 cells from one exposure. One window per pair is realistic for an NPC (episodic), not for lap-based rat studies.

**Owner order 2026-11-03 (eleventh):** Li 2024 (owner read, to verify from the PDF): gating is postsynaptic; ensemble-200 not approved.
- **Item 1 DONE (recall readout, audits/2026-11-03_a36_limits.md section 3):** A36 core recalls at its place (about 10x control, 92 to 100%), but the event readers do not (A36 0 to 0.019 Hz, same as elsewhere; ON-C readers about 7x control). The core is too small to read.
- **Item 2 IN PROGRESS:** literature agent (audits/2026-11-03_replay_plateau_literature.md).

**Owner order 2026-11-03 (twelfth):** readout path. Item 1 DONE (audits/2026-11-03_a36_limits.md section 4): no route synapse is plastic (cpm/circuit_route.py 12); readout = fixed labelled line ens(G) to CA1r(G) (0.925 mV, line 97) to EC5 to event cells (0.794 mV); the core is about 50x short of driving CA1r (DERIVED). Correction: not w_ca3_ev. Item 2 DONE (audits/2026-11-03_ca1_btsp_readout_literature.md): one plateau can suffice (Milstein VERIFIED; Bittner ABSTRACT-ONLY); window about 6 s; ramp +6.73 mV per induction; weights up to about 2.5x over about 200 CA3 inputs at 40 Hz give 6 to 8 mV (VERIFIED); unitary CA3 to CA1 EPSP 0.131 mV (ABSTRACT-ONLY); dendritic spike needs about 20 inputs in 6 ms (ABSTRACT-ONLY). 2 to 5 core cells give about 1 to 1.6 mV after BTSP: not enough alone. Replay literature DONE (audits/2026-11-03_replay_plateau_literature.md): plateaus largely absent in SWRs (VERIFIED); replay boosts tagged cells; added to Q18.
- **Item 3 DONE (proposal, not built): audits/2026-11-03_three_levers_proposal.md.** Recommend (b) CA1 BTSP at CA3 to CA1r, event-triggered: binds the place's whole active CA3 set (about 99 of 800 inputs; place cue 12.4% active), DERIVED about 20 mV per 20 ms after one plateau vs about 9.5 at other places (threshold 15). (a) replay is not a plateau source; (c) ensemble 200 changes little. Then Q6b after the PDF. Test: 4 jobs, about 0.17 EUR; predictions L1 to L4. Item 3 (three levers) after both.

**Owner order 2026-11-03 (thirteenth): B1R approved as a declared diagnostic.** DEVIATIONS B1R (declared before code, 6897e64). Built: a0/ca1btsp.py (in VERSION_FILES; version fb12afd2 -> 26aca771), harness core-mute probes in a0/d45.py, flags in a0/d47.py (--b1r, --mute-core). check-gen PASS. 1% smokes: mute probes leave the run bit-identical; B1R transparent with no plateaus (864,099 set-5 synapses). 800-cell build checks running (results/b1r/checks_800.json). Then neura-1 wave of 4 (neura-cloud/run_b1r.sh, about 45 min, about 0.18 EUR), evaluation a0/b1r_eval.py. L4 restated against 17 per window (register is 120 at S10c). Corrections recorded: 2.5x cap MODEL-ASSUMPTION; 6.73 mV is the mean peak Vm change per induction.

**Fact library (owner standing task 2026-11-03):** facts/facts.csv (1,253 rows: VERIFIED, ABSTRACT-ONLY, DERIVED, NOT VERIFIED, MODEL-ASSUMPTION; owner corrections F0001 to F0021), facts/data_stats.csv (92 CRCNS rows, facts/make_data_stats.py), facts/papers/INDEX.md (PDFs and text git-ignored; Li 2024 awaited), facts/README.md (rule: grep facts/ before any literature search, cite ids, add the same day). Outside every VERSION_FILES list. Milstein 2.5x retagged MODEL-ASSUMPTION in F0635, F1031 and the F1253 split of F1248; two 2026-11-03 records annotated. Inconsistencies listed by the seeding agent are open (p* history, h 0.167 vs 0.145, Guzman PMID, p_basal units, Alme tags, Grienberger laps, Mizuseki shares, Rolotti DOIs and others): to resolve one by one, not done.

**Owner order 2026-11-03 (trigger facts):** DONE. h 0.145 (a0/d36.py 44, 163) is DERIVED (1 - exp(-1/6.4) from Priestley tau 6.4, P3), not calibrated, not printed; B1R declaration corrected. p* history recorded (0.15 MODEL-ASSUMPTION draft; 0.10 DERIVED; 0.09 DERIVED; 0.021 DERIVED, live); DEVIATIONS line 4174 annotated. Milstein p_basal 0.0075: printed per 1 s of running, applied by coin flips each 10 ms step (conversion not stated; Methods read). Facts F0054, F0100, F0138, F0175, F1071, F1119, F1191, F1202, F1230 fixed. hc-6 description read (audits/2026-11-03_crcns_hc6_description.md; lab authorship condition; sleep = rest box). D:/Papers/Brain holds CRCNS PDFs and two archives (not opened), no Milstein or Li PDF.

**Owner papers (2026-11-03):** D:/Papers/Brain/papers/ (31 PDFs, read-only); text extracted to facts/papers/text/ (git-ignored). **Li 2024 VERIFIED** (audits/2026-11-03_li2024_verification.md): postsynaptic gating, binary 4 s rule, reciprocal plateau cells, 46/185, 14/185, 5.8 +- 0.1 trials (80/70), about 10 s window with +-2 s depolarization; facts F1245 and F1254 to F1262. Methods S1 still to read before Q6b. INDEX.md identification of all 31 files and other fact upgrades: pending, between runs.
- **B1R DONE (14:10, about 0.14 EUR, server deleted):** no recall (0/180; core-silenced 0/154; false 0). CA1r plateaus 17 per window as expected; set-5 W p99 1.005: ET full at 40 Hz (set 1 scale) vs model CA3 about 4 Hz (real in-field 5 to 7, peak 12 to 13.5 Hz, F0034 to F0036). Owner choice: ET scale for set 5 (a) CA3 peak about 12 to 13.5 Hz, (b) keep 40 Hz, (c) review CA3 rates first. audits/2026-11-03_b1r_result.md.

**Owner order 2026-11-03 (B1R scale, (c) then (a)):** (c) DONE: hc-3 ec013.978 (50 CA3 pyr, linear): 40% with a field; field-cell peak median 2.7 Hz (p90 18.6), in-field mean median 1.9 (p90 11.5); 3.4% of CA3 active per running 300 ms (2.6 spikes) vs model 12.4% (1.36). (a) DECLARED, not built: set-5 ET full 12.4 Hz. Pre-build check: potentiation at the place, none in background, false-recall overlap 7%, but CA1r drive about 9.0 mV vs 15 threshold: recall not expected from one plateau. Owner decides: run as declared, or close the drive gap first. audits/2026-11-03_b1r_scale_declaration.md. Lesson saved to memory (reused constants checked first).

**Owner order 2026-11-03 ((ii), research first):** revised rerun prediction recorded (recall >= 50% P 0.15). Item 1 DONE (audits/2026-11-03_ca3_sparse_strong_literature.md; facts F1263 to F1289: Vyleta 3-spike burst P 0.82; Torborg FFI; GoodSmith DG 9% active; Li 2024 DG inhibition did not change CA3 BTSP). Item 4 DONE (proposal, not declared): audits/2026-11-03_ca3_sparse_strong_proposal.md: the gap is the tail (>= 7 Hz: model 0.8% vs real 1.6% at the same 0.5 Hz mean); pre-build: real pattern gives 24% of places over CA1r threshold after one plateau (3.8% false) vs 0% for the model. Recommend P1 (DG to CA3i feedforward inhibition) as a report-only PC sweep first (about 30 to 40 min, 0 EUR). Item 2 DONE: model CA3 at a place = EC coincidence (about 9 of 193 EC inputs active; P(fire) 1.7% at 8, 27% at 12, 61% at 14); DG mossy (20 inputs, 25 mV jump) lifts P(fire) only 8.4% to 15.7%; CA3i tonic about 22 Hz. Item 3: candidate sessions listed (recommend vvp01 2006-4-18_13-06-01, 568 MB, and ec016.1047, 839 MB; other animals): waiting for the owner. Item 4 after item 1. audits/2026-11-03_ca3_drive_and_sessions.md.

**Owner order 2026-11-03 (sweep):** CA3 sparse/strong sweep, P1 + H levers, report only, PC. Built (harness only, version unchanged; the circuit_route edit tripped the D16 frozen-file guard and was reverted). Pass 1 DONE (audits/2026-11-03_ca3_sweep_pass1.md): no arm reaches 1.5% at 7 Hz (control 0.97%, best H2 1.06% with CA3 SD 0.62 over hc-3; P1 lowers mean and tail together). Predictions P1 MISSED, H MISSED. Pass 2 (a0/sweep_ca3_chain2.sh) STOPPED by Claude Code for low PC memory at 15:07; orphan jobs ended; not restarted, waits for the owner (needs about 7 GB free for 2 jobs).

**Owner order 2026-11-03 (sweep closed; tail history):** sweep closed after pass 1; pass 2 stopped on neura-1 (launcher signalled for teardown). Rules saved (long/multi-job tests on the server; PC memory check before any PC job; token MISSING checked). audits/2026-11-03_tail_history_check.md: (1) model tail is 2.4 to 3.4% plateau cells, flat over days: prediction MISSED; (2) no novel linear-track CA3 session in hc-3; propose ec013.982 (same 50 cells, midSquare, fam 2, 482 MB) and ec016.939 (fam 1, 1.17 GB): owner go; 2D maps needed; (3) Methods S1 not in the PDF: Cell supplemental information (doi 10.1016/j.cell.2024.09.041), or the bioRxiv supplementary material.

**Owner order 2026-11-03 (Li full PDF, Q6b draft):** sweep pass 2 teardown confirmed (neura-1 deleted 17:34, about 0.01 EUR; no servers; no processes). Li 2024 full PDF indexed and extracted; STAR Methods items verified (schematic rule; binary Eq. 1; ten laps from w 0.25 feeding Eq. 8; Eq. 6 continuous form); facts F1290 to F1296. Q6b declaration DRAFT (audits/2026-11-03_q6b_declaration_draft.md): schematic potentiation with ET scaled to CA3 12.4 Hz plus binary depotentiation, postsynaptic gating, W 0 to 1 (6.8 mV max). Pre-build: W 0.82 at 4.5 Hz, 0.30 at 0.4 Hz; plateau-cell drive 2.5x at its place but 1.4x elsewhere (background leak); optional presynaptic threshold (ET >= 0.25). No reciprocal attractor at the model plateau rate (k 2.5 to 13). Cost about 0.15 to 0.28 EUR. Predictions Q1 to Q5.

**Owner order 2026-11-03 (Q6b declared; scale):** Q6b declared (DEVIATIONS Q6b): threshold in the rule, 12.4 Hz ET and q+(0)=0 accepted. Build found set 3 is a kernel plastic set: sum normalisation and decay act on it; kernel cap raised 2x -> 4x (W 1). Pre-build addendum (results/q6b_prebuild2.json): own-place drive 2.04x, elsewhere 1.06x after normalisation. 800-cell checks PASS (version c1de021b); pre-set rule says threshold changes nothing, so both arms run. Wave launched 18:01 on neura-1 (8 Q6b jobs + 3 set-3 connectivity T1-S jobs, about 55 min, about 0.25 EUR); evaluate with `python -m a0.q6b_eval --arm thr` and `--arm nothr`. Scale proposal (audits/2026-11-03_scale_proposal.md) ACCEPTED: keep S10c, no N or per-cell scaling. Next (owner): literature step (engram fraction, salience; agent writing audits/2026-11-03_engram_salience_literature.md), model caps (ensemble 1.5% MODEL, q 0.144 DERIVED from CA1, h 0.145 DERIVED from CA1; core cap 0.22% vs real CA3 engram 3.1-3.5% of all CA3 (Cupolillo 2025, F1300-F1301; Denny 2014 misread corrected, F1297)), then a core-fraction proposal with pre-build at p 4-5.7%; declare set-3 p 4-5.7% for a later build from the connectivity measurement (rec057c, rec040c, rec057u).

**Q6b result 2026-11-03 (audits/2026-11-03_q6b_result.md):** gated PASS both arms; own-place +16% (11.5 -> 13.3 Hz); tail and recall unchanged; Q1 Q3 Q5 MATCHED, Q2 Q4 MISSED. Connectivity: p 5.7%/2.98 mV and 4%/4.25 mV neutral on T1/H/rates; declared as Q6c (not built). Denny misread corrected; engram target Cupolillo 2025 3.1-3.5% (about 5% DERIVED); F1297-F1317 added. Next: core-fraction proposal, core-fraction PROPOSAL written (audits/2026-11-03_core_fraction_proposal.md): e 7% + salience gain on q (bite/danger 6.6, meal/sale 2, talk 1) + Q6c p 5.7%; awaits owner.

**CF diagnostic 2026-11-03 (DEVIATIONS CF):** owner approved as a declared diagnostic (3 arms g66 / g37 / g1; e 7%, Q6c, Q6b). Built (version fea213f0), 800-cell checks PASS. Wave launched on neura-1 (commit 035fc6d; 12 R6a + 3 T1-S, 8 at a time, about 75 min, about 0.3 EUR). When home: `python -m a0.cf_eval` (results/cf_cloud/full/cf/evaluate.json), report per the owner's list, predictions MATCHED/MISSED. Open game-design question on record: neutral talk never forms a core under this rule.

**CF result 2026-11-03 (audits/2026-11-03_cf_result.md):** 0.28 EUR. Salience grows the aversive core 8x (61 cells, own-core 3.4 measured) but recall cannot be scored: readers silent everywhere (readout block) and aversive memories get only 1 exposure in 4 days (C1 NOT TESTABLE). T1 out of band at e 7%. Awaiting owner: readout (CA3-level score or B1R 12.4 Hz), exposures (longer runs or world), T1 recalibration.

**CP test 2026-11-03 (DEVIATIONS CP):** repeat world 1001 (bite at 4, danger at 1, days 1-4), 5 lived days, CA3 completion probe (B with half A left active vs silenced; pass dP >= 2 x max(dQ, 1/|B|) on day 5, 4+ exposures). Checks PASS (one process per run; two runs in one process are not bit-identical: harness finding). Wave launched on neura-1 (commit f8d8382, 8 jobs, about 70 min, cap 2 EUR). When home: `python -m a0.cp_eval`.

**CP result 2026-11-03 (audits/2026-11-03_cp_result.md):** 0.27 EUR total. Cores reach 2.7-4.5% of CA3 with 13-21 own-core inputs after 4 aversive exposures (g66), but no measurable within-core completion (a few percent, not above g1); the pre-set rule passes both arms (not discriminating). The core's place response is 4-5x the control (feedforward). Awaiting owner: discriminating completion test, set-3 normalisation diagnostic, readout of the CA3 response.

**CP2 2026-11-04 (DEVIATIONS CP2):** owner verdict on CP recorded (Claude's rule badly designed; counts uninformative). CP2 declared (place drive off, A driven at its CP g66 free rate; pass: rise >= 1 spike/cell/read AND >= 2x silent AND above arm c paired). Arms a g66, b g66 + set-3 normalisation off (harness), c g1. Checks PASS. Wave launched on neura-1 (commit 7937ef0, 12 jobs 8 at a time, about 2 h, cap 2 EUR). When home: `python -m a0.cp2_eval`. Then (owner): B1R at 12.4 Hz to read the CA3 core response.

**STANDING RULE (owner 2026-11-04): preflight smoke from a clean export.** Before every server launch, the 1% smoke(s) run from a clean export of exactly what ships (`git archive <commit>` plus the launcher's ship extras, unpacked into an empty temp folder), never the working tree; anything read from results/, data/ or another ignored path must fail there first. Built in: `PRE_EXTRAS="$EXTRAS" bash a0/preflight_smoke.sh $C "<d47 job args, --scale 0.01>" ...` before `job_up` in each neura-cloud/run_*.sh (done in run_cp2.sh; add to any new launcher, or run by hand). Needs 4 GB free on the PC per smoke. It already caught: CP2 targets in results/ (attempt 1 failed on the server) and a0/s10c_grid/B01.json never committed (now tracked).

**CP2 result 2026-11-04 (audits/2026-11-04_cp2_result.md):** 0.41 EUR total. 0 of 8 pass in all arms; B rise at most 0.06 vs 1.0; normalisation and inhibition are not the brake; recurrent excitation about 11x short (DERIVED). the CA3 core place response; declaration draft to come.

**RR 2026-11-04 (audits/2026-11-04_rr_relay_partialcue.md):** recall at CA1r(G): g66 5 of 8 (danger 4/4), g1 0 of 8, false recall 5-9%. Relays 7-25x short (DERIVED); readout chain non-biological, to be replaced (owner). Partial-cue completion test PROPOSED (50% of P's tuned EC inputs removed, Nakazawa 4-to-1 form; optional 75% and theta probe); awaiting owner.

**PC1 2026-11-04 (DEVIATIONS PC1):** RR accepted (limit: CA3->CA1r(G) mapping wired; relays non-biological, unchanged). PC1 declared (50% and 75% tuned-EC removal, Nakazawa 4:1; pass (1) core >= 2x non-memory median, (2) retention >= 0.60, (3) retention > non-core + 0.15; theta arm). Checks PASS. Wave launched with clean-export preflight (commit 301e09e, 8 jobs, about 60 min, cap 2 EUR). When home: `python -m a0.pc1_eval`.

**PC1 result 2026-11-04 (audits/2026-11-04_pc1_result.md):** 0.21 EUR. No completion under partial cues (g66 0/8 at 50% and 75%; core retention only +0.07 over non-core place cells); theta no effect. Model limit to record: recall = learned feedforward place response, not CA3 completion. Awaiting owner.

**A0 LIMIT (owner 2026-11-04, DEVIATIONS 'A0 LIMIT'):** recall works through a learned feedforward place response with the full cue (CP core 4-5x control; RR CA1r(G) 5/8, false 4.9%); NO CA3 pattern completion (CP2: half-core drive about 11x short; PC1: partial cues 0/8 at 50% and 75%) - the opposite of Nakazawa 2002 for intact CA3. This BLOCKS the D40 lesion suite for completion-dependent items (CA3 NMDA partial-cue test and any partial-cue recall deficit). Next: literature step (CA3 EPSPs, dendritic integration, bursts, completing models), then the smallest in-range change for the about 11x gap, with pre-build.

**Completion gap 2026-11-04 (audits/2026-11-04_completion_gap_proposal.md):** literature says the model's weights, gap and mean drive are in range; missing are bursts + synchrony. Pre-build: theta-locked bursts reach the CP2 line for danger cores only. PROPOSED: stage 0 harness burst-cue test (about 0.2 EUR), stage 1 model change (CA3 bursts + theta EC) only if stage 0 passes. Awaiting owner.

**BS0 2026-11-04 (DEVIATIONS BS0):** dendrite-hypothesis verdict recorded (gap = timing). hc-3 ec013.978 awake CA3 bursts: 2.2 spikes, ISI 3.7 ms, 32% of spikes, 0.55 bursts/s in-field (Kowalski anaesthetised 6.4; data_stats S0103-S0112); with awake bursts the pre-build needs about 8 coincident bursts, so BS0's 6-spike cue is an upper bound for the timing mechanism. BS0 built, checks PASS; wave launched (commit 73482fd, 8 jobs, about 55 min, cap 2 EUR). When home: `python -m a0.bs0_eval`. Stage 1 only if BS0 passes.

**BS0 result 2026-11-04 (audits/2026-11-04_bs0_result.md):** 0.22 EUR. 0/8 in all arms incl. the upper bound (B rise at most 0.06); synchronous half-core bursts recruit CA3i to 8-11 Hz, cutting bursts to about 2 spikes. Stage 1 NOT declared. Open: CA3i-silenced diagnostic to split excitation vs recruited inhibition, or accept the A0 limit as final. Awaiting owner.

**XD 2026-11-04 (DEVIATIONS XD):** BS0 accepted (awake 6-spike premise unsupported, recorded). Last completion diagnostic declared: 2x2 CA3i (as is / silenced in the read) x own-core W (learned / 1.0 in the read), upper-bound and CP2 steady cues, CP2 rule. Checks PASS; wave launched (commit c9acccc, 8 jobs, about 60 min, cap 2 EUR). When home: `python -m a0.xd_eval`. If W 1.0 + CA3i silenced fails: record completion as a structural A0 limit and stop the completion line (owner).

**XD result 2026-11-04 (audits/2026-11-04_xd_result.md):** 0.23 EUR. CA3i silencing did not hold at S10c (CA3i 80-228 Hz): the silenced rows are network ignition in both arms, not completion. W 1.0 + CA3i intact brings B to 0.9-1.5 (the line) without ignition. The limit is global inhibition; owner branch 1 applies: Kim and Kim 2025 selective inhibition proposal next (facts F1338-F1375 added).

**Selective inhibition 2026-11-04 (audits/2026-11-04_selective_inhibition_proposal.md):** Kim and Kim's selectivity needs sparse engrams (survivors 0.7^k at our I->E p 0.3); conflicts with our 3-5% cores. PROPOSED: (c) own-core re-potentiation on repeats (Li rule) as a diagnostic first; (b) needs a CA3 I->E plasticity literature step; (a) not recommended. Awaiting owner.

**RP 2026-11-04 (DEVIATIONS RP):** XD verdict recorded (silenced rows not scored); HARNESS RULE: silencing blocks spikes, not a voltage hold. RP declared and built (repeated plateaus + Li binary Q6b; version 9940dda3). Pre-build: core unchanged, repeats rare (1.3 plateaus per core cell), own-core W about 0.74 with normalisation (1.0 without). Wave launched (commit 1cc50c7, 8 jobs, about 55 min). When home: `python -m a0.rp_eval`. Literature agent running on CA3 I->E plasticity (for option b).

**RP result 2026-11-04 (audits/2026-11-04_rp_result.md):** 0.23 EUR. No completion (upper rise at most 0.12). Full-cue recall at CA1r(G) improved to 7/8 (false 4.3%). Completion line stops per the agreed plan unless the owner wants the norm-off arm; A0 limit to be recorded as final. Inhibitory-plasticity literature done (F1376-F1404): no evidence of sparing 3-5% assemblies (Rolotti 2022 density limit).

**NR 2026-11-04 (DEVIATIONS NR):** OWNER OVERRIDE: completion required (A0 limit is the current state, not final). RP = candidate base (not adopted). NR = RP + set-3 normalisation off (harness); pre-build own W 1.0, core total set-3 1.32-1.38x. Check passed (W max 0.967 by decay). Wave: 8 jobs, probes upper/steady/partial 50%, RR. When home: `python -m a0.nr_eval`. If short: iLTD draft (audits/2026-11-04_iltd_declaration_draft.md) for declaration; dendrites after.

**NR result 2026-11-04 (audits/2026-11-04_nr_result.md):** 0.26 EUR. No completion (upper rise at most 0.41, partial = non-core). RR 8/8 but false recall 11.6%. No runaway. Next: iLTD declaration (draft ready), awaiting the owner's go and base choice (RP norm on/off).

**IL result 2026-11-04 (audits/2026-11-04_il_result.md):** 0.41 EUR. iLTD lowers core inhibition to about 0.78 (decay restores), upper rise up to 0.55 (best unforced so far), still no completion; CA3i recruitment rises; false recall 12.8% (i) / 8.5% (ii). Next (owner): dendritic step (literature first) or a stronger iLTD variant or stop; awaiting decision.

**Predictions on record (D47 draft section 6) and outcome so far**

| ID | Prediction | P | Outcome |
|---|---|---|---|
| P1 | C1 to C6 pass first time | 0.85 | MATCHED |
| P3 | Step 2: 104 and 105 close by S8 | 0.6 | MATCHED (S7, S8) |
| P5 | Step 3a: seed 109 at or above 5.0 Hz | 0.4 | MATCHED (5.282; T1-S 110 at 5.650) |
| P7 | No runaway: CA3 days 3 and 4 within 15% of day 2, all 4 seeds | 0.8 | MATCHED (113 too: 0.449, 0.484, 0.426 Hz) |
| P8 | Gate (c) on at least 3 of 4 | 0.2 | MISSED (0 of 4) |
| P2, P4, P6, P9 | see draft | | to score in the report |
| P10 | Step 5 K_pop on 103 within 20% | 0.8 | held (step 5 waits for the new step 4) |
| Owner | Margin edge between -5 and -10% | 0.6 | MATCHED (between -7.5 and -9.5%) |
| Owner | Re-declared step 4 measurable on 101 to 103 | 0.6 | not run |

- **Declared reading that applies (D47 item 6):** P7 held with P8 failed means the runaway was set 3, and gate (c) measures something else (set-1 BTSP or the schedule). This goes to the owner, with no fix.

**Next steps, in order (owner to choose; as of 2026-11-03 the open choice is item 3's option A/B/C)**
1. (APPROVED as option A, running) Confirmation of the no-runaway result. A: 8 new seeds, about 50 min, about 0.20 EUR. B: paired with and without the switch, about 100 min, about 0.40 EUR. Build HN1 first, so the run also gives per-cell counts.
2. (DONE, step 5 DONE) Re-declare step 4 with ±0.05 (a 4.9% cut, inside the measured edge), stated as a change to a declared measurement. Then step 5 (D47 P10).
3. Write the full D47 report: score P2, P4, P6, P9 from `results/d47/evaluate3.json`; set-3 spread by day; the paired D46 columns.
4. Package flag: before any multi-day pkg_v2 run at S10c, declare a set-4 floor or rate limit for the population controller, inside the measured edge (-7.5 to -9.5% at S10c).
5. Gate (c) keeps failing with set 3 static (cue mean day 4 is 5.9 to 15.7% below day 2; ensemble/other rises to 1.9 to 2.1). By D47's declared reading this goes to the owner, with no fix.

**Open items**
- Q6b, with Li 2024 to be verified from the owner's file (RESEARCH_QUEUE Q13).
- D40 lesion suite, drafted after Q6.
- Q14: hc-3 lognormal set points. The two later report-only checks are per-cell parameter and in-degree spread, and the rate spread on a plasticity-off day.
- hc-3 sessions: download only after the owner reads the description PDF and gives a go with the size.

**Records:** DEVIATIONS (D47 and its addenda, HN1), `audits/2026-11-02_d46_step4_fail.md`, `audits/2026-11-02_ca3_disinhibition_margin_literature.md`, `audits/2026-11-02_crcns_hc3_rates.md`, TUNING_LOG, RESEARCH_QUEUE Q13, Q14.
**Branches:** `stage-a0` contains `d47`. Worktree `D:/PP/cell-place-memory-a0-d47` (branch d47) can be removed after D47 closes.
