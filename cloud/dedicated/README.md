# Dedicated 24/7 server (owner 5 Dec; prepared while the order is under Hetzner's review)

Machine: Hetzner AX42-1 (AMD Ryzen 7 PRO 8700GE, 8 cores / 16 threads, 64 GB, 2 x 512 GB NVMe), Helsinki, Ubuntu 24.04, SSH key only. Flat fee about 119 USD a month + 59 USD setup (excl. VAT).

1. Write the server's IP into `cloud/state/dedicated/host` (git-ignored).
2. `bash cloud/dedicated/setup.sh` once: SSH keys only, firewall (SSH only), automatic security updates, fail2ban, RAID check, Python 3.11 + shared venv at /srv/cpm/venv. The cloud idle self-delete guard is NOT installed.
3. Reference check before any comparison: the 1% bit-identity gate and the fast-noise reference runs on the new CPU (a different processor can change the last digits; results from this machine are compared only with runs made on it, like the noise rule).
4. Jobs: `bash cloud/dedicated/run.sh submit NAME a0/<item>_cloud.sh SLOTS LIMIT_H [extras]`, then `status`, `fetch NAME`, `stop NAME`. Each run has its own folder `/srv/cpm/runs/NAME`; nothing is deleted or overwritten. Default capacity 8 jobs (one per physical core); up to 12 only by declaration.
5. Costs: reports give server hours and the on-demand equivalent; the real cost is the monthly fee.

Until the server is approved, the on-demand cloud tools (`cloud/server.sh`, `cloud/launchers/`) stay in use.
