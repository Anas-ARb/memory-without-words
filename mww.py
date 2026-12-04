"""Memory Without Words: one simple entry point for the common tasks.

    python mww.py demo                 a 1% scale run (minutes): checks that your install works end to end
    python mww.py run [options]        the working-design run: 5 lived days, one world, one seed (about 30 min to 2 h)
    python mww.py pack                 download the proof pack from Zenodo into results/proof_pack/ (about 135 MB)
    python mww.py check                recompute the published results table from the proof pack (MATCH / DIFFERENT)
    python mww.py figures              redraw the report's figures from the proof pack (SVG files)
    python mww.py info                 Python, packages and the paths this tool uses

Options for "run": --world 1170 (or 1001), --seed 117, --days 5, --exact-noise (default is the fast noise), --out DIR.
Everything here calls the project's own modules; read docs/GETTING_STARTED.md for what each step does.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORLDS = ROOT / "results" / "worlds"
PACK_DIR = ROOT / "results" / "proof_pack"
PACK_URL = "https://zenodo.org/records/24839824/files/memory_without_words_proof_pack_2026-12-04.zip?download=1"
# The working design (Item 67e): L1 + the two-feature recall gate. See README "Running it".
WORKING = ("--kind r6a --trigger d36a --cap 12 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 "
           "--w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6 "
           "--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25").split()


def env():
    e = dict(os.environ)
    e.setdefault("NEURA_WORLD_DIR", str(WORLDS))
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
        e.setdefault(k, "1")
    e.setdefault("PYTHONHASHSEED", "0")
    return e


def call(args):
    print("+", " ".join(args), flush=True)
    return subprocess.call(args, cwd=ROOT, env=env())


def job(world, seed, days, exact, out, scale=None):
    a = [sys.executable, "-m", "a0.d47", "job"] + WORKING + ["--days", str(days), "--world", str(world), "--seed", str(seed),
                                                            "--out", str(out)]
    if not exact:
        a += ["--noise", "zig"]
    if scale:
        a += ["--scale", str(scale)]
    return call(a)


def pack_root():
    hits = sorted(PACK_DIR.glob("proof_pack_*"))
    if not hits:
        sys.exit(f"no proof pack in {PACK_DIR}: run  python mww.py pack  first")
    return hits[-1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("task", choices=["demo", "run", "pack", "check", "figures", "info"])
    ap.add_argument("--world", type=int, default=1170)
    ap.add_argument("--seed", type=int, default=117)
    ap.add_argument("--days", type=int, default=5)
    ap.add_argument("--exact-noise", action="store_true", help="use the exact noise stream (slower; the published results used it)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    if a.task == "info":
        print("python", sys.version.split()[0], "at", sys.executable)
        for m in ("numpy", "numba"):
            try:
                print(m, __import__(m).__version__)
            except ImportError:
                print(m, "NOT INSTALLED: pip install -r requirements.txt")
        print("repo", ROOT, "| worlds", WORLDS, "present" if (WORLDS / "manifest.json").exists() else "MISSING")
        return 0
    if a.task == "demo":
        out = Path(a.out or ROOT / "results" / "demo")
        rc = job(1001, 119, 5, False, out, scale=0.01)
        print("demo finished, rc", rc, "| output in", out)
        return rc
    if a.task == "run":
        out = Path(a.out or ROOT / "results" / f"run_w{a.world}_s{a.seed}_d{a.days}")
        return job(a.world, a.seed, a.days, a.exact_noise, out)
    if a.task == "pack":
        PACK_DIR.mkdir(parents=True, exist_ok=True)
        z = PACK_DIR / "proof_pack.zip"
        print("downloading", PACK_URL)
        urllib.request.urlretrieve(PACK_URL, z)
        with zipfile.ZipFile(z) as f:
            f.extractall(PACK_DIR)
        z.unlink()
        print("proof pack in", pack_root())
        return 0
    if a.task == "check":
        return call([sys.executable, str(ROOT / "publication" / "check" / "check_headline.py"), str(pack_root())])
    if a.task == "figures":
        out = ROOT / "results" / "figures"
        return call([sys.executable, str(ROOT / "publication" / "check" / "make_figures.py"), str(pack_root()), str(out)])
    return 1


if __name__ == "__main__":
    sys.exit(main())
