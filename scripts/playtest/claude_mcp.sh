#!/usr/bin/env bash
# One-shot Claude Code client for the Studio MCP playtest.
#
# mcp_playtest.py exports LEAD_MCP_PROMPT_FILE (plus LEAD_MCP_PLACE and LEAD_MCP_OUT) before
# starting the client, so no path has to be spliced into a shell string. Claude Code loads the
# repo's .mcp.json, needs the Studio tools allowed in print mode, and reads the prompt on stdin.
set -euo pipefail

prompt="${LEAD_MCP_PROMPT_FILE:?LEAD_MCP_PROMPT_FILE is not set}"
exec claude -p \
    --permission-mode acceptEdits \
    --allowedTools 'mcp__Roblox_Studio__*' <"$prompt"
