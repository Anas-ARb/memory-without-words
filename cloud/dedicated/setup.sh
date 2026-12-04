#!/bin/bash
# Run the one-time setup on the dedicated server from the PC:   bash cloud/dedicated/setup.sh
source "$(dirname "${BASH_SOURCE[0]}")/config.sh"
dsay "setup on $CPM_DED_HOST"
D true || { dsay "no SSH to $CPM_DED_HOST"; exit 2; }
# the script and the pinned requirements go over SSH stdin: script first, then requirements on fd 0 of the 'cat'
{ tr -d '\r' < "$CPM_DED/setup_server.sh" > "$CPM_DSTATE/.setup_server.sh"; } && \
  D "cat > /root/cpm_setup.sh" < "$CPM_DSTATE/.setup_server.sh" && \
  tr -d '\r' < "$CPM_REPO/requirements.txt" | D "bash /root/cpm_setup.sh" | tee -a "$CPM_DSTATE/setup.log"
rc=${PIPESTATUS[1]}
dsay "setup rc $rc (log: $CPM_DSTATE/setup.log)"
exit $rc
