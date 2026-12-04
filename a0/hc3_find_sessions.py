"""hc-3 metadata: top directories with CA3 pyramidal cells and their linear-track sessions, with file sizes (owner
2026-11-03, report only; nothing downloaded).

    python -I a0/hc3_find_sessions.py
"""
from __future__ import annotations

import sqlite3
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "data" / "crcns_hc3" / "crcns-hc3-metadata-tables.zip"


def main():
    with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(ZIP) as z:
        z.extract("hc3-metadata-tables/hc3-tables.db", td)
        db = sqlite3.connect(Path(td) / "hc3-metadata-tables" / "hc3-tables.db")
        tops = list(db.execute("select topdir, count(*) from cell where region='CA3' and cellType='p' group by topdir order by 2 desc"))
        print("top directories with CA3 pyramidal cells:", tops)
        for top, n in tops:
            for s, beh, fam, dur in db.execute("select session, behavior, familiarity, duration from session where topdir=?", (top,)):
                sz = list(db.execute("select size from file where session=?", (s,)))
                print(f"  {top} ({n} CA3 p) {s} {beh} fam={fam} dur={dur} s size={sz[0][0] if sz else '?'}")
        db.close()


if __name__ == "__main__":
    sys.exit(main())
