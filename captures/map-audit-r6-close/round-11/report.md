# BETA map audit round 11 of 20

Place: 102583151469622 (BETA only). Hollow Lanterns and Lost Meridian not touched. Not published.

## Save
- Saved once through `save_place` as version **778** (from v777).
- ACK: location TeamCreate, status Saved, version 778, message "Saved to Roblox."
- Published stays version 681; nothing published.
- Lock taken 2026-12-17 01:17 UTC; released 2026-12-17 01:34 UTC.

## Fixed
1. Sunlit edge dark samples at z550: added `HG_Town_G0.HG_SunlitQuarter.HG_Round11_Fill.R11_Fill_1` at (4037,-114,550), PointLight B1.4 R60. Play dark samples Sunlit 2/132 -> 0/132 (avg 0.875 -> 0.902).
2. Waterfall cliff/ceiling dark samples at z3140: added `HG_Caves.HG_Waterfall_Cave.HG_Round11_Fill.R11_Fill_1` at (6200,40,3135) B1.4 R45 and `R11_Fill_2` at (6170,34,3135) B1.4 R45. Play dark samples Waterfall 3/63 -> 0/63 (avg 0.737 -> 0.833).
3. FieldBag shop price row: live `StarterPlayer.StarterPlayerScripts.FieldBag` cost string changed from `" Shards\n+ "` to `" Shards + "`; added `price.TextScaled=not owned and glimmer>0` and `price.TextTruncate=Enum.TextTruncate.None`. Play check: Stone Pickaxe price label text `250 Shards + 20 Glimmer`, TextScaled true, TextFits true, trunc None, size 90x24.
4. Save.leave binding: live `ServerScriptService.BetaServer.Save` now binds `Players.PlayerRemoving:Connect(function(player) Save.leave(player) end)` before `return Save`; Boot already binds `Save.leave(player)`; Save.leave guard `s.closing` makes duplicate calls safe. Repo `projects/hidden-gems-beta/src/server/Save.luau` already has `Save.bindLeave()` binding.
5. Waterfall look in Play: Springveil Falls checked in Play; 107 beams (32 Braided runoff + 75 Flowing whitewater) and 480 water sheets form a continuous glassy cascade with whitewater streaks; no gaps or black faces seen. No waterfall visual fix needed.

## Audit
- Final Play on saved v778: lights 1009 total / 934 on / 75 off; PointLight shadows 0; SpotLight shadows 2 (`HG_Town_G0.D8_DescentGate.GateArch`, `HG_DeepCavern.ShaftLight`); parts 31,794 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107; signs 413 GUIs / 275 labels / 0 empty / 0 disabled; prompts 114 total / 106 enabled / 8 disabled (2 legacy travel + 6 offline shard pads); dark samples Sunlit 0/132 avg 0.902, Waterfall 0/63 avg 0.833, Plaza 0/55 avg 0.868; errors only DataStore StudioAccessToApisNotAllowed.
- No new critical, gameplay, navigation, visual, polish or performance fault found. The 44 attachments whose parent is not a BasePart are normal rig `JointRotation` attachments under rig attachments; the one enabled PointLight at brightness 0 is the FireFly template driven by GlowScript; no bad beams, bad lights or empty prompts.

## Checks
- Edit readback before save: FieldBag price string true, Save binding true, Round11 fills 3 (Sunlit 1, Waterfall 2).
- Play on saved v778: numbers above.
