"""D16 (DEVIATIONS.md D16): on D14, the EC interneurons inhibit the deep-layer cells (EC5) only.

D16Circuit subclasses D14's RouteCircuit and edits no file. With params "eci_to_event" false (params_d16), the ECi
to event-cell synapses are not kept: D14's constructor makes their draw from default_rng([seed, 14]) in its declared
place and this subclass then drops exactly those synapses, so every other route synapse and every new cell's initial V
(drawn after all connections) stay bit identical to D14. ECi keeps every input and its output onto EC5. No value is
added or changed. With "eci_to_event" absent or true, D16Circuit is RouteCircuit exactly.
"""
from __future__ import annotations

import numpy as np

from cpm.circuit_route import RouteCircuit


class D16Circuit(RouteCircuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        self.d16 = bool(self.route and not self.p.get("eci_to_event", True))
        self.n_dropped = 0
        if not self.d16:
            return
        e0, e1 = self.sl["eci"]
        v0, v1 = self.sl["ev"]
        drop = (self.pre >= e0) & (self.pre < e1) & (self.post >= v0) & (self.post < v1)
        keep = ~drop
        self.n_dropped = int(drop.sum())
        for k in ("pre", "post", "w", "plastic", "kind", "w0", "wcap", "enabled", "is_route", "inh4"):
            setattr(self, k, getattr(self, k)[keep])
        N = self.N
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(self.pre, minlength=N))]).astype(np.int64)
        P = np.nonzero(self.plastic > 0)[0]
        o2 = np.argsort(self.post[P], kind="stable")
        self.pl_idx = P[o2].astype(np.int64)
        self.pl_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[P], minlength=N))]).astype(np.int64)
        c0, c1 = self.sl["ca3"]
        self.dg_ca3 = np.nonzero((self.pre >= self.sl["dg"][0]) & (self.pre < self.sl["dg"][1]) &
                                 (self.post >= c0) & (self.post < c1))[0]
        self.rec_ca3 = np.nonzero(self.plastic == 3)[0]
        idx4 = np.nonzero(self.inh4)[0]
        o4 = np.argsort(self.post[idx4], kind="stable")
        self.i4_idx = idx4[o4].astype(np.int64)
        self.i4_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[idx4], minlength=N))]).astype(np.int64)
        self.n_route_synapses = int(self.is_route.sum())
