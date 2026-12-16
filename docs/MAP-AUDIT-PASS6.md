# MAP-AUDIT-20 pass 6 plan (2026-12-16)

**Status: STARTED; NO ROUND IS DONE.** Pass 5 closed at 20 attempted rounds: round 1 skipped in Boofy's read-only `GuidanceHud` and `FieldBag`, rounds 2 to 20 fixed with tests only, 0 done, 0 real Play frames. Pass 6 round 1 (TravelDoors watcher guard) is fixed with tests only; rounds 2 to 20 are `PLANNED`.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | A second `Doors.start` reconnects `TeleportInitFailed`, `PlayerRemoving` and `PlayerAdded` arrival watchers, so retries and arrivals can run twice. | `server/TravelDoors.luau` | code test starts three times and sees one handler per signal; Studio Play frame after a restart. |
| 2 | `MiningService.start` wires prompts only for direct children of `BETA_Nodes`, so seams in VillageCavern Tier folders or W02/W03 spots have no prompt trigger. | `server/MiningService.luau` | code test builds seams outside `BETA_Nodes` and checks prompt wiring; Studio Play frame of a map seam prompt. |
| 3 | `Seams.seamBox` and `PhysicalMining.seamBox` use position +/- half size, so a rotated seam is measured by an axis-aligned box that no longer matches its face. | `shared/Seams.luau`, `server/PhysicalMining.luau` | code test rotates a seam and checks box, top and face point track its corners; Studio Play hit frame. |
| 4 | `CreatureShells` needs a `Body` plus a part named `Head` or `Crest`, so a creature with another head part name never gets a neck pivot. | `server/CreatureShells.luau` | code test with alternate head part names builds a NeckPivot; Studio Play frame of a W03 creature turning. |
| 5 | The beetle kind maps to `RockBeetle` in `CreatureIdle` and `CreatureShells` but to `GeodeGrub` in `CreatureLife`, so one creature is counted and driven as two kinds. | `server/CreatureLife.luau`, `server/CreatureShells.luau`, `client/CreatureIdle.luau` | code test with a `Kind = "beetle"` creature sees one kind name in all three modules; Studio Play creature frame. |
| 6 | `Save.load` still builds and pushes a blank profile after a DataStore load failure, so the player sees zero Shards, Glimmer, cores and pick while saving is blocked. | `server/Save.luau` | code test fails `GetAsync` and sees the failure state instead of a zeroed profile; Studio Play join frame. |
| 7 | `QualityClient.panelWidth` falls back to 1280 and its settings row listens only to the load-time camera, so 320 px phones get a clipped panel or no reflow. | `client/QualityClient.luau` | code test nil camera and camera swap keep the panel inside 320 px; Studio Play frame at 320 px. |
| 8 | `MineLifeClient` pickup hint width falls back to 1280 and captures `hintCamera` once, so the hint is 360 px wide on a 320 px phone and never reflows. | `client/MineLifeClient.luau` | code test nil camera and camera swap keep the hint inside 320 px; Studio Play frame at 320 px. |
| 9 | `PickaxeJuiceClient` rare-drop banner width falls back to 1280 and its camera is load-time only, so a 520 px banner runs off a 320 px phone. | `client/PickaxeJuiceClient.luau` | code test nil camera and camera swap keep the banner inside 320 px; Studio Play frame at 320 px. |
| 10 | `GirlCardsClient.layoutFilters` connects `ViewportSize` only to the camera present inside `task.spawn`, so a late or replaced camera never re-layouts the filter grid and scroll box. | `client/GirlCardsClient.luau` | code test nil camera then camera swap reflows the filters and scroll box; Studio Play frame at 320 px. |
| 11 | `WorldMotion` captures `camera` once at module load, so a nil or replaced camera leaves culling distance measured from the origin instead of the player. | `client/WorldMotion.luau` | code test assigns a camera after load and checks culling uses its position; Studio Play frame in the town. |
| 12 | `UltimateBar` writes the outcome into `label.Text` in `done`, but the 0.2 s `draw` tick overwrites it with the current label almost at once. | `client/UltimateBar.luau` | code test sets an outcome then runs a draw tick and sees the outcome stay; Studio Play frame of an ultimate finish. |
| 13 | `UltimateCinema` watchdog has no play token, so an earlier cinematic's watchdog can finish a later cinematic early and restore the camera. | `client/UltimateCinema.luau` | code test starts A, ends A, starts B, flushes A's watchdog and sees B still playing; Studio Play frame. |
| 14 | `Guidance.award` marks `awarded[index] = true` before checking the Wallet result, so a refused Glimmer reward is never retried or reported. | `server/Guidance.luau` | code test refuses `Wallet.add` and sees the step not marked awarded; Studio Play step reward frame. |
| 15 | `Guidance.payDaily` marks `slot.paid = true` before knowing `deepWell()` is present, so a missing well saves the daily slot paid with no Shard reward. | `server/Guidance.luau` | code test with no well keeps the slot unpaid, then pays once with a well; Studio Play daily task frame. |
| 16 | `Guidance.sweepCheck` walks only direct children of `BETA_Nodes`, so seams under VillageCavern Tier folders or W02/W03 never count toward `CLEAR A WHOLE TIER`. | `server/Guidance.luau` | code test marks all seams outside `BETA_Nodes` spent and sees the daily count reach 1; Studio Play frame. |
| 17 | `Claim.collect` sets `plot.pending = 0` before `pcall DeepWell.addDust` and ignores the result, so a failed dust payout silently clears the pending balance. | `server/Claim.luau` | code test fails `addDust` and keeps or restores pending; Studio Play claim collect frame. |
| 18 | `Claim.payTrickle` ignores the `pcall DeepWell.addDust` result, so a failed trickle payment is neither paid nor put back into `plot.pending`. | `server/Claim.luau` | code test fails `addDust` and sees pending grow by the unpaid amount; Studio Play claim frame. |
| 19 | `SeamRush.CoreReward` inserts the heavy core straight into `Save.profile(player).cores`, bypassing `MiningService.cores` normalization and the 24-core cap, so a full bag can get a 25th core. | `server/SeamRush.luau` | code test gives a full bag a heavy core and sees refusal/cap of 24; Studio Play rush reward frame. |
| 20 | `SeamRush.paid` sets `RushPaid = true` before `pcall DeepWell.addDust` and ignores the result, so a failed payout blocks the triple Shards forever. | `server/SeamRush.luau` | code test fails `addDust` twice and sees the seam can pay again; Studio Play rush payout frame. |

## Pass 6 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: TravelDoors now binds TeleportInitFailed, PlayerRemoving and PlayerAdded arrival watchers once behind watchersBound/arrivalBound, so repeated Doors.start does not double retries or arrivals. | `test_map_pass6_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: MiningService.start now wires existing prompts on every seam from Shared.Seams.all with the BETA_Nodes fallback, keeps the HG_MinePrompt duplicate guard and reports the wired count. | `test_map_pass6_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: Both seamBox functions now expand all eight world-space corners via CFrame:PointToWorldSpace and keep the old axis-aligned path only for shims without usable CFrame; top and face points match the rotated corners. The box is still axis-aligned around the corners, not an oriented box. | `test_map_pass6_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: CreatureShells now finds head pieces by fallback names (Skull, Muzzle, Snout, Beak, Face, Jaw, Mouth, Horn, Tusk, Mandible, Frill, Eye) and includes Antenna in the head pieces moved onto NeckPivot, so creatures with alternate head names or only eyes get NeckPivot and HeadTurn. | `test_map_pass6_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: CreatureShells and CreatureIdle now map beetle and rockbeetle to GeodeGrub, matching CreatureLife; CreatureLife needed no edit. | `test_map_pass6_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: Save.load now sets s.loadFailed on a failed or missing-store load, marks HG_SaveState unavailable, shows a Save unavailable toast, skips pushProfile and refuses later Save.push for that session. | `test_map_pass6_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: QualityClient.panelWidth now falls back to 320; bindCamera tracks CurrentCamera, disconnects the old ViewportSize listener, and reflows the settings row at load and on camera swaps. BUCK's LUAU-LSP paintRow hoist in the same file is kept. | `test_map_pass6_round7` 3 pass; no Studio Play frame. |
| 8 | VERIFIED test-only: Already fixed on origin/main by pickaxe pass 2 round 1 commit 734d35f: MineLifeClient uses a 320 fallback and bindHintCamera tracks CurrentCamera and disconnects the old listener. No source edit in this round; 3 tests now pin the fix. | `test_map_pass6_round8` 3 pass; no Studio Play frame. |
