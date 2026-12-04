# Cell Place Memory: CPU only, no network calls at run time, no secrets.
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY cpm/ cpm/
COPY run_all.py report_stage_a.py TESTS_DECLARED.md DEVIATIONS.md ./
ENV NUMBA_NUM_THREADS=1
CMD ["python", "run_all.py", "--worlds", "2", "3", "4", "5", "6", "--workers", "4"]
