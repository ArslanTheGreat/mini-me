# Map audit round 2 of 20: First-minute critical path

- Place: BETA `102583151469622`. Start place version read: `725`. Saved version after fixes: `746` (ACK `{"location":"TeamCreate","status":"Saved","version":746,"message":"Saved to Roblox."}`). Published: no; published stays `681`.
- Repo base: `d393dcf` (origin/main, fetched during this pass); base at start `72e7ead`, then `6c8b834`.
- Lock: PARTNER (Buffy), taken 2026-12-16 09:36 UTC, released after save; not published.
- Status: **BLOCKED** for one required proof item (walked spawn-to-rock route with all normal scripts active); code fixes and save are done. Do not count this round as fully DONE.

## Roasted (code read before edits; what was truly broken vs fine)

1. **Fresh spawn embedded / blocked (truly broken, fixed).**
   - `ServerGuard.start()` was only reached from `GirlCards.start()` inside `VillageCavern.start()` after many yields. Proof on saved v725: first root `(4004.73,4.01,815.15)` with `plate=nil`; `Humanoid:Move` left it there.
   - The fix started `ServerGuard.start()` early in `UltimateBoot.luau` (guarded, idempotent), but the first fresh Play after that showed the body still could not move: `Left Leg.CanCollide=false`, `Right Leg.CanCollide=false`. Cause: early `ServerGuard.fixRig` set the legs true, then `BlockyBody.dress` yielded on the user-id lookup and `Humanoid:ApplyDescription` reset the limb colliders afterwards. Fixed in `BlockyBody.dress` (restore the two leg colliders after dressing) and in `ServerGuard.fixRig` (watch the first 10 s and restore if cleared).
   - `HG_SpawnFloor` was 12 x 12 while the `SpawnLocation` footprint is 16 x 16; a fresh spawn could land on the uncovered rim. Fixed to `max(12, good.Size.X) x 1 x max(12, good.Size.Z)` (16 x 16).
2. **Legacy door `Handle` prompts `Enabled=false` (fine, by design).** `TravelDoors.luau:243-253` disables `Handle_legacy`; the live prompt is on the Rift. Real Play: Hollow legacy false / Rift true (24.0 studs), Lost legacy false / Rift true (23.5 studs).
3. **`Accept quest` prompt bar missing in stills (prompt itself is fine).** `Guidance` creates enabled prompts; real Play lists `VillageCavern.Wayfinding.Quest marker` `Enabled=true` (4.9 studs) and `QuestBoardTap` `Enabled=true` (6.3 studs). The default Roblox prompt bar is not drawn in headless `screen_capture` frames (CoreGui), not a dead prompt.
4. **Mine-mouth PathfindingService roof/HoleGrid shortcut (not game-code path use; audit note only).** No production `PathfindingService` consumer in `src`. Probe from `(4363,1,868.5)` to `(4368,-18,868.5)` has a 19-stud drop onto `HG_HoleGrid` floor slabs; physical stairs remain walkable. No geometry or nav change made this round.
5. **MineLifeClient combo (fine, one click = one 20-frame swing).** StarterRock takes 3 clicks (`Config.nodes.tutorial.hits=3`); proof shows hits 1, 2, 3 with no extra hit inside a click.

## Fixed (files)

- `projects/hidden-gems-beta/src/server/UltimateBoot.luau`: start `ServerGuard` before waiting on `GirlUltimate`.
- `projects/hidden-gems-beta/src/server/ServerGuard.luau`: idempotent `started` guard; 16 x 16 spawn plate; post-dress leg-collider watcher.
- `projects/hidden-gems-beta/src/server/BlockyBody.luau`: restore `Left Leg` / `Right Leg` `CanCollide` and `CanQuery` after dressing.
- Tests on edits: `test_blocky_body.py` Ran 7 OK; `test_first_two_minutes_audit.py` Ran 7 OK (skipped=4); `test_map_pass2_round1.py` Ran 3 OK.

## Verified (real Play, real positions and numbers)

- **Fresh spawn on fixed Studio Play (before save):** first early sample `plate [4000,2,812]` (top 2), root `(4001.51,5.01,815.97)`, health 100, R6, 22 children. Later spawn samples landed inside the 16 x 16 plate: `(3999.31,5.01,809.93)`, `(4003.58,5.05,815.14)`, `(3998.49,5.05,808.76)`, `(4005.27,5.07,815.21)`. `Left Leg.CanCollide=true`, `Right Leg.CanCollide=true` after the fixes.
- **First minute actions (real Play, latest proof run):** fresh spawn `(3998.49,5.05,808.76)`; 3 client `tool:Activate()` clicks on StarterRock (`(4006,4,812)`) gave hits 1, 2, 3; third click set `Spent=true`, shards `255`; core spawned at `(4006,6.10,814.60)` with `TakePrompt` `Enabled=true`, action `Take core`, key `Q`, max distance 12. `InputHoldBegin/End` on `TakePrompt` returned `found=true, called=true`; after take: toast `Took Tier 1 core (I), 1 cores in the bag`, `coreGone=true`, quest advanced to `CUT THE CORE` with line `Hold CUT at the town bench.`
- **Prompts:** quest marker `Enabled=true` 4.9 studs; board tap `Enabled=true` 6.3 studs; Rift doors true / legacy false as above; Marlow/Sedge/Bram enabled at 233/191/181 studs.
- **Pathfinding probe:** spawn to Timber `Success`, 33 waypoints, drops from `(4363,1,868.5)` to `(4368,-18,868.5)` (`dy=-19`) and `(4335.5,-18,889)` to `(4335.5,-32.25,897)`.
- **Captures (local disk only):** real `screen_capture` PNGs `round-02-f01.png` (353077 bytes), `round-02-f02.png` (304048 bytes), `round-02-f03.png` (355928 bytes) in `C:\Users\Owner\Desktop\HiddenGems-Planning\captures\map-audit-r6-close\round-02\`; not in origin (no binary bridge). Probe frames are also local only.
- **Walked route: BLOCKED / not proven for normal gameplay.** Scripted client `Humanoid:Move` toward a clear spawn-side point moved only 0.09 to 2.8 studs before being pulled back while gameplay LocalScripts were active; disabling all 91 client LocalScripts let the same body walk freely 19.3 studs (`z 808.73 -> 828.00` in 2 s, WalkSpeed 18). This points to a script/physics interaction in the Play harness or movement stack and needs a separate, careful check before claiming the walked route. Do not claim a clean spawn-to-rock walk yet.

## New problems (for next round / BOARD-BOOFY)

- Walked route with normal movement scripts active stalls/reverts (0.1 to 2.8 studs) in Studio Play; with client LocalScripts disabled the same body walks 19.3 studs. Needs isolating (PlayerMoves/parkour probe, MovePoseRunner, default controls) before round 2 can be called DONE.
- Studio-only `HG_TestWall`, `HG_TestBar`, `HG_TestPad`, `HG_TestSlab`, `HG_TestLedge` still stand beside the village spawn in Studio Play and can block scripted straight-line walks; live servers do not create them. Boofy side note: QuestBoard trigger is non-colliding, no physical fix needed.
- Saved version `746` includes the three server fixes; origin/main `d393dcf` has later pass-4 commits not synced into the place (repo main only, no place conflict).
- One `save_place` attempt failed transiently ("Saving to Roblox failed"); retry saved version 746 with ACK above. No publish.
