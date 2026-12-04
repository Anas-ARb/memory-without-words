"""S10c (DEVIATIONS.md D23, D24, D24a): the D21 circuit at a size read from the parameter file.

S10cCircuit subclasses D21Circuit and edits no frozen file. The population sizes of the frozen modules are module
constants (cpm.circuit.POP and EV_ENS, cpm.circuit_route.REG and N_ECI); this class sets them from the parameter fields
n_ca3, n_ca3i, ev_ens, reg and n_eci for the duration of its own construction and restores them afterwards. The
connection draw is D22's chunked _connect (the same uniform stream in row chunks, the same synapse list). One wiring
value differs from D21 by name: CA1r to CA1i uses p_ca1r_ca1i (D24 item 3) where D14 reused p_ca1_ca1i; it is set
on the parameter copy after the base circuit is built and before the route is drawn, and restored. With the size
fields at D16 sizes and p_ca1r_ca1i equal to p_ca1_ca1i, S10cCircuit is D21Circuit exactly (D24 item 7 build check).
"""
from __future__ import annotations

import numpy as np

from cpm import circuit as C
from cpm import circuit_route as CR
from cpm.circuit_d21 import D21Circuit

CHUNK_ROWS = 500
SIZE_KEYS = ("n_ca3", "n_ca3i", "ev_ens", "reg", "n_eci")


class S10cCircuit(D21Circuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        saved = (dict(C.POP), C.EV_ENS, CR.REG, CR.N_ECI)
        C.POP["ca3"], C.POP["ca3i"] = int(params["n_ca3"]), int(params["n_ca3i"])
        if "n_dg" in params:                               # D1 (owner queue 2026-11-08 Item 16, audits/2026-11-08_item15_dg_design.md): DG size; absent in every other run
            C.POP["dg"], C.POP["dgi"] = int(params["n_dg"]), int(params["n_dgi"])
        C.EV_ENS, CR.REG, CR.N_ECI = int(params["ev_ens"]), int(params["reg"]), int(params["n_eci"])
        try:
            super().__init__(n_ec, n_groups, params, seed)
        finally:
            C.POP.clear()
            C.POP.update(saved[0])
            C.EV_ENS, CR.REG, CR.N_ECI = saved[1], saved[2], saved[3]
        if "p_ca1r_ca1i" in params:
            self.p["p_ca1_ca1i"] = params["p_ca1_ca1i"]
        self.sizes = {k: int(params[k]) for k in SIZE_KEYS}
        self.n_cells = int(self.N - (self.sl["ec"][1] - self.sl["ec"][0]))

    def _build(self):
        super()._build()
        if "p_ca1r_ca1i" in self.p:                       # D24 item 3: CA1r to CA1i, drawn in the route section
            self.p["p_ca1_ca1i"] = self.p["p_ca1r_ca1i"]

    def _connect(self, pre, post, prob, w, plastic=0, kind=0):
        a0, a1 = self.sl[pre]
        b0, b1 = self.sl[post]
        n_pre, n_post = a1 - a0, b1 - b0
        I, J = [], []
        for r0 in range(0, n_pre, CHUNK_ROWS):
            r1 = min(r0 + CHUNK_ROWS, n_pre)
            m = self.rng.random((r1 - r0, n_post)) < prob
            if pre == post:
                k = np.arange(r0, r1)
                m[k - r0, k] = False
            i, j = np.nonzero(m)
            I.append(i + r0)
            J.append(j)
        i = np.concatenate(I) if I else np.zeros(0, np.int64)
        j = np.concatenate(J) if J else np.zeros(0, np.int64)
        return i + a0, j + b0, np.full(len(i), w), np.full(len(i), plastic, np.int8), np.full(len(i), kind, np.int8)
