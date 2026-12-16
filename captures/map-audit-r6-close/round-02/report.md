# Map audit round 2 of 20: First-minute critical path

- Place: BETA `102583151469622`. Start place version read: `746`. Saved version after the movement fix: `750` (ACK `{"location":"TeamCreate","status":"Saved","version":750,"message":"Saved to Roblox."}`). Saved once through `save_place`; published: no; published stays `681`.
- Repo base: `485307a` (origin/main with the PARTNER lock commit). The fix and proof text land on origin after the save.
- Lock: PARTNER (Buffy), taken `2026-12-16 11:25 UTC` on origin before any place edit; released in `SAVE-LOCK.md` after save and proof; not published.
- Status: **DONE**. The spawn-to-StarterRock route walks under normal gameplay scripts after fixing the one client script that pinned the player to spawn.

## Roasted (code read before edits; what was truly broken vs fine)

1. **Movement stall root cause found and fixed: `WorldMotionClient.luau` pinned the player's own `Head` to spawn every 0.12 s.**
   - `addPart` accepted any BasePart named `Head` in a Model that was not a creature name (`not isCreatureModel(d.Parent)`) as a `"cast"` moving part. The player character model `Kura_YamixX` matched, so the local client's own `Head` was collected with `base = part.CFrame` at collect time (spawn).
   - Its `Heartbeat` tick then wrote `p.CFrame = m.base * CFrame.Angles(0, math.rad(s * 7 * m.amp), 0)` on that Head every `TICK = 0.12` s. The Head is connected to Torso and HumanoidRootPart by Motor6D (`Neck`, `RootJoint`); writing the Head CFrame back to spawn each tick dragged the whole R6 rig back to the captured spawn x/z.
   - The other client scripts were checked: only `PlayerMoves` writes root CFrame for parkour climb/vault (inactive at rest: `HG_Climb=false`, `HG_ParkourMode=ground`), `MovePoseRunner` writes root `AlignOrientation` (AutoRotate off, turn only), and no other client script writes root CFrame, Position, Anchored, WalkSpeed or AssemblyLinearVelocity. `ServerGuard`/`BlockyBody` do not write root every frame and disabling all client LocalScripts removed the pin; disabling only `WorldMotionClient` removed it too.
2. **What the stall was not (measured on saved v746 before the fix):**
   - Before `Humanoid:Move`: WalkSpeed `18`, MoveDirection `[0,0,0]`, root Anchored `false`, AssemblyLinearVelocity ≈ `0`, AutoRotate `false`, seated `false`, PlatformStand `false`, state `Running`, Wood Pickaxe equipped (grip + handle true), root mass `12.6`, no anchored body parts, 11 joint/weld entries, PlayerModule absent.
   - `Humanoid:Move(target,false)` once: moved `0.087` studs in 2 s; MoveDirection became `0`, velocity `0`; WalkSpeed stayed `18`, Anchored stayed `false`.
   - `Humanoid:Move` called every RenderStepped for 2 s: moved `2.034` studs at the end; MoveDirection stayed `[0.996,0,0.0928]`, velocity stayed ~`16-17`, WalkSpeed `18`, Anchored `false`, but the root oscillated/snapped between ~`3996.3` and ~`3999.1`.
   - `Humanoid:MoveTo(target)`: moved `0.031` studs; MoveDirection `0`, velocity `0`, WalkSpeed `18`, Anchored `false`.
   - Frame trace with all scripts on (28 frames / 1.6 s): root cycled forward then snapped back near `(3996.27, 5.01, 817.11)` every few frames while velocity stayed positive `16-17`. Teleporting the root away from spawn reverted within 0.1-0.4 s (root back near `(3997.23, 5.04, 817.28)`, Head back to its spawn point).
   - Answer to which failure it was: **not** speed set to 0, **not** root Anchored, **not** velocity zeroed each frame. Continuous Move kept velocity and MoveDirection. The Move/MoveTo call "never took" because the pin dragged the rig back to spawn, and the single-call MoveDirection cleared as the Humanoid settled. The exact owner is the `Head.CFrame` write in `WorldMotionClient`, not the server or body mass/anchor.
3. **Bisection of the active client LocalScripts (44 unique runtime paths; 49 runtime LocalScripts enabled at fresh spawn in the final Play):**
   - All 44 active client LocalScript paths disabled: body walked monotonically (7.67 studs, 0 snaps) and root stayed at the teleport target; pin gone.
   - Disable `0-21` (first half): pin still present (root back near spawn) -> culprit in `22-43`.
   - Disable `22-32`: pin still present -> culprit in `33-43`.
   - Disable `33-37`: pin still present -> culprit in `38-43`.
   - Disable `38-40` (`WorldMotion`, `WorldMotionClient`, `OreTeamInput`): pin gone, root stayed at `(3990.0, 6.04, 800.0)` (target x/z).
   - Single-script confirmation: all scripts on -> after teleport root stayed at spawn `flat2=18.16`, Head stayed at spawn `headFlat=0.02`; disable only `WorldMotionClient` (index 39) -> root stayed at target `flat2=0.42`, Head moved with it `headFlat=15.90`. Culprit named: `WorldMotionClient`.
4. **Earlier round-2 server fixes on v746 remain fine.** UltimateBoot early ServerGuard start; ServerGuard idempotent start, 16x16 `HG_SpawnFloor`, 10 s leg-collider watcher; BlockyBody restores leg colliders after `ApplyDescription`; fresh spawn on plate y~5, R6, legs collide, 3 real tool clicks break StarterRock, core TakePrompt/take and quest advance verified.

## Fixed (files)

- `projects/hidden-gems-beta/src/client/WorldMotionClient.luau` (only game file changed this pass): in `addPart`, the Head branch now requires `not d.Parent:FindFirstChildOfClass("Humanoid")` before collecting a Head as a moving cast part. Humanoid player and NPC rigs own their parts; non-Humanoid Head models still nod. A 2-line comment records why.
- `SAVE-LOCK.md`: lock taken as PARTNER (Buffy) at 11:25 UTC before the place edit; release note appended after save and proof.
- `captures/map-audit-r6-close/round-02/{report.md,evidence.json,checks.log}`, `docs/MAP-AUDIT-R6-CLOSE.md` round log row 2, `projects/hidden-gems/progress.json`, `BOARD-BUFFY.md` and `BOARD-BOOFY.md` updated after the proof.
- Read-only/parked untouched: none of Boofy's 13 read-only files, chibis, card art, mine interiors, crouch, prone or the movement upgrade was edited or turned on.

## Verified (real Play, real positions and numbers)

- **Studio Edit before save:** place identity `102583151469622|10783977372|HidDen Gems [BETA]`; live `StarterPlayer.StarterPlayerScripts.BetaClient.WorldMotionClient` Source read back `9305` bytes, byte-identical to the fixed repo file; saved once via `save_place` -> ACK location `TeamCreate`, status `Saved`, version `750`, message `"Saved to Roblox."` (from v746; Team Create may have intermediate auto-save versions). Published unchanged `681`.
- **Saved v750 fresh Play (all normal gameplay scripts active):**
  - 49 of 49 runtime LocalScripts enabled; `WorldMotionClient` carries the Humanoid guard; `WorldMotionClient` source length 9305.
  - Start fields: WalkSpeed `18`, MoveDirection `[0,0,0]`, root Anchored `false`, AssemblyLinearVelocity ≈ `0`, AutoRotate `false`, seated `false`, PlatformStand `false`, state `Running`, Wood Pickaxe equipped with grip and handle.
  - Spawn-to-StarterRock walk (scripted `Humanoid:Move` every RenderStepped as in the round 1 route harness, all normal scripts on, Studio-only `HG_Test*` probe blocks set non-colliding as in the earlier play proof):
    - Start root `(3999.363, 5.013, 815.531)`.
    - End root `(4001.667, 5.029, 814.340)`; server endpoint `(4001.664, 5.031, 814.344)`; R6, health `100`.
    - Moved flat `2.593` studs (path length `3.553`, max displacement `3.159`), reached the StarterRock front in `0.458` s, final flat distance to StarterRock Body `4.925` studs, `0` backward snaps, `reached=true`, end WalkSpeed `18`, end Anchored `false`, end state `Running`.
    - Root stayed pinned to nothing after the fix; teleport/pin test with only `WorldMotionClient` disabled and after fix both keep the root at target (previous 0.12 s snap-back gone).
  - Supporting run on the unsaved fixed Studio state: start `(3999.114, 5.016, 808.254)` -> end `(4002.070, 5.033, 809.864)`, moved flat `3.37` studs, reached in `0.254` s, `0` snaps; another run moved `10.637` studs in `2.11` s to the rock and climbed onto its top `(4004.486, 9.025, 813.355)` with the normal parkour climb (end state ground; not a stall).
- **Earlier v746 Play proof still stands:** 3 `tool:Activate()` clicks break StarterRock (hits 1,2,3, Spent=true, shards 255), core `(4006,6.10,814.60)`, TakePrompt enabled `Take core` Q maxdist 12, InputHold Begin/End found+called, toast `Took Tier 1 core (I), 1 cores in the bag`, coreGone true, quest `CUT THE CORE`; quest/board/Rift/Marlow/Sedge/Bram prompt states; pathfinding spawn->Timber Success 33 wps with dy=-19 drop at `(4368,-18,868.5)`.
- **Focused tests on the edit:** `python scripts/test/test_round12_audit.py` Ran 3 OK; `python scripts/test/test_round11_audit.py` Ran 3 OK; `test_all_luau_parse.py` and the gate commands below recorded in `checks.log`.
- **Captures (local disk only, not in origin):** `C:\Users\Owner\Desktop\HiddenGems-Planning\captures\map-audit-r6-close\round-02\round-02-f01.png` (353077 bytes), `round-02-f02.png` (304048 bytes), `round-02-f03.png` (355928 bytes) from v746 proof, plus `round-02-f04-saved-walk.png` (375451 bytes) from the saved v750 walk (character at StarterRock front, HUD quest `BREAK THE GLOWING ROCK`, +250 Shards). No fake frames; binaries are not in origin because there is no binary bridge.

## New problems (for next round / BOARD-BOOFY)

- Round 3 (town structure and collision) has NOT started; it is Boofy's side plus our shared checks.
- Studio-only `HG_TestWall`, `HG_TestBar`, `HG_TestPad`, `HG_TestSlab`, `HG_TestLedge` still stand beside the village spawn in Studio Play; the route proof sets their CanCollide false in Play only (not saved, live servers do not create them).
- The mine-mouth PathfindingService roof/dy=-19 shortcut in the probe remains noted (no production PathfindingService consumer found); physical stairs remain walkable.
- `Accept quest` CoreGui bar is not drawn in headless `screen_capture` stills though prompts are Enabled=true; legacy door `Handle` prompts stay Enabled=false by design while Rift prompts are true.
- The headless route harness uses scripted `Humanoid:Move` because this place's `PlayerScripts` has no `PlayerModule` in Studio Play; no real WASD PlayerModule test was run. The walk was under all normal gameplay LocalScripts active (49/49) and is the same harness used in round 1.
- Real PNG frames remain on the owner PC only (no binary commit bridge); repo proof text records exact local paths and byte sizes.
