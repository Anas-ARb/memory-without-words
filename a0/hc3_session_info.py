"""hc-3 metadata lookup for one session (owner 2026-11-03, report only): its top directory, behaviour, duration, and the
cells per region and type in that top directory (cell ids are shared within a top directory). Reads the local metadata zip
(data/ is git-ignored).

    python -I a0/hc3_session_info.py ec013.978
"""
from __future__ import annotations

import sqlite3
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "data" / "crcns_hc3" / "crcns-hc3-metadata-tables.zip"


def main(sess):
    with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(ZIP) as z:
        z.extract("hc3-metadata-tables/hc3-tables.db", td)
        db = sqlite3.connect(Path(td) / "hc3-metadata-tables" / "hc3-tables.db")
        cur = db.cursor()
        tabs = [r[0] for r in cur.execute("select name from sqlite_master where type='table'")]
        print("tables", tabs)
        for t in tabs:
            print(t, [r[1] for r in cur.execute(f"pragma table_info({t})")])
        srow = list(cur.execute("select * from session where session=?", (sess,)))
        print("session rows", srow)
        if srow:
            cols = [r[1] for r in cur.execute("pragma table_info(session)")]
            top = dict(zip(cols, srow[0])).get("topdir")
            print("topdir", top)
            for r in cur.execute("select region, cellType, count(*) from cell where topdir=? group by region, cellType", (top,)):
                print("  cells", r)
            print("  sessions in topdir:", [tuple(r) for r in cur.execute("select session, behavior, duration from session where topdir=?", (top,))])
        db.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ec013.978")
