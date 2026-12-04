"""Stage A synthetic lived world (TESTS_DECLARED.md section 1.1). Fixed rules, one seed per world; every random draw
comes from the seeded generator. Output: places (features for the encoder), the neighbour graph, the lived log of
moments (lived time, place, dwell, events) and the designed test items.

Lived time is in seconds from day 1 at 00:00. Every rule and probability is a constant in this file.

Layout and overlaps: 24 places on a 600 m square. 6 similar pairs (same kind, linked, sharing a neighbour) and a graded
set of 4 places around a reference road get their distance set by search so that the encoder's input overlap is the
declared value (0.80 for the pairs; 0.95, 0.80, 0.60, 0.40 for the graded set; tolerance 0.03). All other places are
kept apart and checked: any other pair above 0.30 makes the world invalid (build raises).

Designed items (reserved place-event pairs): each happens exactly once in the log, at its designed visit, and its pair
is removed from the natural events everywhere else, so its age is known. Arms: one-shot pairs on held-out days (4 per
day, also the new associations of test 6), test 5 rehearsed (every 2 days), test 5c daily rehearsed, one shared set of
30 unrehearsed items (the control of tests 5 and 5c and the light arm of 5b), and the 5b heavy arm (6 later events of
other kinds added at the same place within 14 lived days).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from cpm.encoder import Encoder, overlaps

DAY = 86400.0
DAYS = 48
HELD_OUT_FROM = 39                       # days 39 to 48 are held out (1-based)
EXTENT_M = 600.0
KINDS = ("home", "smithy", "market", "tavern", "well", "field", "road", "chapel", "mill", "forest", "bridge", "yard")
EVENTS = ("bite", "sale", "meal", "sleep", "danger")
PERSONS = ("nell", "gerd", "osric", "mara")
GROUPS = EVENTS + tuple(f"talk:{p}" for p in PERSONS)
EVENT_P = {                              # per-visit probability of each natural event, by place kind
    "home": {"meal": 0.6},
    "smithy": {"sale": 0.35},
    "market": {"sale": 0.5},
    "tavern": {"meal": 0.7},
    "road": {"bite": 0.12, "danger": 0.04},
    "forest": {"bite": 0.10, "danger": 0.15},
    "bridge": {"danger": 0.20},
    "field": {"bite": 0.03},
    "yard": {"bite": 0.05},
}
TALK_P = 0.35
MIN_VISIT_MIN = 2.0                      # the dwell rule: shorter passes are not visits
PAIR_OVERLAP = 0.80
GRADED = (0.95, 0.80, 0.60, 0.40)
TOL = 0.03
OTHER_MAX = 0.30
N_NOVEL = 6                              # never-visited places (test 4 trained vs novel), not in the graph
N_ENC = 24 + N_NOVEL


@dataclass
class Place:
    pid: int
    name: str
    kind: str
    xy: tuple
    neighbours: list = field(default_factory=list)
    similar_to: int = -1
    persons: list = field(default_factory=list)


@dataclass
class Moment:
    t: float
    day: int
    place: int
    dwell_min: float
    events: list
    designed: str = ""


def _graph(xy, rng, links=()):
    """Euclidean minimum spanning tree, plus nearest extra links while both ends have fewer than 4, until every place
    has at least 2; required links (similar pairs) first. Degrees stay within 2 to 4."""
    n = len(xy)
    d = np.linalg.norm(xy[:, None] - xy[None], axis=2)
    adj = np.zeros((n, n), bool)
    for a, b in links:
        adj[a, b] = adj[b, a] = True
    inside, outside = {0}, set(range(1, n))
    while outside:
        a, b = min(((i, j) for i in inside for j in outside), key=lambda ij: d[ij])
        if adj[a].sum() < 4 and adj[b].sum() < 4:
            adj[a, b] = adj[b, a] = True
        inside.add(b)
        outside.discard(b)
    for i in np.argsort(rng.random(n)):
        for j in np.argsort(d[i]):
            if adj[i].sum() >= 2:
                break
            if j != i and not adj[i, j] and adj[j].sum() < 4:
                adj[i, j] = adj[j, i] = True
    return adj


def _connected(adj):
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in np.nonzero(adj[u])[0]:
            if int(v) not in seen:
                seen.add(int(v))
                stack.append(int(v))
    return len(seen) == len(adj)


def _layout(rng):
    kinds, xy, names, pairs, graded = [], [], [], [], []

    def add(kind, p, name=None):
        kinds.append(kind)
        xy.append(np.asarray(p, float))
        names.append(name or f"{kind}_{len(kinds) - 1}")
        return len(kinds) - 1
    # a 4 x 4 grid at 150 m spacing (position cells reach about 71 m, so places not designed to overlap stay apart);
    # the graded set grows from its reference toward the empty cell above it
    G = lambda i, j: (75.0 + 150.0 * i, 75.0 + 150.0 * j)   # noqa: E731
    home = add("home", G(1, 1), "home")
    add("smithy", G(2, 1), "smithy")
    for k, c in zip(("market", "field", "road", "well", "yard", "forest"),
                    (G(0, 0), G(2, 0), G(0, 1), G(0, 2), G(2, 2), G(0, 3))):
        a_ = add(k, c)
        b_ = add(k, (c[0] + 20, c[1]))
        pairs.append((a_, b_))
    ref = add("road", G(3, 0), "grad_ref")
    for g in GRADED:                                            # the lowest step differs in kind (a shared kind alone is 0.20)
        graded.append(add("road" if g >= 0.6 else "bridge", G(3, 0), f"grad_{int(g * 100)}"))
    for k, c in zip(("tavern", "chapel", "mill", "bridge", "forest"), (G(1, 0), G(1, 2), G(3, 2), G(1, 3), G(2, 3))):
        add(k, c)
    assert len(kinds) == 24
    xy = np.array(xy) + rng.normal(0, 4.0, (24, 2))
    xy[[b for _, b in pairs]] = xy[[a for a, _ in pairs]]   # partner starts on its anchor, moved by the search
    xy[graded] = xy[ref]
    return kinds, xy, names, home, pairs, ref, graded


def _place_objs(kinds, xy, names, adj, pairs):
    ps = [Place(i, names[i], kinds[i], (float(xy[i, 0]), float(xy[i, 1]))) for i in range(len(kinds))]
    for i, p in enumerate(ps):
        p.neighbours = [int(j) for j in np.nonzero(adj[i])[0]]
    for a, b in pairs:
        ps[a].similar_to, ps[b].similar_to = b, a
    return ps


def _overlap(enc, kinds, xy, adj, i, j):
    ps = _place_objs(kinds, xy, [""] * len(kinds), adj, [])
    O = overlaps(np.stack([enc.rates(ps[k].kind, ps[k].xy, k, ps[k].neighbours) for k in (i, j)]))
    return float(O[0, 1])


def _search(enc, kinds, xy, adj, fixed, mover, target, rng, ang=None):
    """Move `mover` along a direction from `fixed` (seeded unless given) until the overlap is target (bisection on
    distance)."""
    ang = rng.uniform(0, 2 * np.pi) if ang is None else ang + rng.uniform(-0.3, 0.3)
    u = np.array([np.cos(ang), np.sin(ang)])
    lo, hi = 0.0, 200.0
    for _ in range(40):
        mid = (lo + hi) / 2
        xy[mover] = np.clip(xy[fixed] + u * mid, 5, EXTENT_M - 5)
        if _overlap(enc, kinds, xy, adj, fixed, mover) > target:
            lo = mid
        else:
            hi = mid
    xy[mover] = np.clip(xy[fixed] + u * (lo + hi) / 2, 5, EXTENT_M - 5)
    return _overlap(enc, kinds, xy, adj, fixed, mover)


def build(seed: int) -> dict:
    rng = np.random.default_rng(seed)
    kinds, xy, names, home, pairs, ref, graded = _layout(rng)
    enc = Encoder(KINDS, N_ENC, EXTENT_M)
    # graph on the anchor layout (partners linked to their pair; graded places linked to the reference)
    links = list(pairs) + [(ref, g) for g in graded[:2]]
    probe = xy.copy()
    for a, b in pairs:
        probe[b] = probe[a] + (15.0, 0.0)
    for k, g in enumerate(graded):
        probe[g] = probe[ref] + (10.0 + 25.0 * k, 0.0)
    adj = _graph(probe, rng, links)
    for a, b in pairs:                                          # similar pairs share a neighbour
        na = [int(j) for j in np.nonzero(adj[a])[0] if j != b]
        if na and not adj[b, na[0]] and adj[b].sum() < 4 and adj[na[0]].sum() < 4:
            adj[b, na[0]] = adj[na[0], b] = True
    assert _connected(adj) and all(2 <= adj[i].sum() <= 4 for i in range(24)), "graph rule"
    got = {}
    for a, b in pairs:
        got[(a, b)] = _search(enc, kinds, xy, adj, a, b, PAIR_OVERLAP, rng)
    for g, target in zip(graded, GRADED):
        got[(ref, g)] = _search(enc, kinds, xy, adj, ref, g, target, rng, ang=np.pi / 2)
    places = _place_objs(kinds, xy, names, adj, pairs)
    O = overlaps(enc.for_places(places))
    designed = set(got) | {(b, a) for a, b in got} | {(g1, g2) for g1 in graded for g2 in graded} | \
        {(g, ref) for g in graded}
    bad = [(i, j, round(float(O[i, j]), 3)) for i in range(24) for j in range(i + 1, 24)
           if (i, j) not in designed and (j, i) not in designed and O[i, j] > OTHER_MAX]
    off = {k: v for k, v in got.items() if abs(v - (PAIR_OVERLAP if k in pairs else GRADED[graded.index(k[1])])) > TOL}
    if bad or off:
        raise ValueError(f"world {seed} invalid: other pairs above {OTHER_MAX}: {bad}; designed off target: {off}")
    # never-visited places: in the empty corner of the grid (around 525, 525), random kinds, no links, never on a route
    novel = []
    for k in range(N_NOVEL):
        xy_n = (450.0 + 25.0 * (k % 3) + rng.uniform(-5, 5), 450.0 + 50.0 * (k // 3) + rng.uniform(-5, 5))
        novel.append(Place(24 + k, f"novel_{k}", str(rng.choice(KINDS)), xy_n))
    for who in PERSONS:
        for pid in rng.choice(24, 3, replace=False):
            places[int(pid)].persons.append(who)
    world = {"seed": seed, "places": places, "novel": novel, "adj": adj, "home": home, "grad_ref": ref, "graded": graded,
             "pairs": pairs, "overlap": O, "designed_overlap": {f"{a}-{b}": v for (a, b), v in got.items()}}
    world["moments"] = _live(world, rng)
    _design(world, rng)
    return world


def _path(adj, a, b):
    prev, q = {a: None}, [a]
    while q:
        u = q.pop(0)
        if u == b:
            break
        for v in np.nonzero(adj[u])[0]:
            if int(v) not in prev:
                prev[int(v)] = u
                q.append(int(v))
    out, u = [], b
    while u is not None:
        out.append(u)
        u = prev[u]
    return out[::-1]


def _live(world, rng):
    places, adj, home = world["places"], world["adj"], world["home"]
    tavern = next(p.pid for p in places if p.kind == "tavern")
    errands = [p.pid for p in places if p.kind not in ("home", "smithy")]
    moments = []
    for day in range(1, DAYS + 1):
        t = (day - 1) * DAY + 6 * 3600.0
        route = [home, 1] + [int(x) for x in rng.choice(errands, int(rng.integers(5, 10)), replace=False)] + [tavern, home]
        cur = route[0]
        for goal in route[1:]:
            for pid in _path(adj, cur, goal)[1:]:
                p = places[pid]
                dwell = float(rng.uniform(0.5, 1.5)) if pid != goal else float(
                    {"smithy": 240.0, "tavern": 60.0, "home": 30.0}.get(p.kind, rng.uniform(5, 40)))
                ev = []
                if dwell >= MIN_VISIT_MIN:
                    ev += [e for e, pr in EVENT_P.get(p.kind, {}).items() if rng.random() < pr]
                    ev += [f"talk:{w}" for w in p.persons if rng.random() < TALK_P]
                moments.append(Moment(t, day, pid, dwell, ev))
                t += dwell * 60.0 + 300.0
            cur = goal
        moments.append(Moment(max(t, (day - 1) * DAY + 22 * 3600.0), day, home, 480.0, ["sleep"]))
    return moments


def _design(world, rng):
    places, moments, home = world["places"], world["moments"], world["home"]
    natural = {}
    for m in moments:
        for e in m.events:
            natural[(m.place, e)] = natural.get((m.place, e), 0) + 1
    # a pair may be reserved if it never or rarely (at most twice) happens naturally; a reserved pair's natural
    # occurrences are removed, so it happens exactly once, at its designed visit
    free = [(p, e) for p in range(24) for e in GROUPS if natural.get((p, e), 0) <= 2 and not (p == home and e == "sleep")]
    rng.shuffle(free)
    free_set = set(free)
    taken = set()
    visits = [m for m in moments if m.dwell_min >= MIN_VISIT_MIN and m.place != home]
    items = {"oneshot": [], "t5_rehearsed": [], "t5c_daily": [], "unrehearsed": [], "t5b_heavy": []}
    protected = {}                                              # place -> the 2 groups kept for its heavy items' events

    def place_item(tag, d0, d1, n):
        pool = [m for m in visits if d0 <= m.day <= d1 and not m.designed]
        order = rng.permutation(len(pool))
        k = 0
        for idx in order:
            if len(items[tag]) >= n:
                return
            m = pool[int(idx)]
            if tag == "t5b_heavy" and sum(1 for o in visits if o.place == m.place and m.t < o.t <= m.t + 14 * DAY) < 3:
                continue                                        # the heavy arm needs 3 later visits (2 events each)
            keep = protected.get(m.place, ())
            pairs = [pe for pe in free if pe[0] == m.place and pe not in taken and pe[1] not in keep]
            if not pairs:
                continue
            pe = pairs[0]
            if tag == "t5b_heavy" and m.place not in protected:
                spare = [g for g in GROUPS if g not in ("sleep", pe[1]) and (m.place, g) not in taken]
                spare.sort(key=lambda g: (m.place, g) in free_set)  # common natural groups first: they cost no slot
                if len(spare) < 2:
                    continue
                protected[m.place] = tuple(spare[:2])           # later events of the heavy arm use these groups
            taken.add(pe)
            for other in moments:
                while other.place == pe[0] and pe[1] in other.events:
                    other.events.remove(pe[1])
            m.events.append(pe[1])
            m.designed = tag
            items[tag].append({"place": pe[0], "event": pe[1], "t": m.t, "day": m.day})
            k += 1
        if len(items[tag]) < n:
            raise ValueError(f"world {world['seed']}: only {len(items[tag])} of {n} {tag} items fit")
    for day in range(HELD_OUT_FROM, DAYS + 1):                  # 3 one-shot pairs per held-out day (30 in all)
        place_item("oneshot", day, day, 3 * (day - HELD_OUT_FROM + 1))
    # the four 14-day arms are filled in turn, one item each per round, so none starves; follow-up ends by day 38
    arms = ("t5b_heavy", "t5_rehearsed", "t5c_daily", "unrehearsed")      # most constrained first
    for n in range(1, 31):
        for tag in arms:
            place_item(tag, 3, 24, n)
    for it in items["t5b_heavy"]:                               # 6 later events of other kinds, up to 2 per visit
        added = 0
        for m in moments:
            if added >= 6:
                break
            if m.place == it["place"] and it["t"] < m.t <= it["t"] + 14 * DAY and m.dwell_min >= MIN_VISIT_MIN:
                per = 0
                for e in protected[it["place"]]:
                    if per < 2 and added < 6 and e != it["event"] and e not in m.events and (m.place, e) not in taken:
                        m.events.append(e)
                        added += 1
                        per += 1
        it["later_added"] = added
    world["items"] = items
    world["reserved"] = sorted(taken)
