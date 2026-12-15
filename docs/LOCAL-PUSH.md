# LOCAL PUSH - play our work without a tunnel

**The idea:** the bridge listens on `127.0.0.1:8787` on Master's PC, so a command run there reaches Studio directly. No tunnel, no public link.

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
