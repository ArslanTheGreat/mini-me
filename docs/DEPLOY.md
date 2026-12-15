# The deploy: the repo against the place

`tools/deploy.py` walks `projects/hidden-gems-beta/src` and maps every `.luau` file to its place path.
There is no hand-written list. Each folder name matches `projects/hidden-gems-beta/default.project.json`;
`scripts/test/test_project_tree.py` guards that they agree.

| repo folder | place folder |
| --- | --- |
| `projects/hidden-gems-beta/src/shared` | `ReplicatedStorage.Shared` |
| `projects/hidden-gems-beta/src/server` | `ServerScriptService.BetaServer` |
| `projects/hidden-gems-beta/src/client` | `StarterPlayer.StarterPlayerScripts.BetaClient` |

Every `.luau` file under those folders is walked by `list` and `check`. `push` writes **only the changed
files named on the command line**; it refuses an empty list or an unknown name. A file with no script
to land in is **named and the push stops**; nothing is invented. See `docs/SAVE-SAFETY.md`.

## Steps from a fresh clone

Run every command from the repo root (the folder that holds `Makefile`).

1. Install the build tool. Binaries are not committed; `.tools/` is ignored:
   `bash scripts/setup_tools.sh rojo`
2. Build the place from the project file:
   `mkdir -p build && (cd projects/hidden-gems-beta && ../../.tools/rojo build default.project.json -o ../../build/hidden-gems-beta.rbxlx)`
   This writes the place file build/hidden-gems-beta.rbxlx (about 1.27 MB). It needs only
   `projects/hidden-gems-beta/default.project.json` and the `projects/hidden-gems-beta/src` folder, so a
   clean copy of those two builds the same place. It holds `ReplicatedStorage.Shared` (31 scripts),
   `ServerScriptService.BetaServer` (62) and `StarterPlayer.StarterPlayerScripts.BetaClient` (33).
3. List the file-to-place mapping. This step needs no Studio:
   `python3 tools/deploy.py list`
4. Open the place in Studio, in Edit mode, and set the two bridge variables in the environment:
   `ROBLOX_MCP_BRIDGE_URL` and `ROBLOX_MCP_BRIDGE_TOKEN`.
5. Push only the files the build chat changed this pass, by exact name (replace the example
   `projects/hidden-gems-beta/src/shared/PickaxeClip.luau` with the changed list):
   `python3 tools/deploy.py push projects/hidden-gems-beta/src/shared/PickaxeClip.luau`
   `tools/deploy.py push` and `tools/beta_push.py` refuse an empty list and match exact names, never a
   substring or the whole folder. Never push a file this pass did not change.
6. Gate the save:
   `python3 tools/deploy.py check`
   It hashes each repo file and the place script's `Source` with sha256 and prints one row per file:
   **same** or **different**. It exits 1 while any row differs.
   **Refuse the save while any row says different.** A place that is not the repo is not evidence of
   anything. A place-only script or a newer place copy shows as different until the build chat
   reconciles it; never fix a difference by pushing a file this pass did not change.
7. Optional: write the hash table into this file:
   `python3 tools/deploy.py check --doc`
   It rewrites this whole file with the table; run it only when you mean to replace these steps.
8. Optional: the finishing window, one pass with no judgement calls:
   `python3 tools/finish_repair.py`
   It checks every hash first and stops on any difference; it refuses to run while `SAVE-LOCK.md` names
   another holder; it never publishes.

A diff of part counts cannot see a script version; a hash of the source can. That is why the gate is a
hash and not a count.

## The nine adopted files - do not clean them up

These nine were edited live in the place on 13 Dec 2026 and copied back into the repo. The place is the
truth for them.

| file | place path | what it does |
| --- | --- | --- |
| `projects/hidden-gems-beta/src/shared/CardArt.luau` | `ReplicatedStorage.Shared.CardArt` | the gem girl card's art: plate, colours and name lettering |
| `projects/hidden-gems-beta/src/shared/Pickaxe.luau` | `ReplicatedStorage.Shared.Pickaxe` | the pickaxe tool and its grip joint (the swing is PickaxeSwing's alone) |
| `projects/hidden-gems-beta/src/server/Claim.luau` | `ServerScriptService.BetaServer.Claim` | the first-claim panel: which claim is open, who holds it, when it pays |
| `projects/hidden-gems-beta/src/server/GirlCards.luau` | `ServerScriptService.BetaServer.GirlCards` | the server side of the gem girl cards: worth and what a pull gives |
| `projects/hidden-gems-beta/src/server/NpcTalk.luau` | `ServerScriptService.BetaServer.NpcTalk` | the talk box's server side: what an NPC says, in order, and what a line unlocks |
| `projects/hidden-gems-beta/src/client/HudClient.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.HudClient` | the HUD wiring: which panel is up and what a button does |
| `projects/hidden-gems-beta/src/client/RushHud.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.RushHud` | the seam-rush HUD: bar, timer and break count |
| `projects/hidden-gems-beta/src/client/TalkBox.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.TalkBox` | the talk box on screen: plate, portrait and the line being typed |
| `projects/hidden-gems-beta/src/client/VillageReveal.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.VillageReveal` | the village reveal: the camera move and fade on first sight of town |
