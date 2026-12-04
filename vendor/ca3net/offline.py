# -*- coding: utf8 -*-
"""ca3net's published offline weight matrix (sym, place cell ratio 0.5, linear track), regenerated with its own
procedure, for arm C of the D5 standalone check (audits/2026-10-30_d5_plan.md section 3.1).

Source: https://github.com/KaliLab/ca3net, commit dc0cf27b863f6b00e93be6a4f932e334dd508e29:
- scripts/poisson_proc.py (constants, hom_poisson, get_tuning_curve_linear, evaluate_lambda_t, inhom_poisson;
  "authors: András Ecker, Eszter Vértes, Szabolcs Káli last update: 10.2018"),
- scripts/generate_spike_train.py (generate_spike_train, ordered=True, linear=True, seed 1234, 405 s; same authors),
- scripts/helper.py (refractoriness, 5 ms; "author: András Ecker, last update: 06.2022"),
- scripts/stdp.py (learning, sym mode, seed 12345, cpp_standalone, 400 s, then x 0.62; "authors: András Ecker,
  Eszter Vértes, last update: 11.2017").
Paper: Ecker et al. (2022) eLife 11:e71850, doi 10.7554/eLife.71850, PMID 35040779. Licence: MIT, see
vendor/ca3net/LICENSE (copyright line as found: "Copyright (c) 2015 yaringal").

The numerical procedure is unchanged. Changed: no tqdm progress bar, no plots, no place-field pickle; the spike trains
stay in memory instead of an npz round trip (load_spike_trains' concatenation is done in one call, same arrays); the
learned matrix is saved as (row, col, data in nS) of the existing synapses instead of a dense 8,000 x 8,000 matrix
converted to scipy COO (same entries: COO drops exact zeros, and so does this file); Brian2's seed(12345) is set next
to the published np.random.seed(12345), because in cpp_standalone the connectivity is drawn by the generated code,
which np.random.seed does not reach; the published sort kind "mergsort" (sic) is written "mergesort" (the sorted
values are unique, so the result does not depend on the sort algorithm). The authors' own learned matrices are not in their repository, so this
regeneration cannot be byte-identical to theirs.

Run as its own process (cpp_standalone cannot share a process with the runtime-mode check):
    python -m vendor.ca3net.offline --out results/d5/wmx_sym_0.5_linear.npz --build-dir build/d5_stdp_standalone
"""
import argparse
import random as pyrandom
import time
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------- poisson_proc.py
f_theta = 7.0  # theta osc. freq. [Hz]
v_mice = 32.43567842  # [cm/s]
l_route = 300.0  # circumference [cm]
l_place_field = 30.0  # [cm]
r = l_route / (2*np.pi)  # [cm]
phi_PF_rad = l_place_field / r  # [rad]
t_route = l_route / v_mice  # [s]
w_mice = 2*np.pi / t_route  # angular velocity
s = 47.0  # phase-locking (param of circular Gaussian)
std = 0.146  # std (param of Gaussian, defined in [0,2*np.pi])


def _generate_exp_rand_numbers(lambda_, n_rnds, seed):
    np.random.seed(seed)
    return -1.0 / lambda_ * np.log(np.random.rand(n_rnds))


def hom_poisson(lambda_, n_rnds, t_max, seed):
    rnd_isis = _generate_exp_rand_numbers(lambda_, n_rnds, seed)
    poisson_proc = np.cumsum(rnd_isis)
    assert poisson_proc[-1] > t_max, "Spike train is too short, consider increasing `n_rnds`!"
    return poisson_proc[np.where(poisson_proc <= t_max)]


def get_tuning_curve_linear(spatial_points, phi_start):
    mid_PF = phi_start + phi_PF_rad/2.0
    tau = np.exp(-np.power(spatial_points-mid_PF, 2)/(2*std**2))
    return tau


def evaluate_lambda_t(t, phi_start, linear, phase0):
    x = np.mod(w_mice * t, 2*np.pi)  # positions of the mice [rad]
    assert linear
    tau_x = get_tuning_curve_linear(x, phi_start)
    # theta modulation of firing rate + phase precession
    phase = phase0 + 2*np.pi * f_theta * t
    phase_shift = -np.pi / phi_PF_rad * (x - phi_start)
    theta_mod = np.cos(phase - phase_shift)
    lambda_t = tau_x * theta_mod
    lambda_t[np.where(lambda_t < 0.0)] = 0.0
    return lambda_t


def inhom_poisson(lambda_, t_max, phi_start, linear, seed, phase0=0.0):
    poisson_proc = hom_poisson(lambda_, 10000, t_max, seed)  # hard coded 10000 works with 20Hz rate and 405sec
    lambda_t = evaluate_lambda_t(poisson_proc, phi_start, linear, phase0)
    np.random.seed(seed)
    inhom_poisson_proc = poisson_proc[np.where(lambda_t >= np.random.rand(poisson_proc.shape[0]))]
    return inhom_poisson_proc


# ---------------------------------------------------------------- generate_spike_train.py
outfield_rate = 0.1  # avg. firing rate outside place field [Hz]
infield_rate = 20.0  # avg. in-field firing rate [Hz]
t_max = 405.0  # [s]


def generate_spike_train(n_neurons, place_cell_ratio, linear, ordered=True, seed=1234):
    assert n_neurons >= 1000, "The assumptions made during the setup hold only for a reasonably big group of neurons"
    assert ordered and linear, "only the published sym/linear/ordered case is ported"
    neuronIDs = np.arange(0, n_neurons)
    np.random.seed(seed)
    p_uniform = 1./n_neurons
    tmp = (1 - 2*2*100*p_uniform)/(n_neurons-200)
    p = np.concatenate([2*p_uniform*np.ones(100), tmp*np.ones(n_neurons-2*100), 2*p_uniform*np.ones(100)])
    place_cells = np.sort(np.random.choice(neuronIDs, int(n_neurons*place_cell_ratio), p=p, replace=False),
                          kind="mergesort")
    phi_starts = np.sort(np.random.rand(n_neurons), kind="mergesort")[place_cells] * 2*np.pi
    phi_starts -= 0.1*np.pi  # shift half a PF against boundary effects
    place_fields = {neuron_id: phi_starts[i] for i, neuron_id in enumerate(place_cells)}
    spike_trains = []
    for neuron_id in range(0, n_neurons):
        if neuron_id in place_fields:
            spike_train = inhom_poisson(infield_rate, t_max, place_fields[neuron_id], linear, seed)
        else:
            spike_train = hom_poisson(outfield_rate, 100, t_max, seed)
        spike_trains.append(spike_train)
        seed += 1
    return spike_trains


# ---------------------------------------------------------------- helper.py
def refractoriness(spike_trains, ref_per=5e-3):
    spike_trains_updated = []; count = 0
    for single_spike_train in spike_trains:
        tmp = np.diff(single_spike_train)  # calculate ISIs
        idx = np.where(tmp < ref_per)[0] + 1
        if idx.size:
            count += idx.size
            single_spike_train_updated = np.delete(single_spike_train, idx).tolist()
        else:
            single_spike_train_updated = single_spike_train
        spike_trains_updated.append(single_spike_train_updated)
    print("%i spikes deleted becuse of too short refractory period" % count)
    return spike_trains_updated


def to_generator_arrays(spike_trains):
    """helper.load_spike_trains without the npz round trip: neuron ids and times in the same order."""
    ids = np.concatenate([i * np.ones(len(st)) for i, st in enumerate(spike_trains)])
    times = np.concatenate([np.asarray(st, float) for st in spike_trains])
    return ids, times


# ---------------------------------------------------------------- stdp.py
connection_prob_PC = 0.1
nPCs = 8000


def learning(spiking_neurons, spike_times, taup, taum, Ap, Am, wmax, w_init):
    from brian2 import SpikeGeneratorGroup, Synapses, run, second, seed as b2seed
    np.random.seed(12345)
    pyrandom.seed(12345)
    b2seed(12345)
    PC = SpikeGeneratorGroup(nPCs, spiking_neurons, spike_times*second)
    STDP = Synapses(PC, PC,
            """
            w : 1
            dA_presyn/dt = -A_presyn/taup : 1 (event-driven)
            dA_postsyn/dt = -A_postsyn/taum : 1 (event-driven)
            """,
            on_pre="""
            A_presyn += Ap
            w = clip(w + A_postsyn, 0, wmax)
            """,
            on_post="""
            A_postsyn += Am
            w = clip(w + A_presyn, 0, wmax)
            """,
            namespace=dict(taup=taup, taum=taum, Ap=Ap, Am=Am, wmax=wmax))
    STDP.connect(condition="i!=j", p=connection_prob_PC)
    STDP.w = w_init
    run(400*second, report="text")
    return np.asarray(STDP.i[:]), np.asarray(STDP.j[:]), np.asarray(STDP.w[:]) * 1e9  # *1e9 nS conversion


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--build-dir", required=True)
    a = ap.parse_args()
    from brian2 import set_device, ms
    set_device("cpp_standalone", directory=a.build_dir)  # speed up the simulation with generated C++ code
    t0 = time.perf_counter()
    place_cell_ratio = 0.5
    spike_trains = generate_spike_train(8000, place_cell_ratio, linear=True, ordered=True)
    spike_trains = refractoriness(spike_trains)
    ids, times = to_generator_arrays(spike_trains)
    print("spike trains: %d spikes, %.1f s" % (len(times), time.perf_counter() - t0), flush=True)
    taup = taum = 62.5 * ms
    Ap = Am = 4e-3
    wmax = 2e-8  # S
    scale_factor = 0.62
    w_init = 1e-10  # S
    Ap *= wmax; Am *= wmax  # needed to reproduce Brian1 results
    row, col, w = learning(ids, times, taup, taum, Ap, Am, wmax, w_init)
    w = w * scale_factor  # quick and dirty additional scaling! (published)
    keep = w != 0.0
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez(out, row=row[keep].astype(np.int32), col=col[keep].astype(np.int32), data=w[keep])
    print("saved %s: %d synapses, mean %.4f nS, max %.4f nS, %.0f s" % (out, keep.sum(), w[keep].mean(),
                                                                      w[keep].max(), time.perf_counter() - t0))


if __name__ == "__main__":
    main()
