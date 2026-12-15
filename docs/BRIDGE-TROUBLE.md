# BRIDGE TROUBLE - hub, Studio and the old proxy

What runs the bridge in this repo, what the three errors tonight mean, and how to restart it
on Windows. No game code, no Studio call and no publish is part of this page.

## 1. What runs the bridge, and where it says its version

| part | file | version it says | what it does |
| --- | --- | --- | --- |
| Hub | `scripts/playtest/studio_hub.py:288` | `StudioHub/1.0` | Local HTTP server on port 8788. It answers `GET /health`, holds the public tunnel and forwards each call to one bridge. |
| Window bridge | `scripts/playtest/mcp_http_bridge.py:340` | `StudioMCPBridge/1.0` | Local HTTP server on port 8787 and up. It owns one Studio stdio child process. |
| Stdio client | `scripts/playtest/studio_mcp_capture.py:40-41,198` | protocol `2024-11-05`; client `hidden-gems-playtest/1.0` | Starts `%LOCALAPPDATA%\Roblox\mcp.bat` and speaks JSON-RPC to Studio through it. |
| Direct MCP config | `.mcp.json:7` | no version | Points a local MCP client at `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`. |
| Studio side | not in this repo | comes from the installed Studio | `%LOCALAPPDATA%\Roblox\mcp.bat` starts Studio's built-in MCP helper, `StudioMCP.exe`, under `%LOCALAPPDATA%\Roblox\Versions\<studio-version>\`. |

The repo holds **no Studio MCP plugin or proxy file**. There is no new plugin binary to copy over
an old one and no plugin version that this repo expects. The optional official plugin named in
`scripts/playtest/README.md:149` is not used by this bridge. This bridge talks only to Studio's
built-in MCP server through `mcp.bat`.

The repo client expects MCP protocol `2024-11-05` and names itself version `1.0`. The hub and
bridge do not check a Studio proxy version; they pass Studio's JSON-RPC error straight back.

## 2. The mismatch in plain words

**The hub is not the old side.** It answers `/health`, so the Python hub and the tunnel are
alive. The old side is **Studio's MCP proxy child**: the `StudioMCP.exe` process that
`%LOCALAPPDATA%\Roblox\mcp.bat` started when the bridge opened.

The error `{'code': -32603, 'message': 'Client proxy is out of date, restart to update'}` comes
from Studio's MCP side, not from our Python scripts. The bridge keeps one stdio child open from
the moment `studio_hub.py start` runs. That child can be older than the Studio install or an
open Studio window, so Studio refuses tool calls until the old child is replaced.

"Restart to update" means:

- **Restart the hub:** stop `studio_hub.py hub` and start it again. This updates the tunnel and
  the hub process. The public URL changes, so save the new URL in Freebuff secrets. The token
  stays the same. **The hub alone does not restart the old Studio child.**
- **Restart the bridge windows:** stop every `studio_hub.py start` terminal and start it again
  after Studio is open. This is the step that makes the bridge launch the current `mcp.bat` and
  a fresh `StudioMCP.exe`.
- **Restart Studio:** fully close Studio and reopen the place. If Studio has an update waiting,
  let it update before it opens again. This replaces Studio's own in-memory MCP server/proxy.
- **Replace a plugin file:** not needed here. The repo has no plugin file to replace. If you use
  Roblox's optional official agent plugin in another MCP client, update that plugin through
  Roblox; this bridge does not use it.

## 3. The three states seen tonight

| what you saw | what it means | the one fix |
| --- | --- | --- |
| `GET /health` returns 200, then the next call hangs | The hub and tunnel are alive. The call reached the bridge, but the Studio stdio child is stuck or the old Studio connection is gone. | Fully close Studio. Stop every bridge terminal and the hub. Open Studio again, start the hub, then start one bridge per window. |
| The call stops at a 20 s timeout | A call did not finish inside the 20 s limit. Studio or its old MCP child was stalled. Raising the timeout does not repair the old child. | Close Studio and restart the whole Studio-side stack: Studio, each bridge window, then the hub. Retry one call. |
| `MCPError tools/call: {'code': -32603, 'message': 'Client proxy is out of date, restart to update'}` | The hub answers, but Studio's proxy child is old compared with the Studio install or window. Our Python hub and bridge are not the old side. | Fully close Studio. Stop and restart every `studio_hub.py start` terminal, then the hub, so each bridge starts a fresh `mcp.bat`. If it still says out of date, update Roblox Studio and reopen it. |

## 4. Restart the hub and bridges on Windows

Run these from the `mini-me` folder in PowerShell. Keep each terminal open.

1. **Close Studio first.** Save what you need, then fully close Roblox Studio. This ends the old
   Studio-side MCP server and proxy.
2. **Stop each bridge.** Go to every terminal that runs `studio_hub.py start` and press `Ctrl+C`.
   Wait until it prints `stopping` or returns to the prompt. Do not leave an old bridge running.
3. **Stop the hub.** Go to the terminal that runs `studio_hub.py hub --tunnel` and press `Ctrl+C`.
   Wait for `hub: stopped`. The old public URL is now dead.
4. **Start the hub again:**

   ```powershell
   cd C:\path\to\mini-me
   py -3 scripts\playtest\studio_hub.py hub --tunnel
   ```

   If the public URL changed, save the new `ROBLOX_MCP_BRIDGE_URL` in Freebuff under
   Settings → Project settings → Secrets. Do not change `ROBLOX_MCP_BRIDGE_TOKEN`.
5. **Open Studio and start one bridge per window.** Turn on
   **Assistant → MCP Servers → Enable Studio as MCP server**. Then run this in a separate
   terminal for each open Studio window:

   ```powershell
   cd C:\path\to\mini-me
   py -3 scripts\playtest\studio_hub.py start
   ```

   Wait for `STUDIO SESSION READY` and leave that terminal open.
6. **Check the sessions:**

   ```powershell
   py -3 scripts\playtest\studio_hub.py sessions
   ```

   Expect one line per open Studio window. Then make one small tool call.

## 5. Check the hub, bridge and proxy versions

**Repo versions (the two Python servers and the MCP client):**

```powershell
Select-String -Path scripts\playtest\studio_hub.py,scripts\playtest\mcp_http_bridge.py,scripts\playtest\studio_mcp_capture.py -Pattern 'server_version =|DEFAULT_PROTOCOL|clientInfo'
```

**HTTP server headers (hub and bridge, no token needed for the header):**

```powershell
curl.exe -sI http://127.0.0.1:8788/health
curl.exe -sI http://127.0.0.1:8787/health
```

Expect `Server: StudioHub/1.0 ...` from the hub and `Server: StudioMCPBridge/1.0 ...` from the
bridge. If the tunnel or hub is not running, the first command cannot connect.

**Studio-side proxy version (on the Windows PC with Studio installed):**

```powershell
Get-Content "$env:LOCALAPPDATA\Roblox\mcp.bat"
Get-Process StudioMCP -ErrorAction SilentlyContinue | Select-Object Id, Path
Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions" -Recurse -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -in 'RobloxStudioBeta.exe','StudioMCP.exe' } |
  Sort-Object LastWriteTime -Descending |
  Select-Object -First 6 FullName, @{n='FileVersion';e={$_.VersionInfo.FileVersion}}, @{n='ProductVersion';e={$_.VersionInfo.ProductVersion}}
```

The `mcp.bat` file shows which helper Studio starts. The process line shows which copy is running
now. The version table shows whether the running copy matches the latest Studio install. If the
running `StudioMCP.exe` path is an older version folder than the newest `RobloxStudioBeta.exe`,
close Studio, stop and restart the bridge windows and hub, and let Studio update.
