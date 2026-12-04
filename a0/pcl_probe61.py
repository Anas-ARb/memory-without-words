"""Item 61 check (scratch): does --probecells reach r.c.p, where a0/pc1.py reads it? Wraps pc1.attach and prints the flag."""
import sys
sys.path.insert(0, "D:/PP/cell-place-memory-a0")
from a0 import pc1 as PC  # noqa: E402

_att = PC.attach


def attach(r, *a, **k):
    print("PCL CHECK: c.p.get('probecells') =", r.c.p.get("probecells"), "| cellrec =", r.c.p.get("cellrec"), flush=True)
    return _att(r, *a, **k)


PC.attach = attach
from a0 import d47  # noqa: E402

sys.argv = ["d47", "job", *sys.argv[1:]]
try:
    d47.main()
except SystemExit:
    pass
