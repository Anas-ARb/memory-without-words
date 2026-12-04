# -*- coding: utf8 -*-
"""The CA3 network of KaliLab/ca3net, ported for the D5 standalone check (audits/2026-10-30_d5_plan.md section 3).

Source: https://github.com/KaliLab/ca3net, commit dc0cf27b863f6b00e93be6a4f932e334dd508e29, scripts/spw_network.py
(cells, synapses, connectivity, mossy fibre drive; "authors: András Ecker, Bence Bagi, Szabolcs Káli last update:
06.2022") and scripts/stdp.py (the symmetric STDP rule; "authors: András Ecker, Eszter Vértes, last update: 11.2017").
Paper: Ecker A, Bagi B, Vértes E, Steinbach-Németh O, Karlócai MR, Papp OI, Miklós I, Hájos N, Freund TF, Gulyás AI,
Káli S (2022) eLife 11:e71850, doi 10.7554/eLife.71850, PMID 35040779.
Licence: MIT, full text in vendor/ca3net/LICENSE (copyright line as found: "Copyright (c) 2015 yaringal").

Taken verbatim (values and equations): the population sizes, connection probabilities, synaptic rise and decay
constants and their peak normalisation, delays, reversal potentials, the AdExpIF parameters of PCs and BCs, the PC and
BC equations, thresholds, resets, refractoriness and integration method, the BC to PC, PC to BC and BC to BC weights,
the sym mossy fibre weight (19.15 nS) and its 15 Hz Poisson drive, and the sym STDP rule of stdp.py (tau 62.5 ms,
Ap = Am = 4e-3 x wmax, all-to-all, additive, clipped to [0, wmax], no self links, p 0.1).

Changed for the check (DEVIATIONS.md D5, plan section 3.1):
- the STDP runs online on the network's own PC spikes (published: offline, on imposed spike trains). Its 0.62
  post-learning scale is folded in: w_init 0.062 nS, wmax 12.4 nS, Ap = Am = 0.0496 nS (algebraically the same as
  learning, then scaling). The rule's spike timing is that of stdp.py, which had no delay: the trace and weight updates
  of a presynaptic spike happen at the spike ("learn" pathway, no delay); its conductance arrives after the published
  2.2 ms PC to PC delay ("pre" pathway). A shared switch "plast" (1 learning on, 0 off) multiplies the weight changes;
  the traces always run.
- a perforant path from cpm's EC encoder (1,284 Poisson cells, rates set per window by the driver) onto the PCs: p 0.15
  (cpm p_ec_ca3), onto the PC excitatory channel (x_ampa) with ca3net's PC_E kinetics and its 2.2 ms delay, one shared
  weight w_pp (nS) chosen once on day 0.
- no SpikeGeneratorGroup cue, no state monitors, no analysis or plotting code; spike counters only (record=False).
- the published script sets np.random.seed(seed) only; here Brian2's seed() is also set, so the connectivity drawn
  in Cython code is reproducible.
"""
import numpy as np
from brian2 import (NeuronGroup, PoissonGroup, Synapses, SpikeMonitor, PopulationRateMonitor, Network, seed as b2seed,
                    ms, mV, nS, pA, Hz)

# population size
nPCs = 8000
nBCs = 150
# sparseness
connection_prob_PC = 0.1
connection_prob_BC = 0.25

# synaptic time constants:
# rise time constants
rise_PC_E = 1.3 * ms  # Guzman 2016 (only from Fig.1 H - 20-80%)
rise_PC_MF = 0.65 * ms  # Vyleta ... Jonas 2016 (20-80%)
rise_PC_I = 0.3 * ms  # Bartos 2002 (20-80%)
rise_BC_E = 1. * ms  # Lee 2014 (data from CA1)
rise_BC_I = 0.25 * ms  # Bartos 2002 (20-80%)
# decay time constants
decay_PC_E = 9.5 * ms  # Guzman 2016 ("needed for temporal summation of EPSPs")
decay_PC_MF = 5.4 * ms  # Vyleta ... Jonas 2016
decay_PC_I = 3.3 * ms  # Bartos 2002
decay_BC_E = 4.1 * ms  # Lee 2014 (data from CA1)
decay_BC_I = 1.2 * ms  # Bartos 2002
# Normalization factors (normalize the peak of the PSC curve to 1)
tp = (decay_PC_E * rise_PC_E)/(decay_PC_E - rise_PC_E) * np.log(decay_PC_E/rise_PC_E)  # time to peak
norm_PC_E = 1.0 / (np.exp(-tp/decay_PC_E) - np.exp(-tp/rise_PC_E))
tp = (decay_PC_MF * rise_PC_MF)/(decay_PC_MF - rise_PC_MF) * np.log(decay_PC_MF/rise_PC_MF)
norm_PC_MF = 1.0 / (np.exp(-tp/decay_PC_MF) - np.exp(-tp/rise_PC_MF))
tp = (decay_PC_I * rise_PC_I)/(decay_PC_I - rise_PC_I) * np.log(decay_PC_I/rise_PC_I)
norm_PC_I = 1.0 / (np.exp(-tp/decay_PC_I) - np.exp(-tp/rise_PC_I))
tp = (decay_BC_E * rise_BC_E)/(decay_BC_E - rise_BC_E) * np.log(decay_BC_E/rise_BC_E)
norm_BC_E = 1.0 / (np.exp(-tp/decay_BC_E) - np.exp(-tp/rise_BC_E))
tp = (decay_BC_I * rise_BC_I)/(decay_BC_I - rise_BC_I) * np.log(decay_BC_I/rise_BC_I)
norm_BC_I = 1.0 / (np.exp(-tp/decay_BC_I) - np.exp(-tp/rise_BC_I))
# synaptic delays:
delay_PC_E = 2.2 * ms  # Guzman 2016
delay_PC_I = 1.1 * ms  # Bartos 2002
delay_BC_E = 0.9 * ms  # Geiger 1997 (data from DG)
delay_BC_I = 0.6 * ms  # Bartos 2002
# synaptic reversal potentials
Erev_E = 0.0 * mV
Erev_I = -70.0 * mV

rate_MF = 15.0 * Hz  # mossy fiber input freq

z = 1 * nS
# AdExpIF parameters for PCs (re-optimized by Szabolcs)
g_leak_PC = 4.31475791937223 * nS
tau_mem_PC = 41.7488927175169 * ms
Cm_PC = tau_mem_PC * g_leak_PC
Vrest_PC = -75.1884554193901 * mV
Vreset_PC = -29.738747396665072 * mV
theta_PC = -24.4255910105977 * mV
tref_PC = 5.96326930945599 * ms
delta_T_PC = 4.2340696257631 * mV
spike_th_PC = theta_PC + 5 * delta_T_PC
a_PC = -0.274347065652738 * nS
b_PC = 206.841448096415 * pA
tau_w_PC = 84.9358017225512 * ms
# parameters for BCs (re-optimized by Szabolcs)
g_leak_BC = 7.51454086502288 * nS
tau_mem_BC = 15.773412296065 * ms
Cm_BC = tau_mem_BC * g_leak_BC
Vrest_BC = -74.74167987795019 * mV
Vreset_BC = -64.99190523539687 * mV
theta_BC = -57.7092044103536 * mV
tref_BC = 1.15622717832178 * ms
delta_T_BC = 4.58413312063091 * mV
spike_th_BC = theta_BC + 5 * delta_T_BC
a_BC = 3.05640210724374 * nS
b_BC = 0.916098931234532 * pA
tau_w_BC = 178.581099914024 * ms

eqs_PC = """
dvm/dt = (-g_leak_PC*(vm-Vrest_PC) + g_leak_PC*delta_T_PC*exp((vm- theta_PC)/delta_T_PC) - w - ((g_ampa+g_ampaMF)*z*(vm-Erev_E) + g_gaba*z*(vm-Erev_I)))/Cm_PC : volt (unless refractory)
dw/dt = (a_PC*(vm-Vrest_PC) - w) / tau_w_PC : amp
dg_ampa/dt = (x_ampa - g_ampa) / rise_PC_E : 1
dx_ampa/dt = -x_ampa / decay_PC_E : 1
dg_ampaMF/dt = (x_ampaMF - g_ampaMF) / rise_PC_MF : 1
dx_ampaMF/dt = -x_ampaMF / decay_PC_MF : 1
dg_gaba/dt = (x_gaba - g_gaba) / rise_PC_I : 1
dx_gaba/dt = -x_gaba/decay_PC_I : 1
"""

eqs_BC = """
dvm/dt = (-g_leak_BC*(vm-Vrest_BC) + g_leak_BC*delta_T_BC*exp((vm- theta_BC)/delta_T_BC) - w - (g_ampa*z*(vm-Erev_E) + g_gaba*z*(vm-Erev_I)))/Cm_BC : volt (unless refractory)
dw/dt = (a_BC*(vm-Vrest_BC) - w) / tau_w_BC : amp
dg_ampa/dt = (x_ampa - g_ampa) / rise_BC_E : 1
dx_ampa/dt = -x_ampa/decay_BC_E : 1
dg_gaba/dt = (x_gaba - g_gaba) / rise_BC_I : 1
dx_gaba/dt = -x_gaba/decay_BC_I : 1
"""

# synaptic weights (spw_network.py run_simulation, see `/optimization/optimize_network.py`), nS
w_PC_I = 0.65
w_BC_E = 0.85
w_BC_I = 5.
w_PC_MF = 19.15  # sym

# sym STDP (stdp.py __main__), with the 0.62 scale folded in (plan section 3.1)
SCALE_SYM = 0.62
taup = taum = 62.5 * ms
WMAX = 20.0 * SCALE_SYM  # nS (published wmax 2e-8 S)
W_INIT = 0.1 * SCALE_SYM  # nS (published w_init 1e-10 S)
Ap = Am = 4e-3 * WMAX  # nS ("Ap *= wmax; Am *= wmax")

# perforant path (plan section 3.1; cpm p_ec_ca3)
P_PP = 0.15

NS = {k: v for k, v in dict(globals()).items()
      if not k.startswith("_") and (isinstance(v, (float, int, np.floating)) or hasattr(v, "dim"))}
NS.update(wmax=WMAX)

STDP_MODEL = """
w_exc : 1
dA_presyn/dt = -A_presyn/taup : 1 (event-driven)
dA_postsyn/dt = -A_postsyn/taum : 1 (event-driven)
plast : 1 (shared)
"""
STDP_ON_PRE = {"pre": "x_ampa_post += norm_PC_E*w_exc",
               "learn": "A_presyn += Ap\nw_exc = clip(w_exc + plast*A_postsyn, 0, wmax)"}
STDP_ON_POST = "A_postsyn += Am\nw_exc = clip(w_exc + plast*A_presyn, 0, wmax)"


def build(n_ec: int, circuit_seed: int, wmx=None, w_pp: float = 0.0):
    """Build the network. wmx: None (naive: p 0.1, no self links, w_init) or (row, col, data in nS) for arm C.
    Returns a dict of the Brian2 objects and the Network."""
    np.random.seed(circuit_seed)
    b2seed(circuit_seed)
    ns = dict(NS)
    PCs = NeuronGroup(nPCs, model=eqs_PC, threshold="vm>spike_th_PC", reset="vm=Vreset_PC; w+=b_PC",
                      refractory=tref_PC, method="exponential_euler", namespace=ns, name="PCs")
    PCs.vm = Vrest_PC; PCs.g_ampa = 0.0; PCs.g_ampaMF = 0.0; PCs.g_gaba = 0.0
    BCs = NeuronGroup(nBCs, model=eqs_BC, threshold="vm>spike_th_BC", reset="vm=Vreset_BC; w+=b_BC",
                      refractory=tref_BC, method="exponential_euler", namespace=ns, name="BCs")
    BCs.vm = Vrest_BC; BCs.g_ampa = 0.0; BCs.g_gaba = 0.0

    MF = PoissonGroup(nPCs, rate_MF, name="MF")
    C_PC_MF = Synapses(MF, PCs, on_pre="x_ampaMF+=norm_PC_MF*w_PC_MF", namespace=ns, name="C_PC_MF")
    C_PC_MF.connect(j="i")

    EC = PoissonGroup(n_ec, 0.5 * Hz, name="EC")
    C_PC_EC = Synapses(EC, PCs, "w_pp : 1 (shared)", on_pre="x_ampa_post+=norm_PC_E*w_pp", delay=delay_PC_E,
                       namespace=ns, name="C_PC_EC")
    C_PC_EC.connect(p=P_PP)
    C_PC_EC.w_pp = w_pp

    C_PC_E = Synapses(PCs, PCs, STDP_MODEL, on_pre=STDP_ON_PRE, on_post=STDP_ON_POST, delay={"pre": delay_PC_E},
                      namespace=ns, name="C_PC_E")
    if wmx is None:
        C_PC_E.connect(condition="i!=j", p=connection_prob_PC)
        C_PC_E.w_exc = W_INIT
    else:
        row, col, data = wmx
        C_PC_E.connect(i=np.asarray(row), j=np.asarray(col))
        C_PC_E.w_exc = np.asarray(data, float)
    C_PC_E.plast = 0.0

    C_PC_I = Synapses(BCs, PCs, on_pre="x_gaba+=norm_PC_I*w_PC_I", delay=delay_PC_I, namespace=ns, name="C_PC_I")
    C_PC_I.connect(p=connection_prob_BC)
    C_BC_E = Synapses(PCs, BCs, on_pre="x_ampa+=norm_BC_E*w_BC_E", delay=delay_BC_E, namespace=ns, name="C_BC_E")
    C_BC_E.connect(p=connection_prob_PC)
    C_BC_I = Synapses(BCs, BCs, on_pre="x_gaba+=norm_BC_I*w_BC_I", delay=delay_BC_I, namespace=ns, name="C_BC_I")
    C_BC_I.connect(p=connection_prob_BC)

    SM_PC = SpikeMonitor(PCs, record=False, name="SM_PC")
    SM_BC = SpikeMonitor(BCs, record=False, name="SM_BC")
    RM_PC = PopulationRateMonitor(PCs, name="RM_PC")       # active during sleep only (bursts, reported)
    RM_PC.active = False
    objs = dict(PCs=PCs, BCs=BCs, MF=MF, EC=EC, C_PC_MF=C_PC_MF, C_PC_EC=C_PC_EC, C_PC_E=C_PC_E, C_PC_I=C_PC_I,
                C_BC_E=C_BC_E, C_BC_I=C_BC_I, SM_PC=SM_PC, SM_BC=SM_BC, RM_PC=RM_PC)
    objs["net"] = Network(*objs.values())
    return objs
