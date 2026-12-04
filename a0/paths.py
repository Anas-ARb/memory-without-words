"""Where A0 results go. A0b attempt 2 writes to results/a0b/ by default, so attempt 1's files (results/a0/, its
sealed recall file included) are never touched or overwritten (A0b item 7). A0_RESULTS overrides it (dry checks)."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATTEMPT1 = ROOT / "results" / "a0"


def results_dir() -> Path:
    p = Path(os.environ.get("A0_RESULTS", "results/a0b"))
    p = p if p.is_absolute() else ROOT / p
    if p.resolve() == ATTEMPT1.resolve():
        raise SystemExit("results/a0 holds A0 attempt 1 (sealed file kept, never read): A0b writes elsewhere")
    return p
