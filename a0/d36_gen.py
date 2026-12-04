"""D36 and D36a: the text generator for cpm/circuit_d36.py's kernel and run(). Used by the writer and by a0/d36.py
check-gen, which regenerates both from cpm.circuit_pkg's source and compares them with the file.

D36 lines are tagged "# D36" (ELI sources). D36a (DEVIATIONS.md D36a item 3.3) replaces the plateau trigger line, tagged
"# D36a": with sched_on true a plateau starts at the scheduled step plat_step[i] (per cell, -1 for none, set per window
by the runner); with sched_on false the line is the base's count threshold, so switch-off stays the base exactly."""
from __future__ import annotations

import inspect

from cpm import circuit_pkg as CP

TAG = "  # D36"
TAG_A = "  # D36a"
TRIG_OLD = "if trig_on and thr[i] > 0.0 and not plat_done[i] and cnt[c] >= thr[i]:"
TRIG_NEW = ("if trig_on and not plat_done[i] and ((sched_on and plat_step[i] >= 0 and step >= plat_step[i])"
            " or (not sched_on and thr[i] > 0.0 and cnt[c] >= thr[i])):")


def gen():
    src = inspect.getsource(CP._kernel_pkg.py_func)
    lines = src.splitlines()
    out, n = [], [0, 0, 0, 0]
    seen_xpre_loop = False
    for idx, ln in enumerate(lines):
        if ln.startswith("@"):
            continue
        s = ln.strip()
        if ln.rstrip().endswith("jE, jI, nf):  # D31/D32"):
            out.append(ln.replace("jE, jI, nf):  # D31/D32", "jE, jI, nf,  # D31/D32"))
            out.append("                ext_on, ext_skip, ext_ptr, ext_cell, plat_step, sched_on):" + TAG)
            n[0] += 1
            continue
        ind = ln[:len(ln) - len(ln.lstrip())]
        nxt = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
        if s == "for i in range(N):" and nxt == "xpre[i] *= dp" and not seen_xpre_loop:
            seen_xpre_loop = True
            out += [ind + "if ext_on:" + TAG,
                    ind + "    for q in range(ext_ptr[step], ext_ptr[step + 1]):" + TAG,
                    ind + "        spk[ext_cell[q]] = True" + TAG]
            n[1] += 1
        if s == TRIG_OLD:
            out.append(ind + TRIG_NEW + TAG_A)
            n[3] += 1
            continue
        out.append(ln.replace("def _kernel_pkg(", "def _kernel_d36("))
        if s == "spk[i] = False" and n[2] == 0:
            n[2] += 1
            out += [ind + "if ext_skip[i]:" + TAG, ind + "    continue" + TAG]           # D36a addendum 2: unconditional
    if n != [1, 1, 1, 1]:
        raise SystemExit(f"D36 gen: anchors not found once each: {n}")
    kern = "\n".join(out) + "\n"
    back = []
    for ln in kern.splitlines():
        if ln.endswith(TAG):
            continue
        if ln.endswith(TAG_A):
            ln = ln[:-len(TAG_A)].replace(TRIG_NEW, TRIG_OLD)
        back.append(ln.replace("_kernel_d36(", "_kernel_pkg(").replace("jE, jI, nf,  # D31/D32", "jE, jI, nf):  # D31/D32"))
    if back != [ln for ln in lines if not ln.startswith("@")]:
        raise SystemExit("D36 gen: the tagged lines removed and the trigger restored do not give _kernel_pkg")
    run_src = inspect.getsource(CP.PkgCircuit.run)
    for o, nw in (("        _kernel_pkg(n,", "        _kernel_d36(n,"),
                  ("self.lamE, self.lamI, self.jE, self.jI, self.nf)",
                   "self.lamE, self.lamI, self.jE, self.jI, self.nf, ext_on, self.ext_skip, ext_ptr, ext_cell,\n"
                   "                    self.plat_step, self.sched_on)"),
                  ("        n = int(round(ms / DT))\n",
                   "        n = int(round(ms / DT))\n        ext_on, ext_ptr, ext_cell = self._eli_raster(n)\n")):
        if run_src.count(o) != 1:
            raise SystemExit(f"D36 gen: run() anchor {o!r} not found once")
        run_src = run_src.replace(o, nw)
    return kern, run_src
