# Map floor and seam real faults - walk-around pass (2026-12-17)

**Status: `TEST ONLY`.** This cloud chat cannot reach Studio. There are **0 Play frames** and no save or publish for this pass. The fixes are repo-side source fixes in `projects/hidden-gems-beta/src/server` and the shared copies in `projects/hidden-gems/Server`. The TahaLaptop walk-around must confirm them in Play.

Trigger: Master's report that the real map has "floors glitching and many more problems"; Boofy's notes that map fixes were blocked by falling instead of standing on the mine floor near seams, and that the start-rock spark had to move outside the rock.

## What was found and fixed

| # | Area and file | Real fault found | Fix made |
| --- | --- | --- | --- |
| 1 | `FindGround.luau` (BETA + HL/LM copy) | Ground and seam raycasts used the default `workspace:Raycast`, which ignores `CanCollide` and hit queryable decorative seam shards/cut faces. A shard 0 studs from the ray made the check think there was floor. The ledge height was hardcoded to `seam.Position.Y - 6`, putting its top at `seam.Position.Y - 5.2`, below the timber floor top (`-34`) for most seams. Ledge and find steps had `CanQuery=false`, so later checks could not see them. | Added `floorParams` with `RespectCanCollide = true`; seam check excludes the seam model, starts above the published `FloorY` (fallback `seam.Position.Y - 5.2`) and only builds a ledge when no floor is within 3 studs. Ledge top is flush at `floorTop` (`center = floorTop - 0.8`, size 1.6); find steps, lips and ledge are queryable. |
| 2 | `SeamFloor.luau` (BETA + HL/LM copy) | The vertical ray lacked `RespectCanCollide`. The floor part was centered at `hit.Position.Y - 0.2` with size 2, so its top was 0.8 studs above the real tier floor; `Seam landing`, `Seam step *` and `Seam lip` were colliding thin parts laid above/overlapping the floor. The floor had `CanQuery=false`. The module also always rebuilt a 26 x 2 slab over the existing tier floor. | Ray now respects `CanCollide`, excludes the seam model and uses published `FloorY` or the scanned floor top. When an existing floor is within 1 stud of `floorTop`, it logs and returns without stacking a duplicate slab. The one solid slab top is flush at `floorTop` (`center = floorTop - 1.0`, thickness 2); landing, steps and lips are non-colliding, non-queryable trim; the solid floor is queryable. |
| 3 | `VillageCavern.luau` (BETA + HL/LM copy) | Seam `Core` kept default `CanCollide=true` and `Cut face`, `Shard*`, `Crack glow` stayed queryable. Decorative `Sleeper`, `Rail`, `Ore heap`, `Lantern` and `Lantern cage` had collision; `Arena inset` (0.62 thick) overlapped `Arena floor` (0.6 thick) and the violet `Arena rim` was colliding. Surface seams were placed at `ground + (0, 2.2, 0)`, putting rotated bottom shard geometry below ground and leaving no `FloorY` for seam-box/hit checks. | Core, cut face, shards and crack glow are non-colliding, non-queryable and non-touchable. Every seam publishes `FloorY` (`tier.floor`; surface seams overridden to `ground.Y`). Surface seams sit at `ground + (0, 3.4, 0)` with a non-colliding `Base rock` from `ground` to `ground + 2` so the seam box stays above the floor. Sleepers, rails, ore heap, lanterns, arena inset and arena rims are non-colliding decoration; `Arena floor` remains the single solid arena stage slab. |
| 4 | `FloorPatch.luau` (BETA + HL/LM copy) | `hasGround` and the patch loop used default raycasts that counted non-colliding decoration as ground. Newly made `Patch floor` slabs had `CanQuery=false`, so later patch points could not see them and could stack more slabs. | Added a shared `FLOOR_RAY` with `RespectCanCollide = true`; `Patch floor` has `CanCollide=true`, `CanQuery=true`, `CanTouch=false`. |
| 5 | `HoleGrid.luau` (BETA + HL/LM copy) | The 4-stud grid scan and `slabAt` ray used default raycasts, and each made slab had `CanQuery=false`. Later grid points could not see a slab just placed, so 12 x 12 slabs overlapped on the 4-stud grid. | Added `GRID_RAY` with `RespectCanCollide = true`; `Timber floor` / `Tier floor` slabs are queryable and colliding, so later grid points hit the new slab and skip. |
| 6 | `PhysicalMining.luau` `popCore` (BETA + HL/LM copy) | The client `CorePop` spark broadcast `pivot.Position`, the seam pivot inside the rock. The core actually starts at local `(0, 0.5, 1.2)` and tweens to local `(0, 2.1, 2.6)`, outside the rock (for the starter rock, the reported core landing point is around `(4006, 6.10, 814.60)`). | `popCore` computes `local popAt = pivot * CFrame.new(0, 2.1, 2.6)` and broadcasts `popAt.Position` to `CorePop`; the core spawn offset and tween are unchanged, so the spark lands with the core outside the rock. |

## Tests and checks

- New test file: `scripts/test/test_map_floor_faults.py` - **20 tests** covering every fault above and the HL/LM copies. The tests were written first and failed against the old source; after the fixes all 20 pass.
- Focused regression checks: `test_map_floor_faults`, `test_map_pass12_round6`, `test_map_pass15_round4` - 26 tests pass.
- HL/LM copies updated for all six server files; map guards in `VillageCavern.luau`, `SeamFloor.luau` and `HoleGrid.luau` are preserved.
- All modified `.luau` files parse under the repo's Luau parse check. The full suite still reports the unrelated upstream `MovePose.luau` syntax error from movement pass 17 and other outside-stream failures; none is in the 20 map floor tests.
- Not touched: Boofy's 13 read-only files, the 5 protected R6 body/movement files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, other chats' tests. No save, no publish.

## What the TahaLaptop Play walk-around must check

Use the real map place in Play (BETA and the shared HL/LM map places if walked), with output visible if possible, and capture Play frames/video. Do not mark this pass done until real frames exist.

1. **Mine floor near seams (the main Boofy blocker):**
   - Walk the timber tier around `y = -34` along both walls near seams (`x` around `4347` and `4373`, `z` 910 to 950), including the pocket room seams behind `PocketWall`. Stand still, walk, strafe, jump and land right at the seam foot.
   - Check there is no fall-through, no drop to void/respawn, and no jitter or sudden bounce. The floor top must match the tier floor (`-34`), with no raised seam landing/steps/lips in the walkway.
   - Output should show `[Ground] under the timber seam ... floor is Floor at y -34.0` (or the tier floor part) and `[Seam] floor at y -34.0 already under the seam; no extra slab needed`, not a `Seam ledge` being added when the real floor is present.
   - Repeat at dark tier `-76` and vault `-118`, including the stair mouths and pocket seams.

2. **Seam decoration and collision:**
   - Push into the seam cut face, shards, glowing cracks and core on timber/dark/vault seams and the three `VillageOutcrop_*` surface seams near `HG_Spawn` (Wellmouth plaza around `(4000, 0, 812)`). You should walk through/along decorative shards and core without catching on invisible collision, while the cut face still reads as the target.
   - Near the surface outcrops, check the seam is grounded: no shard or seam part below the ground plane, the `Base rock` fills the space under the seam, and no part floats far above the ground. Check the seam hit/chip point is on the visible face, not inside the floor or inside rock.

3. **Decorative floor clutter:**
   - Walk the timber rail/sleeper lane and around the mine cart: rails and sleepers should be visual only, not trip strips; the cart itself stays solid.
   - Walk the vault arena around `stageZ`: `Arena floor` should be one solid stage slab (0.6 above the vault floor, a deliberate short step, no overlap flicker); the inset and violet rims should not collide or z-fight. Check no thin overlapping colliding slab is visible or felt.

4. **Start-rock spark outside the rock:**
   - Break the starter rock at spawn and watch the `CorePop` spark/flash and where the core appears. The spark must be at the core's landing point outside the rock (for the starter rock near `(4006, 6.10, 814.60)`), not hidden inside the starter rock pivot. The core must still be reachable and the TAKE prompt still work.

5. **Patches and routes:**
   - Walk the vault route from the landing `(4376, -113, 1135)` to the vault plinths and across the surface route (`z` 780 to 900 around `y = -18`) where practical. Check no overlapping floor slabs, no z-fighting, no gaps, and no invisible floor from `FloorPatch`/`HoleGrid`.
   - Check the mine mouth and entry stairs from the street down to the timber floor still meet flush with no step lip or fall.

6. **Proof to bring back:**
   - Play frame(s) or clip for each area above, the exact place/version walked, and the output lines for `[Ground]` and `[Seam]` near the timber seam. Until those frames exist this round stays `TEST ONLY`.
