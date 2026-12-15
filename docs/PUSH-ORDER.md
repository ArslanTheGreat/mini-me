# PUSH ORDER - four items, one push each
No game code. BETA only. One item at a time, in this order.

## 1. The order

| # | item | source file (under `projects/hidden-gems-beta/src`) | place path | action |
| --- | --- | --- | --- | --- |
| 1 | Wind sides | `client/SprintWind.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind` | Replace the existing script. |
| 2 | Core chance | `server/PhysicalMining.luau` | `ServerScriptService.BetaServer.PhysicalMining` | Replace the existing script. |
| 3 | Footsteps | `client/FootDust.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.FootDust` | Replace the existing script. |
| 4 | Stamina | `client/SprintBar.luau` and `client/SprintStamina.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar` (LocalScript) and `StarterPlayer.StarterPlayerScripts.BetaClient.SprintStamina` (ModuleScript) | Create both new leaves in Studio first. |

## 2. Safe-save gate, in order

1. Take the lock as BUFFY in `SAVE-LOCK.md`: `HOLDER: BUFFY`, with the UTC time.
2. Before snapshot: export scripts and parts into `captures/save-safety/BETA-v<next>-<time>/`; record the part count.
3. Push item 1 only. Read the place script back and compare its hash with the source file.
4. Push item 2 only. Read the place script back and compare its hash.
5. Push item 3 only. Read the place script back and compare its hash.
6. Confirm both new stamina leaves exist; push item 4. Read both scripts back and compare both hashes.
7. Run one Play proof and keep one frame for each proof in section 4.
8. Run `save_place`.
9. After snapshot: record the new part count and script hashes.
10. Run the repo/place check (`scripts/place_scripts.py diff`) and confirm only the named files changed.
11. Release the lock in `SAVE-LOCK.md`.

## 3. Stop rule
If any read-back hash mismatch, any part-count drop that is not explained, or any of Boofy's files changing: stop at that item and do not save. Do not continue and do not fix it in the same pass.

## 4. Proof list for the single Play run

One Play run after all four pushes. Keep one frame each in the repo:

- Bar visible beside the player (`SprintBar`).
- Wind from the sides (`SprintWind`).
- Hard step sound on stone (`FootDust`).
- One core in three breaks (`PhysicalMining`).
- Clean Output (no errors or warnings from these scripts).

## 5. Read-only for us

`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `Guidance`.

Do not edit, replace or push any of these files.
