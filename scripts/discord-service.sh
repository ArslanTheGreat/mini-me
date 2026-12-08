#!/usr/bin/env bash
# Keep the progress listener alive with a heartbeat and capped backoff.
#
#   bash scripts/discord-service.sh
#   bash scripts/discord-service.sh --department roblox
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p state/discord
exec python3 scripts/supervise.py \
    --heartbeat state/discord/heartbeat.json \
    -- python3 scripts/discord.py listen --post-changes "$@"
