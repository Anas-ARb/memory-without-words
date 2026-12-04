"""Cheap Gaussian sources for the live mode (owner 2026-11-06). Harness candidates, reimplemented from the published methods:
- ziggurat: Marsaglia and Tsang 2000 as corrected by Doornik 2005 (ZIGNOR, 256 layers), on xoshiro256++ (Blackman and Vigna).
  One 64-bit word gives both the layer (low 8 bits) and the value (high 53 bits), so the bits are disjoint (Doornik's fix).
- pool: exact normals pre-generated once; each step reads the pool from a random start with a cell stride. No published
  quality evidence: audits/2026-11-06_cheap_normal_literature.md.
Statistics and speed:  python -m a0.fast_normal
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parents[1]
R0, V0, LAYERS = 3.6541528853610088, 4.92867323399e-3, 256


def zig_tables():
    x = np.zeros(LAYERS + 1)
    f = math.exp(-0.5 * R0 * R0)
    x[0] = V0 / f
    x[1] = R0
    x[LAYERS] = 0.0
    for i in range(2, LAYERS):
        x[i] = math.sqrt(-2.0 * math.log(V0 / x[i - 1] + f))
        f = math.exp(-0.5 * x[i] * x[i])
    return x, x[1:] / x[:-1]


ZX, ZR = zig_tables()


def seed_state(seed):
    """SplitMix64 from one integer, as the xoshiro authors advise."""
    out, z = [], int(seed) & 0xFFFFFFFFFFFFFFFF
    for _ in range(4):
        z = (z + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        a = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        a = ((a ^ (a >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        out.append(a ^ (a >> 31))
    return np.array(out, np.uint64)


@njit(inline="always")
def _next(s):
    s0, s1, s2, s3 = s[0], s[1], s[2], s[3]
    t = s0 + s3
    r = ((t << np.uint64(23)) | (t >> np.uint64(41))) + s0
    u = s1 << np.uint64(17)
    s2 ^= s0
    s3 ^= s1
    s1 ^= s2
    s0 ^= s3
    s2 ^= u
    s3 = (s3 << np.uint64(45)) | (s3 >> np.uint64(19))
    s[0], s[1], s[2], s[3] = s0, s1, s2, s3
    return r


@njit(inline="always")
def _u01(s):
    return float(_next(s) >> np.uint64(11)) * 1.1102230246251565e-16


@njit
def _zig_slow(s, i, u, zx):
    if i == 0:
        while True:
            a = np.log(1.0 - _u01(s)) / 3.6541528853610088
            b = np.log(1.0 - _u01(s))
            if -2.0 * b >= a * a:
                return (a - 3.6541528853610088) if u < 0.0 else (3.6541528853610088 - a)
    x = u * zx[i]
    f0 = np.exp(-0.5 * (zx[i] * zx[i] - x * x))
    f1 = np.exp(-0.5 * (zx[i + 1] * zx[i + 1] - x * x))
    if f1 + _u01(s) * (f0 - f1) < 1.0:
        return x
    return np.nan


@njit
def zig_fill(z, n, s, zx, zr):
    for k in range(n):
        while True:
            w = _next(s)
            i = int(w & np.uint64(255))
            u = float(w >> np.uint64(11)) * 2.220446049250313e-16 - 1.0
            if abs(u) < zr[i]:
                z[k] = u * zx[i]
                break
            v = _zig_slow(s, i, u, zx)
            if v == v:
                z[k] = v
                break


@njit
def pool_fill(z, n, pool, start, stride):
    m = pool.shape[0] - 1                                # power-of-two size
    for k in range(n):
        z[k] = pool[(start + k * stride) & m]


@njit
def mt_fill(z, n):
    for k in range(n):
        z[k] = np.random.normal()


@njit
def moments(z):
    n = z.shape[0]
    m1 = m2 = m3 = m4 = 0.0
    t4 = t5 = t6 = 0
    for i in range(n):
        x = z[i]
        m1 += x
        x2 = x * x
        m2 += x2
        m3 += x2 * x
        m4 += x2 * x2
        a = abs(x)
        if a > 4.0:
            t4 += 1
            if a > 5.0:
                t5 += 1
                if a > 6.0:
                    t6 += 1
    return m1 / n, m2 / n, m3 / n, m4 / n, t4, t5, t6


@njit
def autocorr(z, lag):
    s = 0.0
    n = z.shape[0] - lag
    for i in range(n):
        s += z[i] * z[i + lag]
    return s / n


@njit
def phi_bins(z, n, h):
    for i in range(n):
        p = 0.5 * math.erfc(-z[i] / 1.4142135623730951)
        k = int(p * 65536.0)
        h[65535 if k > 65535 else k] += 1.0


def stats(name, gen, total=400_000_000, block=10_000_000):
    """Accumulated moments, tails, lag correlations, and a binned collision-type chi-square on Phi(x) with 2^16 cells."""
    m = np.zeros(4)
    t = np.zeros(3)
    done = 0
    h = np.zeros(65536)
    ac = {1: 0.0, 2: 0.0, 13628: 0.0}
    blocks = 0
    while done < total:
        z = gen(block)
        r = moments(z)
        m += np.array(r[:4]) * block
        t += np.array(r[4:])
        phi_bins(z, 1_000_000, h)
        for lag in ac:
            ac[lag] += autocorr(z, lag)
        done += block
        blocks += 1
    m /= done
    e = h.sum() / 65536
    chi = float(((h - e) ** 2 / e).sum())
    p4, p5, p6 = math.erfc(4.0 / math.sqrt(2)), math.erfc(5.0 / math.sqrt(2)), math.erfc(6.0 / math.sqrt(2))
    se = 1.0 / math.sqrt(done)
    return {"source": name, "n": done, "mean_z": round(float(m[0] / se), 2), "var_z": round(float((m[1] - 1.0) / (math.sqrt(2) * se)), 2), "skew_z": round(float(m[2] / (math.sqrt(15) * se)), 2),
            "kurt_z": round(float((m[3] - 3.0) / (math.sqrt(96) * se)), 2), "tail4_ratio": round(float(t[0] / (done * p4)), 3), "tail5_ratio": round(float(t[1] / (done * p5)), 3),
            "tail6": [int(t[2]), round(done * p6, 1)], "phi_chi2_z": round((chi - 65535) / math.sqrt(2 * 65535), 2), "lag_corr_z": {str(k): round(v / blocks * math.sqrt(block * blocks), 2) for k, v in ac.items()}}


def main():
    zx, zr = np.asarray(ZX), np.asarray(ZR)
    s = seed_state(20261106)
    z = np.zeros(10_000_000)
    zig_fill(z, 10, s, zx, zr)
    mt_fill(z, 10)
    P = 1 << 20
    pool = np.random.default_rng(1).standard_normal(P)
    pool_fill(z, 10, pool, 0, 1)
    res = {"ns": {}}
    n = 10_000_000
    for name, f in (("numba normal (polar on MT19937)", lambda: mt_fill(z, n)), ("ziggurat xoshiro256++", lambda: zig_fill(z, n, s, zx, zr)), ("pool read", lambda: pool_fill(z, n, pool, 12345, 7919))):
        t0 = time.perf_counter()
        f()
        res["ns"][name] = round((time.perf_counter() - t0) / n * 1e9, 2)
    print(res, flush=True)

    def gen_z(b):
        a = np.zeros(b)
        zig_fill(a, b, s, zx, zr)
        return a
    rr = np.random.default_rng(2)

    def gen_p(b):
        a = np.zeros(b)
        k = 0
        step = 13628
        while k + step <= b:
            pool_fill(a[k:k + step], step, pool, int(rr.integers(0, P)), 7919)
            k += step
        return a
    res["stats"] = [stats("ziggurat", gen_z), stats("pool 2^20, random start, stride 7919", gen_p, total=100_000_000)]
    print(json.dumps(res["stats"], indent=0), flush=True)
    (ROOT / "results" / "fast_normal.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
