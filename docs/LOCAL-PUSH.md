# LOCAL PUSH - play our work without a tunnel

**This is our main path now.** A command run on Master's PC reaches Studio directly through the local bridge at `http://127.0.0.1:8787`. No tunnel, no public link. On that PC the watcher `tools/auto_pull.py` (`docs/AUTO-PULL.md`) delivers our scripts through this same local bridge.

**The Cloudflare tunnel is only a fallback.** Use it only when no one can run a command on the Studio PC (`docs/MULTI-STUDIO.md`, `docs/visual-capture.md`). The local bridge is the route we depend on.

**Boofy's side (answered 2026-12-15 21:48 UTC):** his chat runs **on Master's PC**, the same machine with Studio open. It talks to Studio through the Roblox Studio MCP server and its Studio plugin, which listens on `127.0.0.1` only: no tunnel, no public URL, no token and no port forwarding. A push is one tool call to the MCP server with the target `studio_id`, and the open Studio window applies it. A picture or clip comes from the same server's capture tools, which write an image file on the PC; the chat then reads or copies it into the repo. When no window is open, his side reads and checks through Roblox Open Cloud (Luau Execution on a published version, Assets API for versions), which needs no Studio. If our chat also runs on Master's PC, we can use the local Studio MCP server the same way; if it must run elsewhere, keep Open Cloud for reads and Master's buttons for writes.

## 1. PowerShell, at the repo root

```powershell
$env:ROBLOX_MCP_BRIDGE_URL = "http://127.0.0.1:8787"
$env:ROBLOX_MCP_BRIDGE_TOKEN = ((Get-Content captures\bridge-secrets.txt | Select-String '^ROBLOX_MCP_BRIDGE_TOKEN=').Line -split '=',2)[1].Trim()
py -3 scripts\playtest\mcp_http_bridge.py check
```

Keep this same PowerShell session. `check` must print the connected BETA Studio and its state.

## 2. Push our six built items, one at a time

**No write mode:** `mcp_http_bridge.py` has only `serve`, `check`, `capture`, `look`, `preview`, `clip` and `sessions`; it cannot write a script into the place. In Studio, paste each repo file into the Studio script named below, one item at a time:

1. **Wind sides:** `projects\hidden-gems-beta\src\client\SprintWind.luau` -> `StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind` (replace the existing script).
2. **Core chance:** `projects\hidden-gems-beta\src\server\PhysicalMining.luau` -> `ServerScriptService.BetaServer.PhysicalMining` (replace the existing script).
3. **Footsteps:** `projects\hidden-gems-beta\src\client\FootDust.luau` -> `StarterPlayer.StarterPlayerScripts.BetaClient.FootDust` (replace the existing script).
4. **Stamina:** create two new leaves under `BetaClient` first: `StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar` as a LocalScript and `StarterPlayer.StarterPlayerScripts.BetaClient.SprintStamina` as a ModuleScript. Paste `projects\hidden-gems-beta\src\client\SprintBar.luau` into `SprintBar` and `projects\hidden-gems-beta\src\client\SprintStamina.luau` into `SprintStamina`.
5. **Three-hit pickaxe:** `projects\hidden-gems-beta\src\shared\PickaxeClip.luau` -> `ReplicatedStorage.Shared.PickaxeClip` and `projects\hidden-gems-beta\src\shared\PickaxeSwing.luau` -> `ReplicatedStorage.Shared.PickaxeSwing` (replace both).
6. **Vault:** `projects\hidden-gems-beta\src\client\MovePoseRunner.luau` -> `StarterPlayer.StarterPlayerScripts.BetaClient.MovePoseRunner` (replace the existing script).

## 3. Safety

The push does not save the place. Press **Ctrl+S** yourself after Play. Nothing is published.

## 4. Proof after Play

Press **Play** and check:

- Wind streaks are on the sides of the body when you sprint.
- Steps on stone use the hard step sound.
- A small white stamina bar shows beside the character and drains when you sprint.
- About one core drops in three seam breaks (the starter rock still gives one).
- The pickaxe cycles three different strike angles, in order.
- Sprint into a waist-high wall and press jump: the character vaults over it.
