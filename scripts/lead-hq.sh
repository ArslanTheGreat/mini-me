#!/usr/bin/env bash
# Plan §2: run the dashboard inside a persistent named tmux session with a supervisor
# and heartbeat, so closing the terminal does not stop the HQ. When Discord is configured,
# the same session gets a supervised progress-listener window as well.
#
#   export LEAD_DASHBOARD_TOKEN='...'
#   bash scripts/lead-hq.sh
#   tmux attach -t lead-hq
set -euo pipefail
cd "$(dirname "$0")/.."

session="${LEAD_TMUX_SESSION:-lead-hq}"
port="${LEAD_DASHBOARD_PORT:-8787}"

discord_configured() {
    python3 - <<'PY'
import sys
sys.path.insert(0, "scripts")
from lib import discord_bot, env
env.load()
raise SystemExit(0 if discord_bot.configured() else 1)
PY
}

start_discord_window() {
    tmux new-window -t "$session" -n discord \
        "cd '$PWD' && bash scripts/discord-service.sh 2>&1 | tee -a state/discord/listener.log"
    echo "started Discord progress listener in window 'discord'"
}

discord_listener_healthy() {
    python3 - <<'PY'
import json
import os
from pathlib import Path

try:
    data = json.loads(Path("state/discord/heartbeat.json").read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit(1)
if data.get("state") != "running":
    raise SystemExit(1)
try:
    pid = int(data.get("pid") or 0)
except (TypeError, ValueError):
    raise SystemExit(1)
if pid <= 0:
    raise SystemExit(1)
try:
    os.kill(pid, 0)
except OSError:
    raise SystemExit(1)
raise SystemExit(0)
PY
}

ensure_discord_window() {
    if ! discord_configured; then
        echo "Discord is not configured; skipped the progress listener"
        return 0
    fi
    local has_window=0
    if tmux list-windows -t "$session" -F '#{window_name}' 2>/dev/null | grep -qx discord; then
        has_window=1
    fi
    if discord_listener_healthy; then
        if [ "$has_window" -eq 1 ]; then
            echo "Discord progress listener window is already running"
        else
            echo "Discord progress listener is already running outside tmux; skipped a duplicate"
        fi
        return 0
    fi
    if [ "$has_window" -eq 1 ]; then
        tmux kill-window -t "$session:discord" 2>/dev/null || true
        echo "restarting stale Discord progress listener window"
    fi
    start_discord_window
}

if ! command -v tmux >/dev/null 2>&1; then
    echo "tmux is not installed. Run it without tmux instead:" >&2
    echo "  python3 scripts/supervise.py -- python3 scripts/dashboard.py --port $port" >&2
    exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 is required" >&2
    exit 2
fi

mkdir -p state state/discord

if tmux has-session -t "$session" 2>/dev/null; then
    ensure_discord_window
    echo "session '$session' is already running (tmux attach -t $session)"
    exit 0
fi

tmux new-session -d -s "$session" \
    "cd '$PWD' && python3 scripts/supervise.py --heartbeat state/heartbeat.json -- \
     python3 scripts/dashboard.py --port $port 2>&1 | tee -a state/lead-hq.log"

ensure_discord_window

echo "started tmux session '$session' with Lead HQ on http://127.0.0.1:$port/"
echo "attach with: tmux attach -t $session"
