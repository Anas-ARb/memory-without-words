"""D15 (the planted reach check, report-only, licenses nothing under D11) on D16 instead of D14, by the owner's
decision of 2026-10-31 ("run D15 as declared, version changed from D14 to D16"). a0/reach_check.py runs unedited; the
route module's circuit class, parameter loader, version and label are substituted at run time, as a0/d16_checks.py does
for the build checks. Not a version file, so the D16 version stays 77c57dc7.

    python -m a0.d15_on_d16 run --seeds 101 102 103 --no-evaluate
    python -m a0.d15_on_d16 evaluate --seeds 101 102 103 104 105
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm.circuit_d16 import D16Circuit  # noqa: E402
from a0 import d16 as D16, route as RT  # noqa: E402

D16_VERSION = "77c57dc7bba94aa11032ce93e242b79f78d255634d0ff1f7b25e5e797ccba8f9"


def use_d16():
    d14_load = RT.load_params            # D16.load_params checks its file against D14's through RT.load_params,
    d14_version = RT.version             # so D16's own module keeps the D14 originals (no recursion)
    D16.RT = type("RT14", (), {"load_params": staticmethod(d14_load), "version": staticmethod(d14_version)})
    RT.RouteCircuit = D16Circuit
    RT.load_params = D16.load_params
    RT.version = D16.version
    if RT.version() != D16_VERSION:
        raise SystemExit(f"D16 version is {RT.version()[:12]}, not 77c57dc7: refusing")


if __name__ == "__main__":
    use_d16()
    from a0 import reach_check as RC  # imported after the substitution, so it sees D16
    RC.RT = RT
    sys.exit(RC.main())
