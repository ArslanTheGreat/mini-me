# RESTORE V650

Master: "anytchanegs boofy made nened to be restored liek his latest one shoudl have all that right including the hud and whatever else we cannto be erasing hard work"

## 1. The list

**I cannot read v650 from this desk.** `captures/save-safety/` is empty and the repo has no v650 export. The build chat must open v650 in Studio and compare it with the live place. Until then, check these by name; **v650 wins on each** unless a later change is named and proven.

| script | path | winner |
| --- | --- | --- |
| `HudLayout` | `ReplicatedStorage.Shared.HudLayout` | v650 |
| `Shop` | `ServerScriptService.BetaServer.Shop` | v650 |
| `Outfitters` | place-only; exact parent from v650 Explorer | v650 |
| `HudNotices` | place-only; exact parent from v650 Explorer | v650 |
| `FieldBag` | place-only; exact parent from v650 Explorer | v650 |
| `BagClient` | `StarterPlayer.StarterPlayerScripts.BetaClient.BagClient` | v650 |
| `HudClient` | `StarterPlayer.StarterPlayerScripts.BetaClient.HudClient` | v650 |
| `HudButtons` | `StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons` | v650 |
| `VillageSnipeHud` | `StarterPlayer.StarterPlayerScripts.BetaClient.VillageSnipeHud` | v650 |

## 2. What Boofy changed in v650

- `HudLayout`: restored the old 140-key API used by HUD, `FieldBag` and `HudNotices`.
- `Shop`: restored its state and the buy delegates to `Outfitters`.
- `FieldBag`: restored `owned`, `canBuy` and `ok`.
- `Outfitters`: restored the action behind the buy path.

## 3. Restore order

1. Take the save lock and back up the live place first: every script plus the part snapshot, per `docs/SAVE-SAFETY.md`.
2. Open v650 with `Window > Version History` → `⋮` → `Open Local Copy`. Copy the exact `Source` of every script that differs. In live Edit mode write only those scripts; recreate missing place-only scripts with the same class, name and parent.
3. Save a new place version. Extract it and run `python3 scripts/place_scripts.py diff --place <live-export.rbxlx> --src projects/hidden-gems-beta/src`. Only the restored names may show `differs`; any other changed script is a fault.
4. Play proof with a clean Output: HUD draws, `HudNotices` shows, `FieldBag` opens, Shop buy works and equips. Stop and start Play once more.

## 4. The risk

Our `projects/hidden-gems-beta/src/shared/HudLayout.luau` is the 13 December copy and `projects/hidden-gems-beta/src/server/Shop.luau` is the 12 December copy. After the restore, sync `src` **from the place** for those two files, or the next save rewrites Boofy's work. Also sync `BagClient.luau`, `HudClient.luau`, `HudButtons.luau` and `VillageSnipeHud.luau` if the diff shows v650 wins them.

## 5. Guard

`HudLayout` and `Shop` join the read-only list in `docs/SAVE-SAFETY.md` until the repo holds Boofy's versions.
