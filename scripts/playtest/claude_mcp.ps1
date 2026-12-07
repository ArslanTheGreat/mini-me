<#
.SYNOPSIS
  One-shot Claude Code client for the Studio MCP playtest.

.DESCRIPTION
  mcp_playtest.py exports LEAD_MCP_PROMPT_FILE (plus LEAD_MCP_PLACE and LEAD_MCP_OUT) before
  starting the client, so no path has to be spliced into a PowerShell string. Claude Code
  loads the repo's .mcp.json, needs the Studio tools allowed in print mode, and reads the
  prompt on stdin.
#>
$ErrorActionPreference = 'Stop'

if (-not $env:LEAD_MCP_PROMPT_FILE) {
    throw 'LEAD_MCP_PROMPT_FILE is not set'
}

Get-Content -Raw -LiteralPath $env:LEAD_MCP_PROMPT_FILE |
    claude -p --permission-mode acceptEdits --allowedTools 'mcp__Roblox_Studio__*'

exit $LASTEXITCODE
