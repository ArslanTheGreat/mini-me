# BETA map audit round 12 of 20 — place 102583151469622

Date: 2026-12-17 (UTC). Lock held by PARTNER (Buffy) from 2026-12-17 01:39 UTC and released 2026-12-17 02:43 UTC.
Only BETA place 102583151469622 was edited and saved. Hollow Lanterns and Lost Meridian were not edited or saved. Nothing was published.

## Saved version

- Saved once through Studio MCP `save_place` as **v781** (ACK: location `TeamCreate`, status `Saved`, version `781`, message `"Saved to Roblox."`; previous saved was v778; Team Create may add intermediate versions).
- `game.PlaceVersion` in Edit still read 755 before and after save; the `save_place` ACK version 781 is the saved version.
- Published version stays **681**; nothing published.

## Fixes saved in v781

1. **Travel door Rift prompt wiring** — `ServerScriptService.BetaServer.TravelDoors`: `Doors.start()` now selects an enabled `TravelPrompt` by scanning `model:GetDescendants()` before the fallback. Before this fix the old legacy `Handle` prompt was disabled but still held `TravelWired=true`, and the live `Rift` prompt was enabled but not wired, so holding Rift did nothing. Live readback: source length 29350, candidate marker present. Repo `projects/hidden-gems-beta/src/server/TravelDoors.luau` synced.
2. **Ore node hits restored** — `ServerScriptService.BetaServer.PhysicalMining`: restored `oreFolder`, `oreModule`, `oreNodeNear` and the branch before `nearestSeam` that calls `OreRevamp.hit` and logs `[Mining] <player> swing at ore node <name>, pick=<n>, spent=<bool>`. Live readback: source length 49810, `oreNodeNear`, `swing at ore node` and `Ore.hit` all present. Repo `projects/hidden-gems-beta/src/server/PhysicalMining.luau` synced.
3. **Round 11 fixes kept in repo source for restore** — `projects/hidden-gems-beta/src/starter/FieldBag.luau` line 190 builds `" Shards + "`, line 195 sets `price.TextScaled`, line 196 sets `price.TextTruncate=Enum.TextTruncate.None`; `default.project.json` maps `StarterPlayerScripts.FieldBag` to `src/starter/FieldBag.luau`. `projects/hidden-gems-beta/src/server/Save.luau` has `Save.bindLeave()` (line 410) binding `Players.PlayerRemoving` (line 421), `Save.bindShutdown()` (line 432) calling `Save.bindLeave()`, and `Save.bindShutdown()` on module load (line 448). Repo round 12 source sync adds these 6 files to origin/main: `Save.luau`, `PhysicalMining.luau`, `TravelDoors.luau`, `default.project.json`, `src/starter/FieldBag.luau`, `scripts/test/test_shop_pickaxe.py`. Static test `python scripts/test/test_shop_pickaxe.py`: 8 tests, 1 skipped (no `luau` binary), exit 0.

## End-to-end gameplay pass in Play

- **Starter rock seam:** 3 hits paid 255 Shards and 20 Glimmer, toast `Found a Tier 1 core (I)`.
- **Ore node swing:** real client single swing logged `[Mining] Kura_YamixX swing at ore node HG_Ore_Shard_04, pick=1, spent=false`, proving the restored branch is used by a real swing. Then a temporary server harness called the live `OreRevamp.hit` across all 72 `HG_Ores` nodes (395 hits; harness destroyed after use): Shards 255 → 783 (+528), Glimmer 20 → 152 (+132), 16 fragments (Ember 3, Tide 3, Verdant 4, Radiant 2, Gale 2, Umbra 1, Waterfall 1), card copies `copy:mica` total 2 (one new) and `copy:wren` total 1; met mica and wren; client log `[Cards] wren ready, chip in the corner, nothing opened over the player`.
- **Deep Well:** stood on the portal step; `Workspace.DeepWellPortal['Portal step'].Summon` opened the Deep Well GUI (`Banner:true`). `DeepWellRemotes.Pull:InvokeServer()` returned `ok=true`, girl `{id="miner", name="Mica Vale"}`, rank `C`, duplicate `false`, refund `0`; Shards 783 → 733 (−50), Lumen 0 → 5, pulls 0 → 1, collection `miner:1`, DustChip.
- **Shop:** FieldBag OUTFITTERS `Card_pick_up` Stone Pickaxe row read `"250 Shards + 20 Glimmer"`, `TextScaled=true`, `TextTruncate=Enum.TextTruncate.None`, pill `BUY`. `ShopRemotes.Buy:InvokeServer("pick_up","buy")` returned `ok=true`, line `"bought Stone Pickaxe"`, pick 1 → 2, Shards 733 → 483 (−250), Glimmer 152 → 132 (−20). After refresh the next card (Copper Pickaxe) read `"650 Shards + 45 Glimmer"`, pill `"167 more"`, wallet `"483 Shards  •  132 Glimmer"`. On saved v781 fresh Play, FieldBag again showed `"250 Shards + 20 Glimmer"`, `TextScaled=true`, `TextTruncate=None`.
- **Travel doors:** both Rift prompts are enabled and `TravelWired=true`; both `Handle_legacy` prompts are disabled. Triggering the Hollow Lanterns Rift prompt in Studio Play actually moved Play to Hollow Lanterns place `107283362385679`; Play was stopped at once and Hollow Lanterns was not edited or saved. Lost Meridian prompt is wired the same way but was not triggered, to avoid touching Lost Meridian.
- **Party and ultimate:** boot logs `[Ultimate] contract live: cut 12, fight 8, cap 100, cooldown 45 s, cinematic 3.5 s` and `[Ultimate] boot started the contract`; party default `mica`, `Cards_met_mica=true`; `SetParty({"mica","wren"})` returned ok and `Cards_party=mica,wren`, restored to `mica`; ultimate attrs charge 12 / max 100 / label `FINAL 12%`, fired 0.

## Audit on saved v781 (fresh Play, full boot)

- Errors: server none (excluding expected `StudioAccessToApisNotAllowed`), client 0.
- Server warnings: `[Save] Studio preview only. Progress is temporary.`, `[DeepWell] load failed for Kura_YamixX; saving is off for this session` (expected Studio DataStore restriction).
- Client warnings: `[HG] link start`, plus `Infinite yield possible on 'ReplicatedStorage:WaitForChild("DeepWellRemotes")'`, `...("GirlCardRemotes")`, `...("GearRemotes")`.
- Parts 31,794 BaseParts; lights 1,009 total / 934 on / 75 off / PointLight shadows 0 / SpotLight shadows 2 / enabled brightness-zero 1; Highlights 83 total / 31 on; beams 107; GUIs 413.
- Prompts 107 enabled / 8 disabled / 0 empty. Disabled: 2 legacy travel `Handle_legacy` prompts and 6 offline `ClaimPlots` collect pads. Nodes 53 children, 52/52 seam prompts ready; ore nodes 72.
- Travel: Hollow Lanterns Rift enabled+wired true, Lost Meridian Rift enabled+wired true; both `Handle_legacy` disabled.

## Open audit items (not fixed this round)

1. Root `ServerScriptService.TravelDoors` legacy Script is still enabled and builds the old `Handle` doors first; `BetaServer.TravelDoors` adopts the doors and replaces them with Rifts about 17 s into boot. Works after adoption, but early boot shows old Handle prompts.
2. Client boot logs three non-fatal `Infinite yield possible` warnings for `DeepWellRemotes`, `GirlCardRemotes`, `GearRemotes`; all recover and work.
3. 15 pooled `Workspace.HG_HitPool.Chip` parts at `Transparency=1` keep `CastShadow=true` at boot (minor visual/performance note).
4. Shop purchase and Deep Well pull were checked through their server remotes; a VIM mouse click on the 3D Buy button and 72 client-side ore swings were not simulated. Bulk ore checks used the live `OreRevamp.hit` module through a temporary server harness after one real client swing proved the `PhysicalMining` branch.

Proof files: `captures/map-audit-r6-close/round-12/report.md`, `evidence.json`, `checks.log`.
Round 12 DONE; round 13 not started.
