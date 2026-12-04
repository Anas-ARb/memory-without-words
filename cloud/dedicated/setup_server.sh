#!/bin/bash
# One-time setup of the dedicated server, run ON the server as root (piped by cloud/dedicated/setup.sh):
#   - SSH: keys only (no passwords), root by key only
#   - firewall: only SSH in (ufw), everything out allowed
#   - automatic security updates (unattended-upgrades), fail2ban for SSH
#   - checks: RAID status of the two NVMe disks, CPU and memory recorded
#   - Python 3.11 via uv, one shared venv at /srv/cpm/venv with the pinned packages (requirements.txt piped in)
# Safe to run again (idempotent). Never installs the cloud idle self-delete guard: this machine stays up.
set -euo pipefail
ROOT=/srv/cpm
log() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
export DEBIAN_FRONTEND=noninteractive
log "packages"
apt-get update -qq
apt-get -y -qq upgrade
apt-get -y -qq install ufw fail2ban unattended-upgrades mdadm curl ca-certificates tar zstd htop > /dev/null
log "ssh: keys only"
mkdir -p /etc/ssh/sshd_config.d
cat > /etc/ssh/sshd_config.d/90-cpm.conf <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin prohibit-password
PubkeyAuthentication yes
X11Forwarding no
MaxAuthTries 4
EOF
[ -s /root/.ssh/authorized_keys ] || { log "NO authorized_keys: refusing to disable passwords"; exit 3; }
sshd -t && (systemctl reload ssh 2>/dev/null || systemctl reload sshd)
log "firewall: SSH only"
ufw --force reset > /dev/null
ufw default deny incoming > /dev/null
ufw default allow outgoing > /dev/null
ufw allow 22/tcp > /dev/null
ufw --force enable > /dev/null
systemctl enable --now fail2ban > /dev/null 2>&1 || true
log "automatic security updates"
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'EOF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
EOF
systemctl enable --now unattended-upgrades > /dev/null 2>&1 || true
log "hardware record"
mkdir -p $ROOT/runs $ROOT/shared
{ date -u; uname -a; lscpu; free -m; lsblk; cat /proc/mdstat 2>/dev/null || echo "no /proc/mdstat"; } > $ROOT/hardware.txt
grep -q "\[UU\]" /proc/mdstat 2>/dev/null && log "RAID: mirror healthy ([UU])" || log "RAID: check /proc/mdstat (no healthy mirror found)"
log "python 3.11 + shared venv"
if ! command -v uv > /dev/null && [ ! -x /root/.local/bin/uv ]; then curl -LsSf https://astral.sh/uv/install.sh | sh > /dev/null; fi
UV=$(command -v uv || echo /root/.local/bin/uv)
[ -x $ROOT/venv/bin/python ] || "$UV" venv --python 3.11 $ROOT/venv
cat > $ROOT/requirements.txt          # pinned packages, piped in from the repo
"$UV" pip install --python $ROOT/venv/bin/python -q -r $ROOT/requirements.txt
$ROOT/venv/bin/python -c "import numpy, numba, sys; print('python', sys.version.split()[0], 'numpy', numpy.__version__, 'numba', numba.__version__)" | tee $ROOT/versions.txt
log "done: $(nproc) threads, $(free -g | awk '/^Mem:/ {print $2}') GB"
