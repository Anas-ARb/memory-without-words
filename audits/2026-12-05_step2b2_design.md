# Step 2B-2 design (draft for the owner and reviewer): a CCK "brake" with TORO cells, after Musset and Fukai 2026, to start AND end rest replay events. Design note only; nothing built, nothing run

Why: Step 2B (audits/2026-12-05_step2b_report.md) showed adaptation alone does not bound rest replay. Musset and Fukai 2026 (facts F1874 to F1882; PDF supplied by the owner) give a CA3 model of the same size as ours (8,000 pyramidal cells) in which replay events start when TORO cells release pyramidal cells from CCK basket-cell inhibition, and END because short-term depression at TORO-to-CCKBC synapses lets CCKBC activity come back. Their pyramidal cells carry Ecker's adaptation as well: adaptation is part of their model but not what ends events.

## Brain-way lines
1. Region: CA3, two interneuron types: CCK basket cells (perisomatic, CB1-expressing) and theta-OFF ripple-ON (TORO) cells (Szabo 2022: about 0.5% of CA3 cells).
2. Separate module: yes, a switch (default OFF) that adds the two populations and their synapses. Off = the model as now (bit identity checked).
3. If missing: no active start/stop of replay events (Item 69 and Step 2B: silence or runaway).
4. Not 100%: events start and end stochastically; which memory replays is measured.
5. Connections, not scripts: events come from TORO being driven by pyramidal activity and its synapses tiring; nothing is scheduled.

## What would be built (from the paper's Tables 1, 3, 4)
- Populations: CCKBC 160, TORO 50 (our CA3: 8,000 pyramidal cells; existing CA3 interneurons stay as the PV-like group, 100 now vs their 150 PVBC).
- Connections (pconn; weight in nS in their model): PC to CCKBC 0.10, 0.7; PC to TORO 0.25, 3.93; CCKBC to PC 0.20, 1.74; CCKBC to PVBC 0.20, 2.3; CCKBC to CCKBC 0.05, 0.54; TORO to PC 0.05, 0.27; TORO to CCKBC 0.20, 9.86 (with STD); PVBC to CCKBC 0.25, 6.98; GC (dentate) to CCKBC 15.32.
- STD at TORO to CCKBC (Tsodyks-Markram, depression only): x(n+1) = 1 + (x(n) - x(n) U - 1) exp(-dt / tau_rec), w_eff = w U x(n+1); U 0.09, tau_rec 700 ms ("weak control").
- Translation (MODEL-ASSUMPTION, the hard part): their cells are conductance-based AdEx in NEST; ours are current-based LIF with weights as current kicks (PSP about 0.162 w). Each weight must be converted to our units by matching the unitary PSP size and the target firing rates of their Table 2 (CCKBC about 20 Hz at rest outside events; TORO about 0.1 Hz outside, about 200 Hz in events). This needs a calibration step, declared, before any test of replay.

## Test plan (to be declared after approval)
1. Build behind the switch; off-path bit identity (1% gate) on the server.
2. Calibration (rest copy only, fast noise): match CCKBC and TORO rates to the paper's targets with the event drive off.
3. Rest test as Step 2B (same seeds and read-outs): B0 control (switch off) and the brake on; lines B1 (bounded), B2 (events), B3 (replay of bite and danger in bounded bins), with N and M as before.
Estimate: build and calibration about half a day of work; runs about 0.3 to 0.6 EUR on the current cloud (or free of per-run cost on the dedicated server once approved).

## Alternative of similar size (option a, selective inhibition, Kim and Kim 2025)
Make the CA3 pyramidal to CA3 interneuron synapses plastic (potentiation-only STDP from a uniform start), so interneurons bind to the memory they fire with and hold back competing memories. Smaller build, targets PRECISION (the day-10 erosion), not replay. CAVEAT (code check 5 Dec): the released code uses a different kernel from the paper (Gaussian, sigma 40 ms, step 1, window 60 ms vs exponential 62.5 ms, 0.2 nS) and contains no mechanism that spares the own engram; the selectivity claim is weakly sourced.

## Decision needed (owner / reviewer)
Which first: (1) the CCK brake for replay (targets the recall bar through replay to the gap filler), or (2) selective inhibition for precision, or both in sequence.
