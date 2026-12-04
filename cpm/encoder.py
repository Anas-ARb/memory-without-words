"""Place input encoder (TESTS_DECLARED.md 1.3), the same code for synthetic and real places. A place's input pattern is
built from its features only, as a fixed number of active input cells (standing for entorhinal input):

  kind:       KIND_CELLS cells of the place's kind block (one block per kind)
  position:   the POS_CELLS cells nearest the place on a grid of GRID_M spacing over the world's extent
  neighbours: OWN_CELLS cells of the place's own id block, plus NB_PER cells of the id block of each of its first
              NB_MAX neighbours (by id): two neighbouring places share some of each other's id cells

Every place has exactly ACTIVE = 12 + 40 + 4 + 2 x 2 = 60 active cells (at MAX_HZ; the rest at REST_HZ), so every
place has the same sparsity and the same total input, and overlap = shared active cells / 60 (cosine, up to the rest
rate). A place with fewer neighbours fills the missing neighbour cells from its own id block.
"""
from __future__ import annotations

import numpy as np

KIND_CELLS = 12
GRID_M = 20.0
POS_CELLS = 40
OWN_CELLS = 4
NB_PER = 2
NB_MAX = 2
ACTIVE = KIND_CELLS + POS_CELLS + OWN_CELLS + NB_PER * NB_MAX
ID_CELLS = OWN_CELLS + NB_PER * NB_MAX        # id block size per place (room for the fill)
MAX_HZ, REST_HZ = 40.0, 0.5


class Encoder:
    def __init__(self, kinds, n_places: int, extent_m: float = 600.0):
        self.kinds = list(kinds)
        self.n_places = n_places
        n_side = int(round(extent_m / GRID_M))
        g = (np.arange(n_side) + 0.5) * GRID_M
        self.grid = np.array([(x, y) for x in g for y in g])
        self.n_kind = KIND_CELLS * len(self.kinds)
        self.n_pos = len(self.grid)
        self.n_id = ID_CELLS * n_places
        self.n = self.n_kind + self.n_pos + self.n_id

    def active(self, kind: str, xy, pid: int, neighbours) -> np.ndarray:
        """Indices of the place's active input cells."""
        out = []
        if kind in self.kinds:
            k = self.kinds.index(kind)
            out += list(range(k * KIND_CELLS, (k + 1) * KIND_CELLS))
        else:                                   # an unknown kind uses no kind block: its cells go to position
            pass
        d2 = ((self.grid - np.asarray(xy, float)) ** 2).sum(1)
        n_pos = POS_CELLS + (0 if kind in self.kinds else KIND_CELLS)
        order = np.lexsort((np.arange(len(d2)), d2))           # nearest first, ties by index
        out += list(self.n_kind + order[:n_pos])
        o = self.n_kind + self.n_pos
        own = o + pid * ID_CELLS
        nbs = sorted(int(q) for q in neighbours if int(q) != pid)[:NB_MAX]
        out += list(range(own, own + OWN_CELLS + NB_PER * (NB_MAX - len(nbs))))
        for q in nbs:
            out += list(range(o + q * ID_CELLS, o + q * ID_CELLS + NB_PER))
        a = np.array(sorted(set(out)))
        assert len(a) == ACTIVE, (len(a), kind, pid)
        return a

    def rates(self, kind: str, xy, pid: int, neighbours) -> np.ndarray:
        r = np.full(self.n, REST_HZ)
        r[self.active(kind, xy, pid, neighbours)] = MAX_HZ
        return r

    def for_places(self, places) -> np.ndarray:
        return np.stack([self.rates(p.kind, p.xy, p.pid, p.neighbours) for p in places])


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def overlaps(patterns: np.ndarray) -> np.ndarray:
    u = patterns / (np.linalg.norm(patterns, axis=1, keepdims=True) + 1e-12)
    return u @ u.T
