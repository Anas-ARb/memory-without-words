"""Item 69 (audits/2026-11-20_item69_declared.md): disinhibited rest replay in CA3 on a copy, right after each night's sleep.

Flag --cortex-rest. The full circuit state is saved and restored as in a0/bs0.probe (snapshot, rng states, counts, sim time,
max 1-s rates, generic arrays) plus every synaptic weight; CA3 plasticity off; HN1 counting paused. Nothing the run learns or
tests changes; the only output is every CA3 pyramidal spike of the rest (cell, ms) per night.
State: place input and events off; noise = the circuit's sleep_noise_mv (3 mV); CA3 inhibition (CA3 interneuron -> CA3
pyramidal or CA3 interneuron) x 0.30 (P3 Eq 34, l_f(CA3) 0.3, f_I 0.301 at 3.0 mM); Poisson kicks at 0.1 Hz per CA3 pyramidal
cell (P1), a kick = v_rest to V_BURST for 2 ms; 20 s per night, run in 1 ms chunks with record on.
"""
from __future__ import annotations

import numpy as np

REST_MS, CHUNK_MS, KICK_HZ, KICK_MS, INH_SCALE = 20000.0, 1.0, 0.1, 2.0, 0.30
V_SHIFT, SYN_HZ, BLOCK = 0.0, 0.0, None              # Item 69b Rung 1 (PC only): CA3 excitability shift (mV), 0.1 Hz real synaptic input, block id; defaults leave Item 69 unchanged
STD, ABORT_FULL = False, False                       # Item 69d (PC only): short-term depression on CA3 E-E in rest; stop the rest when a 100 ms bin reaches 100% of CA3
STD_U, STD_TAU_D, STD_TAU_F = 0.2, 20.0, 1500.0      # P3 Table 1 (audits/2026-11-20_item68i_constants.md)
# Step 2B (audits/2026-12-04_step2b_design.md): spike-frequency adaptation of CA3 pyramidal cells in the rest copy only.
# Each CA3 pyramidal cell carries w (mV of drive); w decays with ADAPT_TAU (ms) and each spike adds ADAPT_B (mV).
# Applied as a shift of the cell's resting level (v_rest - w), which is the same as subtracting w from the input in
# V += dt (v_rest - V) / tau + (Ie - Ii) dt / tau. Updated once per 1 ms chunk. ADAPT_B = 0 (default): code path unchanged.
ADAPT_B, ADAPT_TAU = 0.0, 84.9                       # Ecker 2022 tau_w 84.93 ms; b translated per the design note
# Step 2B-2 (audits/2026-12-05_step2b2_design.md): CCK brake + TORO cells (a0/brake2b2.py) in the rest copy only.
# BRAKE_MODE None (default): code path unchanged; "weak", "tight" or "nostd": the brake runs beside the circuit and adds
# its inhibition to the CA3 cells' inhibitory current once per 1 ms chunk.
BRAKE_MODE = None
_BRAKE_BG = {}                                       # background-rate calibration per mode, reused across rests


def attach(r, hn1):
    from a0 import bs0 as BS
    c = r.c
    c0, c1 = c.sl["ca3"]
    i0, i1 = c.sl["ca3i"]
    inh = np.nonzero((c.pre >= i0) & (c.pre < i1) & (((c.post >= c0) & (c.post < c1)) | ((c.post >= i0) & (c.post < i1))))[0]
    ee = np.nonzero((c.pre >= c0) & (c.pre < c1) & (c.post >= c0) & (c.post < c1))[0]
    ee_pre = (c.pre[ee] - c0).astype(np.int64)
    st = {"nights": [], "spk_cell": [], "spk_ms": [], "night_of": [], "inh_n": int(len(inh))}
    sleep0 = r._sleep

    def rest(day):
        save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(),
                list(getattr(c, "eli_groups", []) or []))
        base_v = c.v_rest.copy()
        w_all = c.w.copy()
        n_syn = len(c.w)
        gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
               if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
        snap = c.snapshot()
        if hn1 is not None:
            hn1["paused"] = True
        rng = np.random.default_rng([int(r.seed), 69, int(day)] + ([] if BLOCK is None else [int(BLOCK)]))   # the kicks' own stream: no draw from the run's generators
        rest_v = base_v.copy()
        rest_v[c0:c1] += V_SHIFT
        n = c1 - c0
        n_chunks = int(round(REST_MS / CHUNK_MS))
        kick_steps = int(round(KICK_MS / CHUNK_MS))
        cells, mss = [], []
        frac_max = 0.0
        aborted_ms = None
        if STD:                                          # Tsodyks-Markram per presynaptic CA3 cell; efficacy u x / U (rested synapse = stored weight)
            sx, su = np.ones(n), np.full(n, STD_U)
            dx, du = 1.0 - np.exp(-CHUNK_MS / STD_TAU_D), 1.0 - np.exp(-CHUNK_MS / STD_TAU_F)
            w_ee = w_all[ee].copy()
        ADP = ADAPT_B > 0.0                              # Step 2B switch
        if ADP:
            wa = np.zeros(n)                             # adaptation drive per CA3 pyramidal cell (mV)
            vb = rest_v[c0:c1].copy()                    # resting level without adaptation (kicks write here as well)
            ad = float(np.exp(-CHUNK_MS / ADAPT_TAU))
        brake = None
        if BRAKE_MODE:                                   # Step 2B-2 switch
            from a0 import brake2b2 as BK
            brake = BK.Brake(n, BRAKE_MODE, seed=int(r.seed) * 1000 + int(day) * 10 + int(BLOCK or 0),
                             tau_pyr=float(c.p["tau_pyr"]), tau_i_circuit=float(c.p["tau_i"]), bg_hz=_BRAKE_BG.get(BRAKE_MODE))
            _BRAKE_BG[BRAKE_MODE] = (brake.bg_hz, brake.bg_rate_at_cal)
            inh_next = np.zeros(n)
        try:
            c.set_place(None)
            c.set_events([])
            c.w[inh] = w_all[inh] * INH_SCALE
            if V_SHIFT:
                c.v_rest[c0:c1] = rest_v[c0:c1]
            if SYN_HZ:                                   # real synaptic Poisson input (the circuit's external-drive channel, weight w_ev_in)
                c.ev_drive[c0:c1] = SYN_HZ
            p_kick = KICK_HZ * CHUNK_MS / 1000.0
            off_at = {}
            bin_act = np.zeros(n, bool)
            for t in range(n_chunks):
                for cell in off_at.pop(t, []):
                    c.v_rest[cell] = rest_v[cell]
                    if ADP:
                        vb[cell - c0] = rest_v[cell]
                new = np.flatnonzero(rng.random(n) < p_kick) + c0 if p_kick > 0 else np.zeros(0, np.int64)
                if len(new):
                    c.v_rest[new] = BS.V_BURST
                    if ADP:
                        vb[new - c0] = BS.V_BURST
                    off_at.setdefault(t + kick_steps, []).extend(new.tolist())
                if STD:
                    c.w[ee] = w_ee * (su * sx / STD_U)[ee_pre]
                if ADP:
                    c.v_rest[c0:c1] = vb - wa
                if brake is not None:
                    c.Ii[c0:c1] += inh_next                  # the brake's inhibition from the previous chunk
                out = c.run(CHUNK_MS, plastic=False, noise_mv=float(c.p["sleep_noise_mv"]), record=True)
                rec = out[1]
                if brake is not None:
                    if rec.shape[1] != n:
                        raise RuntimeError(f"Step 2B-2: record has {rec.shape[1]} columns, CA3 has {n}")
                    inh_next = brake.chunk(rec.sum(0), CHUNK_MS)
                if ADP:
                    if rec.shape[1] != n:
                        raise RuntimeError(f"Step 2B: record has {rec.shape[1]} columns, CA3 has {n}")
                    wa *= ad
                    wa += ADAPT_B * rec.sum(0)
                fired = np.flatnonzero(rec.any(0))
                if len(fired):
                    cells.append(fired.astype(np.int16))
                    mss.append(np.full(len(fired), t, np.int32))
                    bin_act[fired] = True
                if STD:
                    if len(fired):
                        sx[fired] = sx[fired] - su[fired] * sx[fired]      # release u x (Markram 1998 form), then facilitate u
                        su[fired] = su[fired] + STD_U * (1.0 - su[fired])
                    sx += (1.0 - sx) * dx
                    su += (STD_U - su) * du
                if ABORT_FULL and bin_act.all():         # Item 69d declared stop: a bin at 100% of CA3 ends this rest
                    frac_max = 1.0
                    aborted_ms = t
                    break
                if (t + 1) % 100 == 0:                   # 100 ms bins: runaway watch (line 4)
                    frac_max = max(frac_max, float(bin_act.mean()))
                    bin_act[:] = False
        finally:
            c.w[:] = w_all
            c.set_events([])
            c.set_place(None)
            c.v_rest[:] = base_v
            for k, v in gen.items():
                if isinstance(v, np.ndarray):
                    cur = getattr(c, k)
                    if isinstance(cur, np.ndarray) and cur.shape == v.shape:
                        cur[...] = v
                    else:
                        setattr(c, k, v)
                else:
                    setattr(c, k, v)
            c.restore(snap)
            c.rng.bit_generator.state = save[0]
            r.rng.bit_generator.state = save[1]
            c.counts[:] = save[2]
            r.sim_s = save[3]
            c.max1s[:] = save[4]
            if hasattr(c, "eli_groups"):
                c.eli_groups = save[5]
            if hn1 is not None:
                hn1["paused"] = False
        ce = np.concatenate(cells) if cells else np.zeros(0, np.int16)
        me = np.concatenate(mss) if mss else np.zeros(0, np.int32)
        st["spk_cell"].append(ce)
        st["spk_ms"].append(me)
        st["night_of"].append(np.full(len(ce), len(st["nights"]), np.int8))
        st["nights"].append({"day": int(day), "spikes": int(len(ce)), "rate_hz": round(len(ce) / (n * REST_MS / 1000.0), 4),
                             "max_bin_frac": round(frac_max, 4), "aborted_ms": aborted_ms,
                             **({"adapt_b": ADAPT_B, "adapt_tau": ADAPT_TAU, "adapt_w_mean_end": round(float(wa.mean()), 4),
                                 "adapt_w_max_end": round(float(wa.max()), 4)} if ADP else {}),
                             **({"brake": brake.summary()} if brake is not None else {})})

    def sleep(day):
        res = sleep0(day)
        rest(day)
        return res

    r._sleep = sleep
    r._rest69 = st
    r._rest69_fn = rest                                 # Item 69b: the PC test calls the rest directly on a loaded state
    return st


def save(r, path):
    st = getattr(r, "_rest69", None)
    if not st:
        return
    import json
    cat = lambda k, t: np.concatenate(st[k]) if st[k] else np.zeros(0, t)  # noqa: E731
    np.savez_compressed(f"{path}_rest.npz", cell=cat("spk_cell", np.int16), ms=cat("spk_ms", np.int32), night=cat("night_of", np.int8))
    with open(f"{path}_rest.json", "w", encoding="utf-8") as f:
        json.dump({"nights": st["nights"], "inh_synapses_scaled": st["inh_n"], "rest_ms": REST_MS, "kick_hz": KICK_HZ,
                   "kick_ms": KICK_MS, "inh_scale": INH_SCALE, "note": "cell = CA3-local index; ms within the night"}, f)
