#!/usr/bin/env bash
# Plan §2: run the dashboard inside a persistent named tmux session with a supervisor
# and heartbeat, so closing the terminal does not stop the HQ.
#
#   export LEAD_DASHBOARD_TOKEN='...'
#   bash scripts/lead-hq.sh
#   tmux attach -t lead-hq
set -euo pipefail
cd "$(dirname "$0")/.."

session="${LEAD_TMUX_SESSION:-lead-hq}"
port="${LEAD_DASHBOARD_PORT:-8787}"

if ! command -v tmux >/dev/null 2>&1; then
    echo "tmux is not installed. Run it without tmux instead:" >&2
    echo "  python3 scripts/supervise.py -- python3 scripts/dashboard.py --port $port" >&2
    exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 is required" >&2
    exit 2
fi
if tmux has-session -t "$session" 2>/dev/null; then
    echo "session '$session' is already running (tmux attach -t $session)"
    exit 0
fi

mkdir -p state
tmux new-session -d -s "$session" \
    "cd '$PWD' && python3 scripts/supervise.py --heartbeat state/heartbeat.json -- \
     python3 scripts/dashboard.py --port $port 2>&1 | tee -a state/lead-hq.log"

echo "started tmux session '$session' with Lead HQ on http://127.0.0.1:$port/"
echo "attach with: tmux attach -t $session"
