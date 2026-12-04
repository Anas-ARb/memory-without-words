#!/bin/bash
# Installs server_watchdog.py as a systemd timer (every minute, from boot). Run ON the server:
#   ssh root@IP "bash -s" < install_watchdog.sh   (server_watchdog.py must already be at /opt/neura/server_watchdog.py)
set -e
mkdir -p /etc/neura /run/neura
chmod 700 /etc/neura
cat > /etc/systemd/system/neura-watchdog.service <<'EOF'
[Unit]
Description=neura idle and time-limit guard (deletes this server through the Hetzner API)
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 /opt/neura/server_watchdog.py
EOF
cat > /etc/systemd/system/neura-watchdog.timer <<'EOF'
[Unit]
Description=run the neura guard every minute
[Timer]
OnBootSec=60
OnUnitActiveSec=60
AccuracySec=5
[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl enable --now neura-watchdog.timer >/dev/null 2>&1
touch /run/neura/keepalive
echo "watchdog installed: $(systemctl is-active neura-watchdog.timer); token $( [ -s /etc/neura/self.env ] && echo present || echo MISSING)"
