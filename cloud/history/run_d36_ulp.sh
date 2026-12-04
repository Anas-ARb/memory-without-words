#!/bin/bash
# D36 B1a machine-reproducibility check on neura-1 (owner 2026-11-01, separate from R4, not gating): arm B only, switch
# off; records CPU flags and numpy.show_config(); fetches the full run file home for a bit-by-bit comparison of levels
# with D21's file. Expected about 15 min, so the hard limit is 30 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/d36_ulp"
JOB_FETCH_LOCAL="$A0/results/d36_ulp_cloud/full"
job_fetch() {
  mkdir -p $A0/results/d36_ulp_cloud
  S "cd $R && tar -cf - results/d36_ulp results/d27r_d16id results/d36/checks" | tar -xf - -C $A0/results/d36_ulp_cloud && \
    jsay "ULP check home in $A0/results/d36_ulp_cloud"
}
job_begin d36_ulp 15
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json \
  results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_T.json \
  results/s10c_retune/check_build.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d36_ulp results/d27r_d16id results/d36/checks/r3 && mkdir -p results/d36_ulp && \
   (grep -m1 'model name' /proc/cpuinfo; grep -m1 '^flags' /proc/cpuinfo) > results/d36_ulp/cpu.txt" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash -c 'export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0; \
   VENV=build/venv-s10c; PY=\$VENV/bin/python; UV=\$(command -v uv || echo /root/.local/bin/uv); \
   [ -x \$PY ] || \$UV venv --python 3.11 \$VENV; \$UV pip install --python \$PY -q -r requirements.txt; \
   \$PY -c \"import numpy; numpy.show_config()\" > results/d36_ulp/numpy_config.txt 2>&1; \
   \$PY -m a0.d36 r3-b1a --arm B > results/d36_ulp/b1a_B.log 2>&1; echo \$? > results/d36_ulp/rc; date -u > results/d36_ulp/DONE' \
   > results_d36_ulp.log 2>&1 &)"
sleep 60
jsay "D36 ULP check running (commit $C)"
job_wait "test -f $R/results/d36_ulp/DONE" 30 || exit 124
job_fetch
jsay "D36 ULP check done"
