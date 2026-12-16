# MAP-AUDIT-R6-CLOSE - Round 1 of 20: Boot, spawn and reachability

**Status: BLOCKED.** This round does not count as done and round 2 does not start.

- Round: 1 of 20
- Focus: boot, spawn and reachability (critical bugs)
- Owner: both (Buffy on the PC; map side Boofy)
- Date: 2026-12-16 07:05 UTC
- Place: BETA `102583151469622`
- Saved version read: `718`, ACK `{"location":"TeamCreate","status":"Saved","version":718,"message":"Saved to Roblox."}`. Published stays `681`. No publish. The save happened before the Play pass; no save was made after Play.

## Whole-map sweep and files inspected

This round started with a real Play pass on saved place `718` and checked boot, spawn, R6 body, look, remotes, runtime travel doors, spawn landmarks and reachability probes. The full whole-map sweep was not completed because Play was stopped under the play-proof timeout rule.

Inspected: place manifest (141 entries), `ServerScriptService.BetaServer.BlockyBody` (place length 9911), `StarterPlayer.LoadCharacterAppearance=false`, `Workspace.StarterCharacter` (7 stock R6 parts), `ReplicatedStorage.Shared.BlockyLook` (created length 960), `StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons` (lines 177/415/598), legacy place-only `StarterPlayer.StarterPlayerScripts.FieldBag` (length 14099), runtime `Workspace.HG_TravelDoors`, `Workspace.HG_SpawnFloor`, `Workspace.HG_Town_G0.HG_Town_G9_Props.HG_Spawn`, `Workspace.VillageCavern`, `ReplicatedStorage` remote folders, and `PathfindingService` probes from the spawn point.

Not completed: town structures, terrain and edges, trees and ground cover, props/lights/signs, W02 and W03 content, HUD interactions, controls/movement, save/load, respawn, actual walked routes, and capture frames.

## Roasted

1. **Old place scripts before sync.** The saved place `v700` held older scripts. The first bundle pushed 30 scripts from head `fb0b18f`; manifest verification then found 5 mismatches (`GearPanel`, `GirlCardsClient`, `CreatureLife`, `CreatureShells`, `BlockyBody`; BlockyBody place was 9911 bytes against the old manifest 6700). The second bundle carried 11 files: 7 new in that bundle and 4 refreshed pushes, for 37 unique scripts total across both bundles. Final manifest verification: 141/141 entries length and CRC matched, 0 missing, 0 bad.
2. **Old BlockyBody dressing check.** The place `BlockyBody` source (9911 bytes) has no `HG_Collar`, `HG_Hair`, `COLOURS`, `WeldConstraint`, `Weld`, or fake-hair code. No removal was needed. `StarterPlayer.LoadCharacterAppearance=false` and `StarterCharacter` holds the 7 stock R6 parts (`Head`, `Torso`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`, `HumanoidRootPart`).
3. **Boot logs.** Server log recorded 3 errors (all Studio DataStore access denials: `HiddenGemsBeta` GetAsync at t=1797403771.561, `HiddenGemsBetaSummon1` GetAsync at 1797403771.56 and SetAsync at 1797403830.189) and the warning `[Save] Studio preview only. Progress is temporary.` Client log recorded 2 warnings: `Infinite yield possible on 'ReplicatedStorage:WaitForChild("GearRemotes")'` (t=1797403782.799) and the same for `GirlCardRemotes` (t=1797403782.802). Both folders were present later: `GearRemotes` 4 children, `GirlCardRemotes` 5 children. The single client log error at 1797403820.674 was our own diagnostic typo (`HeadColor3` on HumanoidDescription), not game code.
4. **Travel prompts and quest prompts.** A 15-stud prompt scan at spawn found only `Accept quest` prompts at `Workspace.VillageCavern.Wayfinding.Quest marker` (11.3 studs) and `Workspace.QuestBoardTap` (8.6 studs); both reported `Enabled=false`. Travel door prompts were not in range and were not captured.
5. **Reachability probes.** `PathfindingService:ComputeAsync` from spawn returned: `QuestBoardTap` Success, 3 waypoints, last `4000, 2, 812.4`; `MineMouth` Success, 76 waypoints, last `4361.5, 1, 875`; `TimberFloor` Success, 73 waypoints, last `4360, 13, 930` (not the target floor y about -35); `HollowDoor` NoPath; `LostDoor` NoPath; `VaultFloor` NoPath. These are probes only, not walked proof.
6. **Play proof stoppage.** Two MCP calls timed out with `AbortError -32001` during the single Play pass. Play was stopped at that point under `docs/PLAY-PROOF-PROTOCOL.md`; Studio not answering for further Play proof in this pass. A diagnostic `MoveTo` test was also cancelled by the live PlayerModule controls, so it is not treated as a game movement fault.

## Fixed

No new place fix was confirmed by round 1 Play, so no post-Play save was made.

Pre-Play job work recorded for completeness:

- Synced 37 unique repo scripts into the place (30 first bundle + 11 second bundle, 4 of them refreshed re-pushes); created `ReplicatedStorage.Shared.BlockyLook` (length 960); final manifest 141/141 length+CRC match.
- `HudButtons` lines 177, 415 and 598 changed from 11 px to 12 px in the place and in repo commit `89de7fb793762dfc7bc80fae8295d30a532d3a7a` (the repo patch went through the temp bundle workflow, 3 additions / 3 deletions).
- `FieldBag.luau` is absent from the repo (`GITHUB_GET_REPOSITORY_CONTENT` 404; manifest has no FieldBag). The legacy place-only `FieldBag` line 179 was changed from `local short=item.price-shards` to `local short=math.max(0,item.price-shards)+math.max(0,(tonumber(item.glimmer) or 0)-liveGlimmer())`; its line 190 cost string already shows `Shards` and `+ N Glimmer` when Glimmer is above zero. This change was not committed to repo because no repo file exists.
- Scope tension: `docs/MAP-AUDIT-R6-CLOSE.md` lists `HudButtons` and `FieldBag` among Boofy's 13 read-only files, while direct job item 3 ordered these HUD edits. The HUD edits were made as ordered; no other listed file was touched. `evidence.json` records `read_only_files_touched: true` with this explanation.

## Verified

- Place `102583151469622` loaded in Play with 1 player, `game:IsLoaded() == true`, and PlayId matching the target.
- Spawn read after 8 s: HumanoidRootPart `(4005.97, 5.02, 816.52)`, rig type `R6`, Humanoid health `100`. Settled standing position read later: `(4005.54, 4.01, 816.52)`; downward raycast hit `Workspace.HG_Town_G0.HG_Town_G9_Props.HG_Spawn` at y `2.00`, distance `2.01` (HRP y 4.01; body feet on top y 2.00). `HG_SpawnFloor` is at `(4000, 1.5, 812)` size 12 x 1 x 12; `HG_Spawn` is at `(4000, 1.5, 812)` size 16 x 1 x 16.
- R6 body at spawn: 7 body parts (`Head`, `Torso`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`, `HumanoidRootPart`). Applied HumanoidDescription showed Shirt `4047884046` and Pants `398633812` (repo BlockyLook catalog IDs), plus HairAccessory `376548738`, FaceAccessory `376526673`, and existing character accessory instances `BrownCharmerHair`, `light_fae`, `VarietyShades02`, and 3 `CharacterMesh` objects from the player's own description. Rig type was `R6`.
- Runtime travel door models exist in `Workspace.HG_TravelDoors`: `Door_HollowLanterns` at `(4022.0, 0.6, 802.0)` (14 parts incl. `Rift` at `(4022, 5, 802)` and `Sill` at `(4022, 0.8, 802)`) and `Door_LostMeridian` at `(4022.0, 0.6, 816.0)` (14 parts incl. `Rift` at `(4022, 5, 816)` and `Sill` at `(4022, 0.8, 816)`). Prompts were not observed.
- Remotes present at later client read: `ShopRemotes` 6 children, `GearRemotes` 4 children, `GirlCardRemotes` 5 children, `HG_ToolRemotes` 1 child. `TravelPrompts` absent as a named folder.
- Village landmark positions: `VillageCavern.MineMouth` `(4361.5, 8.7, 875.0)`; `Tier_timber` model `(4348.7, -26.2, 931.3)` with `Floor` parts at `(4333, -35, 930)` and `(4360, -35, 930)`; `Tier_dark` `(4348.7, -67.2, 1031.3)`; `Tier_vault` `(4348.7, -105.2, 1141.2)`; `GuideMarker` at `(4006, 16, 812)` with `Column` `(4006, 16, 812)`, `Board` `(4006, 29.5, 812)`, `Ring` `(4006, 4.2, 812)`; `QuestBoardTap` `(4000, 0.6, 812.4)`; `HG_CuttingHouse` `(4148, 16.1, 764)`; `DeepWellPortal` `(4240, 39.5, 800)`.
- Repo checks: `maintain.py --check` exit 1 (Ran 1682 tests in 64.718s, failures=6, skipped=67; all 6 failures are historical `no-heading` commit-rule messages; optional Pillow missing warning); `day_page.py --check` exit 0; `queue_check.py` exit 0; `truth_check.py` exit 0 (`TRUTH OK`, 13 names on place side, 142 scripts in repo, drift 0, place-only recorded 7, missing 0). Full real output is in `checks.log`.
- Respawn and walked reachability were not verified.

## New problems

1. **Round 1 proof is incomplete (BLOCKED).** Two MCP timeouts stopped the Play pass; respawn was not run, walk routes were not completed, and capture frames/stills were not committed. `screen_capture` returned `media omitted: too large to send to Cloud`; `video_capture` completed clip `wob-18996000013.mp4` only at local PC path `C:\Users\Owner\AppData\Local\Roblox\tmp-capture-storage\mcp\44EB2EB5-61E3-4952-B995-4BF5554C52CB\wob-18996000013.mp4`, with no local file bridge to copy it or stills into the repo. No fake frames were added.
2. **Reachability follow-up.** Pathfinding returned NoPath to both `Rift` targets (`Door_HollowLanterns`, `Door_LostMeridian`) and to `VaultFloor`, and its `TimberFloor` path ended at `(4360, 13, 930)` rather than the timber floor near y `-35`. Real walking and ramp checks are needed; not yet classified as blocked routes.
3. **Prompts.** Both `Accept quest` prompts near spawn reported `Enabled=false`; travel door prompts were not captured. Needs round 9/11 verification.
4. **Gate proof gap.** `captures/r6-accept/final-proof.json` named in the start gate is still absent from the repo; R6 remains accepted from the recorded PC-chat report only.
5. **Synced snapshot vs moving main.** The place was synced to `89de7fb`; `main` later advanced to `cb908b` including `68ebef7` (wallet/bag first-spawn counters in Save/Wallet/VillageCavern) which is not synced into the place.
6. **Maintain check red.** 6 historical `no-heading` commit-rule failures remain in `maintain.py --check`; not caused by these HUD edits, but the gate is not green.

## Parked and read-only

Parked work (chibis, all card art, mine interiors including the known mine floor drop near seams, crouch, prone, movement upgrade) was not touched or audited as faults. Boofy's 13 read-only file list was touched only at `HudButtons` and `FieldBag` as ordered by direct job item 3; no other listed file was changed. The remaining read-only files are untouched.

## Status

**BLOCKED.** Required evidence missing: real Play respawn and walked reachability, committed frames/stills, and a green maintain check. Round 1 does not count toward the 20.
