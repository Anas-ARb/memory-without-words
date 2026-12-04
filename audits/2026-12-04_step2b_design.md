# Step 2B design (owner 4 Dec "go ahead"; reviewer: 2B first): spike-frequency adaptation in CA3 pyramidal cells during REST only, to test whether rest replay becomes bounded events instead of all-or-none runaway. Design note; NOT a declaration (that comes next, before any run)

Sources: audits/research/2026-12-04_adaptation_selective_inhibition.md; Item 69 to 69d reports (rest replay: nothing or runaway); audits/2026-12-04_research_plan.md (Step 2B).

## Brain-way lines
1. Region: CA3 pyramidal cells (intrinsic spike-frequency adaptation, the mAHP / sAHP family of currents).
2. Separate module: yes, a switch (default OFF) that adds one adaptation current per CA3 pyramidal cell in the rest copy only. With it off, the code path and results are unchanged (checked: 1% bit identity against 47b on the server).
3. If missing: rest gives what Item 69 found (silence or runaway).
4. Not 100%: adaptation lowers excitability after firing; whether events stay bounded and which memories replay is measured, not forced.
5. Connections, not scripts: no event is scheduled; events must start from the circuit's own activity and stop by its own adaptation.

## Mechanism (re-implemented from the AdEx equations; Ecker et al. 2022; textbook form, Gerstner et al., Neuronal Dynamics Ch 6.1)
- Each CA3 pyramidal cell gets w (in the same mV-drive units as our input currents Ie, Ii). Every step: V += dt (v_rest - V) / tau + (Ie - Ii - w) dt / tau (+ noise, unchanged); w decays by exp(-dt / tau_w); on a spike w += b_a.
- The voltage-coupling term (Ecker a = -0.27 nS, small) is left out: MODEL-ASSUMPTION, stated.

## Constants check (reused constants rule): translating Ecker's fitted pyramidal cell to ours
- Ecker: b / g_leak = 206.84 pA / 4.315 nS = 47.9 mV per spike; their rest-to-threshold gap = theta - V_rest = -24.43 - (-75.19) = 50.8 mV; so one spike adds 47.9 / 50.8 = 0.94 of the gap. tau_w = 84.9 ms; their tau_m = 41.7 ms.
- Ours: gap = v_th - v_rest = -50 - (-65) = 15 mV; tau_m = 20 ms. Same fraction of the gap: b_ref = 0.94 x 15 = 14.1 mV of drive per spike. tau_w kept at 84.9 ms (absolute time, because replay events last about 50 to 150 ms).
- Expected size (arithmetic, before the build): one spike's w decays over 84.9 ms; its peak effect on V through tau_m 20 ms is about b_ref x (1 - exp(-t/tau_m)) at short t, i.e. a few mV within 10 to 20 ms; steady firing at r Hz holds a mean w of about b_ref x tau_w x r = 14.1 x 0.0849 x r mV, i.e. 12 mV at 10 Hz (close to the whole gap: strong). Because no CA3 measurement could be read, the strength is a MODEL-ASSUMPTION and the test uses a ladder: b_a = 0 (control), 0.25, 0.5, 1.0 x b_ref (0, 3.5, 7.0, 14.1 mV).

## Test (to be declared)
- States: rebuild the working-design day-5 states on the server with the fast noise (as Item 69r rebuilt them on the server), seeds w1170 s117 and s119 (the Item 69 seeds), then run the existing rest harness (a0/rest69_rung1.py, Item 69b/69d rungs) on each state at each b_a. Same noise in all arms (fast noise).
- Read-outs (as in Item 69d): per rest block, runaway (any 100 ms bin with all cells active, i.e. a 100% bin), bins above 10% active, of them 10% to 30% (bounded events), replay bins per memory (bite, danger).
- Lines to declare (draft): B1 bounded: at some b_a > 0, no runaway block on both seeds; B2 events: at that b_a, at least N bounded event bins per seed; B3 replay: at that b_a, bounded bins replay stored cores (bite and danger) at least M times; B0 control: b_a = 0 reproduces the Item 69 pattern (runaway or silence). N and M fixed from Item 69d's numbers before any run.
- Read-only on the lived days: adaptation is ON only in the rest copy, so days 1 to 5 are unchanged.

## Cost (estimate; finalised in the declaration)
Two 5-day fast-noise state builds (about 30 min, in parallel) + 8 rest runs (2 seeds x 4 strengths; Item 69d rest runs took 22 to 28 min on the PC; on the server in parallel about 25 to 35 min) + boot = about 1.1 to 1.3 h x 0.2452 = 0.27 to 0.32 EUR. Cap 0.45. Fits the 0.60 EUR left before the hard stop.

## Open before the declaration
- Read a0/rest69.py and a0/rest69_rung1.py in full: which kernel the rest copy uses (lean, so zig-capable?), and where w can be added without touching the waking path.
- Fix N and M from Item 69d's numbers.
