# Movement audit pass 17 - 20 rounds on non-finite pose and clip inputs, pause and FOV state, WalkSpeed and step-lift guards, probes, double jump, wind, shoulder pitch, stance HipHeight and foot dust (repo side)

Owner: movement stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no new Studio Play frame was
captured here and no new Play claim is made. Times and dates in this report are Central
(Chicago) time. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18,
sprint 26, turn, walkReverse, rigidity, walk clip id) is unchanged and
`python3 scripts/baseline.py verify` passes. Sprint lean, `BACKWARD_DOT` and the gait fix
`8231eeb9` values stay untouched. Pass 16 is closed on `main`; pass 17 is the next free
movement audit number. Pass 15 has no landed movement doc or test on main, so priors are
passes 1 to 14 and pass 16.

## What pass 17 audited

Pass 16 landed on `main`; pass 17 audits fresh faults in the movement lane after pass 16 and
does not repeat rounds 1 to 16:
(1) the HL/LM map copy of `MovePose.luau` was left behind when pass 16 fixed BETA, so
`test_hl_lm_parity` failed;
(2) `MovePose.shortest`, `turnToward`, `easeHeadingYaw` and `ease` pass NaN or infinite
yaw or values through to pose state and attributes;
(3) `MovePose.step` lets a non-finite `speed`, `moveX` or `moveZ` poison `trueSpeed`,
`speed`, lean and published pose values;
(4) the `MovePoseRunner.tick` pause block resets speed and lean but leaves sprint, `outSprint`
and `outFov` stale, so a paused body publishes sprint FOV 78 while the camera is base 70;
(5) `MovePoseRunner.easeFov` accepts non-finite sprint, FOV or kick state and unclamped
sprint, which can publish or write a NaN camera FOV;
(6) `MovePoseRunner.tick` falls back to a non-finite `humanoid.WalkSpeed` for speed and body
speed;
(7) `MovePoseRunner.stepLiftTarget` accepts non-finite speed, move or root position and builds
NaN raycast origins and directions;
(8) `MoveClip.directionFor`, `phaseStep`, `settleScale`, `warpPhase` and `swingAt` turn NaN
or infinite angles, dt, speed, phase or time into NaN direction or poses;
(9) `PlayerMoves.sprintAllowed` treats a NaN camera look or move vector as backward and
denies sprint instead of falling back to allowed;
(10) `PlayerMoves.bindJump` connects a new `StateChanged` handler on every respawn without
disconnecting the old one, so dead connections accumulate;
(11) `PlayerMoves.JumpRequest` runs double jump on a dead, NaN-health, seated or ragdolled
body, and writes a NaN jump velocity for a NaN JumpPower or JumpHeight;
(12) `PlayerMoves.probeVault` and `probeClimbWall` accept non-finite root position, move or
look vectors and build NaN raycast directions;
(13) `SprintWind.movementDirection`, `follow` and `buildHost` accept non-finite root
position, velocity or look and build NaN host CFrames;
(14) `MoveFeel.clipPitch` passes a non-finite joint Transform into shoulder extra angle and
C0 write, and `armFrame` accepts an infinite sprint speed;
(15) `StancePoseRunner.capture` accepts a non-finite HipHeight and `round2` publishes NaN
stance pose attributes;
(16) `FootDust.canStep` accepts infinite speed and `step` accepts a non-finite root position
or velocity;
(17) `PlayerMoves.stepSprint` lets a non-finite Heartbeat dt into Parkour, stamina, burst
timing and touch hold timing.

No gait swing/planted value, no stride row, no sprint lean (`3` walk / `8` sprint), no
`BACKWARD_DOT` (`-0.2`), no `BURST_SPEED` and no `8231eeb9` gait fix value changed. No
`Right Shoulder.Transform` write exists in any movement file. No Studio Play ran here.

## Closed numbers used in pass 17

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md` |
| clip stride per cycle | walk **4.08**, sprint **5.02** | `MovePose.STRIDE` |
| gait rows | reach **2.0**, stance **0.5**, lift **55** | `MovePose.GAIT` |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80, back 0.75 | `MovePose.ANGLES` |
| sprint lean | **3** walk / **8** sprint (owner call open) | `MovePose.LEAN` |
| backward gate | `BACKWARD_DOT = -0.2` (owner call open) | `PlayerMoves.luau` |
| gait fix | `8231eeb9` values untouched; `BURST_SPEED = SPRINT_SPEED` | `PlayerMoves.luau` |
| FOV | **70 -> 78** over **0.4 s**, kick **4** / **0.25 s**; local only; restore base **70** on pause and detach | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| heading ease / yaw ease | heading **0.12 s**, row yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| R6 rig | `R6` only, `Left Hip`/`Right Hip` + `Right Shoulder` `C0` only, never `Right Shoulder.Transform` | `MoveStride.luau`, `PickaxeSwing.luau` |
| runner layout | **735** lines, pinned lines **193/194** and **535/536**, guarded `MovePose` lines `[35,115,143,149,193,196]` | pass 1 to 16 tests |

## Round log

### Round 01 - Tree, rebase, locked baseline, priors and counts
**Roasted:** started from `origin/main` `01135f43` (state and boards) after `a4640c26` (pickaxe pass 10 round 20); the restored local placeholder worktree was replaced by a fresh clone of `ArslanTheGreat/mini-me` onto `main`. Priors passes 1 to 14 and 16 exist; pass 15 has no landed movement report on main. `python3 scripts/baseline.py verify` prints `BASELINE OK`. Runner is 735 lines; pinned runner lines 193/194 and 535/536 and guarded `MovePose` lines `[35,115,143,149,193,196]` are in place. The full suite on current main ran 3096 tests, 309 skipped, 5 failures: 2 count-mirror, `test_hl_lm_parity` MovePose map copy, old headingless commits, BOARD-BOOFY silence. Pass 17 is TEST ONLY; no Studio Play frame was captured here. The first draft of the pass 17 guard test failed before this report existed.
**Fixed:** none (setup and report scaffold).
**Verified:** TEST ONLY. Baseline OK; prior reports intact; `test_movement_pass17.py` round 01 fails first without the report and passes with it.
**New problems:** none from the tree; fresh faults are audited in rounds 02 to 18.

### Round 02 - HL/LM map MovePose copy synced with BETA pass 16 guards (fix)
**Roasted:** The HL/LM map copy `projects/hidden-gems/Shared/MovePose.luau` was 47 lines behind BETA after pass 16 fixed NaN dt, NaN gait helpers and proof rounding in `projects/hidden-gems-beta/src/shared/MovePose.luau`. `test_hl_lm_parity.test_only_named_map_files_differ_from_beta` failed because `MovePose.luau` is not in PATCHED, so both maps carried the old NaN-prone pose math. The pass 17 round 02 test failed first on the old map copy.
**Fixed:** Copied the BETA `MovePose.luau` over `projects/hidden-gems/Shared/MovePose.luau` so both map trees carry the same pass 16 guards (alpha NaN dt, sanitized step/gait/tuck/axis/proof helpers). No BETA value, baseline line or map-only file changed.
**Verified:** TEST ONLY. Pass 17 round 02 test passes; the MovePose diff in `test_hl_lm_parity` is gone; `python3 scripts/baseline.py verify` prints BASELINE OK. Correction added in round 03: two other parity assertions fail on current main from upstream map changes (`Shop.luau` differs from BETA and client count is 44 not 43), map side, left on the board.
**New problems:** None new; parity fixed at the map copy.

### Round 03 - MovePose yaw and ease helpers reject non-finite inputs (fix)
**Roasted:** `MovePose.shortest` returned NaN for a NaN yaw or infinite angle, `MovePose.turnToward` and `MovePose.easeHeadingYaw` wrapped NaN into NaN, and `MovePose.ease` passed a NaN current or target into `current + (target - current) * alpha`; a corrupted yaw or pose value then stuck forever and reached published attributes. The pass 17 round 03 test failed first on the old source.
**Fixed:** Edited `projects/hidden-gems-beta/src/shared/MovePose.luau` in place without moving any pinned line: `shortest` returns 0 on a non-finite `from` or `to`; `turnToward` and `easeHeadingYaw` hold or snap to the finite side and fall back to 0 when both sides are non-finite; `ease` snaps a NaN current to a finite target, holds a finite current on a NaN target, and returns 0 when both are non-finite. Guarded lines stay [35,115,143,149,193,196].
**Verified:** TEST ONLY. Pass 17 round 03 test passes after the round 03b test-arithmetic correction (shortest/ease hold finite, normal easing unchanged); `python3 scripts/baseline.py verify` prints BASELINE OK; guarded lines stay [35,115,143,149,193,196]. Round 02 correction recorded: two non-MovePose parity assertions (Shop.luau differs, client count 44 vs 43) are upstream map side and stay red on the board.
**New problems:** None new; non-finite step inputs are round 04.

### Round 04 - MovePose.step sanitizes non-finite speed and move inputs (fix)
**Roasted:** `MovePose.step` read `input.speed or 0`, `input.moveX` and `input.moveZ` raw. A NaN speed made `state.trueSpeed`, `state.speed`, the lean and published `HG_PoseSpeed` NaN; a NaN move made `moving` false while an infinite move made `directionOf` and the sprint math read an infinite vector. The pass 17 round 04 test failed first on the old line.
**Fixed:** Edited `MovePose.step` line 188 in place: `speed` is numeric and finite (else 0) and `input.moveX`/`input.moveZ` are replaced with finite numeric values (else 0) before `moving` and the guarded `directionOf` call read them. No line added, so guarded lines stay [35,115,143,149,193,196]. Synced the map copy `projects/hidden-gems/Shared/MovePose.luau` to keep parity.
**Verified:** TEST ONLY. Pass 17 round 04 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; guarded lines stay [35,115,143,149,193,196]; map copy stays byte-identical.
**New problems:** None new; pause published state is round 05.

### Round 05 - Pause block resets published sprint, speed and FOV state (fix)
**Roasted:** When a seated or PlatformStand body hit the pause block in `MovePoseRunner.tick`, it reset speedRaw, lean and the camera FOV to base 70, then called `publish` while `state.sprint`, `state.outSprint` and `state.outFov` still held the last sprint values. A body paused mid-sprint published `HG_PoseSprint` 1 and `HG_PoseFov` 78 with the camera at 70, and the next resume also inherited a stale beat and speed. The pass 17 round 05 test failed first on the old pause line.
**Fixed:** Edited the pause block on line 445 of `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` in place: it now also zeroes `state.speed`, `state.trueSpeed`, `state.outSpeed`, `state.sprint`, `state.outSprint`, `state.sprintInput`, `state.beat` and `state.beatLeft`, sets `state.outFov = MovePose.FOV.base` and mirrors `state.outYaw = state.yaw` before `publish(pauseChar, pauseState)`. No line added; runner stays 735 lines with pinned lines 193/194 and 535/536.
**Verified:** TEST ONLY. Pass 17 round 05 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; runner 735 lines and pins kept.
**New problems:** None new; easeFov guards are round 06.

### Round 06 - MovePoseRunner.easeFov rejects non-finite inputs and clamps sprint (fix)
**Roasted:** `MovePoseRunner.easeFov` multiplied the raw `state.outSprint` into the FOV target, so a NaN or infinite sprint made `target`, `MovePoseRunner.fov` and `state.outFov` non-finite; a corrupted `MovePoseRunner.fov` or `fovKick` stayed corrupted forever, a non-finite `dt` or negative dt reached both eases, and a burst attribute above 1 or NaN produced an out-of-range or NaN kick. The pass 17 round 06 test failed first on the old lines.
**Fixed:** Edited the FOV lines inside `easeFov` of `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` in place without adding lines: sprint is numeric and clamped to [0,1], `dt` is sanitized to a finite non-negative value (0 holds), a non-finite stored FOV resets to base 70, the burst attribute is numeric and clamped to [0,1], a non-finite stored kick resets to 0, and a non-finite or below-1 shown FOV falls back to base 70 before publishing. Runner stays 735 lines with pins 193/194 and 535/536.
**Verified:** TEST ONLY. Pass 17 round 06 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; runner 735 lines and pins kept.
**New problems:** None new; WalkSpeed fallback is round 07.

### Round 07 - MovePoseRunner WalkSpeed fallback rejects non-finite values (fix)
**Roasted:** `MovePoseRunner.tick` fell back to `humanoid.WalkSpeed` when speed or body speed read low on a moving body. A NaN or infinite WalkSpeed then made `speed` NaN or infinite, made the clip state random and published a bad clip speed; a zero or negative WalkSpeed also became the fallback. The pass 17 round 07 test failed first on the old two lines.
**Fixed:** Edited both WalkSpeed fallback lines in `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` in place without adding lines: each reads a numeric finite positive `WalkSpeed`, else `MovePose.WALK_SPEED` (18), and the body-speed block also guards a non-finite `speed` before `math.max`. Runner stays 735 lines with pins 193/194 and 535/536.
**Verified:** TEST ONLY. Pass 17 round 07 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; runner 735 lines and pins kept.
**New problems:** None new; step-lift raycast guards are round 08.

### Round 08 - MovePoseRunner step-lift raycast rejects non-finite inputs and root position (fix)
**Roasted:** `MovePoseRunner.stepLiftTarget` only checked `if not speed or speed < QUIET_SPEED`, which a NaN speed passes, and read `moveX`, `moveZ` and `root.Position` raw. A NaN speed or move or a non-finite root position built a NaN `unit` or raycast origin and passed NaN to `workspace:Raycast`. The pass 17 round 08 test failed first on the old lines.
**Fixed:** Edited four lines of `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` in place without adding lines: speed must be a finite number at or above QUIET_SPEED, moveX and moveZ are numeric finite (else 0), and a non-finite root X/Y/Z returns 0 before building the raycast origin. Runner stays 735 lines with pins 193/194 and 535/536.
**Verified:** TEST ONLY. Pass 17 round 08 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; runner 735 lines and pins kept.
**New problems:** None new; MoveClip helper guards are round 09.

### Round 09 - MoveClip helpers reject non-finite angles, phase and settle time (fix)
**Roasted:** `MoveClip.directionFor` used raw `angleDegrees`, so a NaN angle indexed `DIRECTION_ORDER` with NaN and returned nil; `phaseStep` multiplied a raw `dt` and speed into the phase, turning a NaN dt, speed or phase into NaN; `warpPhase` and `swingAt` passed NaN phase into `sin`; and `settleScale` tested `if not t or t <= 0`, which a NaN passes, so it returned NaN. The pass 17 round 09 test failed first on the old helpers.
**Fixed:** Edited `projects/hidden-gems-beta/src/shared/MoveClip.luau`: `directionFor` sanitizes the angle (else 0, forward fallback); `phaseStep` sanitizes phase, dt (finite non-negative) and speed; `warpPhase` sanitizes phase to 0; `settleScale` returns 1 for a non-number or NaN time and keeps 0 for times at or past the settle window. Synced the map copy `projects/hidden-gems/Shared/MoveClip.luau`.
**Verified:** TEST ONLY. Pass 17 round 09 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; map copy stays byte-identical.
**New problems:** None new; PlayerMoves sprintAllowed guards are round 10.

### Round 10 - PlayerMoves.sprintAllowed allows sprint when camera look or move is non-finite (fix)
**Roasted:** `PlayerMoves.sprintAllowed` took the raw camera `LookVector` and `MoveDirection`: a NaN look made `flat.Magnitude` NaN, failed `< 0.001`, normalized to a NaN `flat.Unit`, and made `MoveDirection:Dot(NaN)` NaN so `NaN > BACKWARD_DOT` returned false and denied sprint; a NaN move did the same. Infinite look components also passed the flat check. The pass 17 round 10 test failed first on the old lines.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/PlayerMoves.luau` in place: a non-finite camera look X or Z returns true (cannot judge backward), a NaN flat magnitude returns true, and a non-finite move X or Z returns true; finite backward and forward moves still use `Dot(flat.Unit) > BACKWARD_DOT` with `BACKWARD_DOT = -0.2` unchanged.
**Verified:** TEST ONLY. Pass 17 round 10 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; `BACKWARD_DOT = -0.2` unchanged.
**New problems:** None new; bindJump connection cleanup is round 11.

### Round 11 - PlayerMoves.bindJump disconnects the old StateChanged handler on respawn (fix)
**Roasted:** `PlayerMoves.bindJump` connected a fresh `hum.StateChanged` handler on every new character and never stored or disconnected it. The old handler stayed connected forever, checked `jumpCharacter ~= character` on every state change, and leaked one connection per respawn; CharacterRemoving disconnected none of them. The pass 17 round 11 test failed first on the old source.
**Fixed:** Added `local jumpConn = nil` in `projects/hidden-gems-beta/src/client/PlayerMoves.luau`; `bindJump` now disconnects any previous `jumpConn` before connecting the new `hum.StateChanged` and stores the connection; `CharacterRemoving` disconnects `jumpConn` and clears `jumpCharacter`.
**Verified:** TEST ONLY. Pass 17 round 11 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; JumpRequest dead and non-finite jump guards are round 12.

### Round 12 - PlayerMoves.JumpRequest guards dead/NaN/seated/ragdoll bodies and non-finite jump values (fix)
**Roasted:** `JumpRequest` set `parkourJump = true` and continued on a Humanoid with NaN or zero health, a seated or PlatformStand body, so a dead or ragdolled body could still vault or double jump and change state. The double jump read raw `JumpPower`, `JumpHeight` and existing root velocity: a NaN JumpPower, negative or NaN JumpHeight or non-finite horizontal velocity wrote NaN into `AssemblyLinearVelocity`. The pass 17 round 12 test failed first on the old handler.
**Fixed:** Edited `JumpRequest` in `projects/hidden-gems-beta/src/client/PlayerMoves.luau`: cleared `parkourJump` and returned for no character, and returned after clearing it for non-number, NaN, zero or negative health or a seated/PlatformStand body before vault or jump logic; horizontal velocity X/Z are sanitized to finite values; `JumpPower` and `JumpHeight` are read as finite numbers, and a non-finite or non-positive `jumpY` falls back to 50 before writing the finite velocity.
**Verified:** TEST ONLY. Pass 17 round 12 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; vault and climb probes are round 13.

### Round 13 - PlayerMoves vault and climb probes reject non-finite root, move and look inputs (fix)
**Roasted:** `probeVault` and `probeClimbWall` read `root.Position`, `hum.MoveDirection` and `root.CFrame.LookVector` raw. A non-finite root position built a NaN floor raycast origin; NaN or infinite move components passed `flat.Magnitude > 0.1` or fell through, and a NaN look passed `flat.Magnitude < 0.01` (NaN comparison is false) and became a NaN `dir.Unit` passed to `workspace:Raycast`. The pass 17 round 13 test failed first on the old probes.
**Fixed:** Edited both probes in `projects/hidden-gems-beta/src/client/PlayerMoves.luau`: each refuses a non-finite root position with nil before raycasts; move X/Z are sanitized to numeric finite (else 0) before the flat test; look X/Z non-finite returns nil; the fallback magnitude check also rejects NaN. No gait, parkour or BACKWARD_DOT value changed.
**Verified:** TEST ONLY. Pass 17 round 13 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; SprintWind direction guards are round 14.

### Round 14 - SprintWind direction, follow and buildHost reject non-finite root and velocity (fix)
**Roasted:** `SprintWind.movementDirection` read raw velocity and look vectors; an infinite or NaN component made `flat.Magnitude > 0.5` true for infinity and `flat.Unit` non-finite. `follow` built `CFrame.lookAt(root.Position, root.Position + dir)` from a raw root position, and `buildHost` copied `root.CFrame` and set `owner` before checking the position or look vector, so a NaN root built a NaN host CFrame. The pass 17 round 14 test failed first on the old helpers.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/SprintWind.luau`: velocity and look X/Z are numeric finite (else 0) before the flat checks; `follow` returns on a non-finite root position before `CFrame.lookAt(rp, rp + dir)`; `buildHost` returns false on a non-finite root position or LookVector before setting owner or the host CFrame.
**Verified:** TEST ONLY. Pass 17 round 14 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; MoveFeel shoulder pitch guards are round 15.

### Round 15 - MoveFeel clipPitch and armFrame reject non-finite Transform, dt and speed (fix)
**Roasted:** `MoveFeel.clipPitch` fed raw `joint.Transform.XVector` into `math.atan2`; a non-finite Transform component made the clip pitch, extra angle and shoulder C0 NaN. `armFrame` used raw `dt` in the squad weight ease, so a non-number dt could error or a NaN dt could poison it, and an infinite root velocity passed `speed >= ARMS.minSpeed` and drove target 1. The pass 17 round 15 test failed first on the old lines.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/MoveFeel.luau`: `clipPitch` reads X and Y as finite numbers and returns 0 for a non-finite component or angle; `armFrame` sanitizes dt to a finite non-negative number (else 0) and zeroes a non-finite horizontal speed before the sprint arm gate.
**Verified:** TEST ONLY. Pass 17 round 15 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK; Right Shoulder C0 only and no Right Shoulder.Transform write were added.
**New problems:** None new; StancePoseRunner HipHeight guards are round 16.

### Round 16 - StancePoseRunner capture and round2 reject non-finite HipHeight (fix)
**Roasted:** `StancePoseRunner.capture` saved `humanoid.HipHeight` raw, so a NaN or infinite HipHeight became `baseHipHeight`, made every crouch/prone target and `HG_StancePoseHipHeight` NaN, and restored the bad value on stand. `round2` had no guard, so publish wrote NaN for a non-finite current hip or metric. The pass 17 round 16 test failed first on the old source.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/StancePoseRunner.luau`: `round2` returns 0 for a non-number, NaN or infinite value; `capture` returns nil when HipHeight is not a finite number and stores the checked `hip` as `baseHipHeight`; `publish` falls back to `baseHipHeight or 0` on a non-finite current HipHeight before formatting attributes.
**Verified:** TEST ONLY. Pass 17 round 16 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; FootDust speed and root guards are round 17.

### Round 17 - FootDust rejects non-finite speed and root position (fix)
**Roasted:** `FootDust.canStep` tested `(tonumber(speed) or 0) >= CONFIG.minStepSpeed`, which an infinite speed passes and a negative speed fails only by threshold; `step` read `root.Position` and `root.AssemblyLinearVelocity` raw, so a NaN root built NaN air peak, landing probes and foot positions, and a NaN or infinite velocity made speed NaN or infinite and fired step timing. The pass 17 round 17 test failed first on the old lines.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/FootDust.luau`: `canStep` sanitizes speed to a finite non-negative number (else 0) before the minStepSpeed compare; `step` resets clock, phase, air state and step sounds when root X/Y/Z is non-finite before reading air or landing positions; horizontal speed is zeroed when non-finite before the step gate.
**Verified:** TEST ONLY. Pass 17 round 17 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; non-finite stepSprint dt is round 18.

### Round 18 - PlayerMoves.stepSprint and Heartbeat sanitize non-finite dt (fix)
**Roasted:** `PlayerMoves.stepSprint` passed raw `dt` into `Parkour.step`, `SprintStamina.step`, `SprintStamina.spend`, the burst timer, climb and vault integration: a NaN dt made burst timing and climb/vault movement NaN, and a negative dt reversed timers. The Heartbeat handler added raw `dt` to `touchHeld`, so a NaN kept the stick hold timer NaN forever and an infinite dt triggered sprint at once. The pass 17 round 18 test failed first on the old lines.
**Fixed:** Edited `projects/hidden-gems-beta/src/client/PlayerMoves.luau`: `stepSprint` starts by sanitizing dt to a finite non-negative number (else 0), and the touch Heartbeat handler does the same before `touchHeld = touchHeld + dt`. Normal 1/60 s dt is unchanged.
**Verified:** TEST ONLY. Pass 17 round 18 test passes; `python3 scripts/baseline.py verify` prints BASELINE OK.
**New problems:** None new; round 19 runs docs, feed, queue, count mirror, stale movement pins and the full suite.

### Round 19 - full suite on main, 11 stale movement pins, count mirror and docs/feed/queue (fix)
**Roasted:** After round 18, a full suite run on current `main` showed 3121 tests, 309 skipped and 23 failures. Eleven were movement-side stale pins from pass 17 line edits in earlier movement tests: pass 11 pinned the unguarded `easeHeadingYaw` return, old FOV ease/kick lines and `local target` line; pass 12, pass 13, pass 14, pass 1 round 16 and r6 round 2 pinned the old `MovePose.ease(MovePoseRunner.fov, ...)` and shown lines; pass 1 round 19 pinned the old flat-look sprint gate; `test_sprint_wind` pinned the old `host.CFrame = CFrame.lookAt(root.Position, root.Position + dir)`; `test_footsteps` pinned the old `canStep` return; pass 11 round 18 still asserted the old r6 phrase; pass 16 round 19 required the current README count inside the frozen pass 16 report. Two count mirrors said 3118 while the suite held 3121, and round 19 had no report/feed/queue proof yet. Nine other failures are outside the movement lane.
**Fixed:** Updated all 11 stale movement pins in `test_movement_pass11.py`, `test_movement_pass12.py`, `test_movement_pass13.py`, `test_movement_pass14.py`, `test_movement_pass1_round16.py`, `test_movement_pass1_round19.py`, `test_r6_audit_round2.py`, `test_sprint_wind.py` and `test_footsteps.py` to assert the guarded source lines while keeping their numeric models and semantic checks; updated pass 11 round 18 to the guarded r6 FOV phrase; relaxed pass 16 round 19 to its historical `3079` count. No game source changed in this round. Ran `python3 scripts/maintain.py --write --ack-source --tests 3121` (mirrored 3121 tests in `README.md` and `projects/hidden-gems/progress.json`). Added the pass 17 section to `docs/MOVE-POSE.md`, the pass 17 feature and not-proven entries to `projects/hidden-gems/progress.json`, and the pass 17 DONE row to `plans/QUEUE-REPO.md`. Heading posted with `scripts/post_heading.py` on `BOARD-BUFFY.md` with topic starting `claim holds;` and stored in Central time.
**Verified:** TEST ONLY. Pass 17 round 19 test passes; focused pass 11 round 18, pass 16 round 19 and pass 17 round 19 pass; `python3 scripts/baseline.py verify` prints BASELINE OK. Full suite: 3121 tests in about 129 s, 309 skipped, 9 failures, all outside the movement lane: map parity 2 (`test_every_beta_source_file_has_a_map_copy` 44 vs 43, `test_only_named_map_files_differ_from_beta` `Shop.luau`; `MovePose.luau` map copy is byte-identical to BETA), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). `test_hl_lm_parity` failures left on the map side; `test_every_push_posts` and `test_standing_rules` left on the board.
**New problems:** The 9 outside failures stay on the board and are not fixed here; round 20 closes the pass and updates `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`.

### Round 20 - close-out: 20 rounds, ledger, board, handoff, Play debt and count mirror (fix)
**Roasted:** The round 19 push was rebased over concurrent pickaxe pass 11 and map floor commits, leaving a second stale `# 3121 tests, stdlib only` README line beside the first mirror line; the live suite grew to 3162 tests after the round 20 test was added. `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md` still said movement pass 17 was running, the round 20 report block and ledger row were missing, and all Play proof was still owed. The round 20 test failed first on the missing round 20 heading and docs.
**Fixed:** Removed the stale duplicate README mirror line and ran `python3 scripts/maintain.py --write --ack-source --tests 3162`, so `README.md` and `projects/hidden-gems/progress.json` mirror 3162 tests on one line. Added this round 20 block and the `movement pass 17` round 20 ledger row. Added the top `## Update` entries in `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md` with Central time (`2026-12-17 00:57`), pass 17 closed on the repo side, highest round 19 commit `c76390c0` plus this close-out commit, the remaining outside failures and their owners, and every Play debt. No game source changed in round 20; gait R3 and `8231eeb9` values, sprint lean, `BACKWARD_DOT`, Boofy's 13 read-only files, `SAVE-LOCK.md` and all open owner calls stay untouched. Runner stays 735 lines with pins 193/194 and 535/536; guarded `MovePose` lines stay `[35,115,143,149,193,196]`; R6 joint `C0` only, no `Right Shoulder.Transform`, no R15. Heading posted with `scripts/post_heading.py` on `BOARD-BUFFY.md` with topic starting `claim holds;` and Central time.
**Verified:** TEST ONLY. Pass 17 round 20 and round 19 tests pass; 20 pass 17 tests are present; `python3 scripts/baseline.py verify` prints BASELINE OK; `python3 scripts/maintain.py --check --tests 3162` passes; `python3 scripts/queue_check.py` prints QUEUE OK. Final full suite on current `main`: 3162 tests in about 142 s, 309 skipped, 9 failures, all outside the movement lane: map parity 2 (`test_every_beta_source_file_has_a_map_copy` 44 vs 43, `test_only_named_map_files_differ_from_beta` `Shop.luau`; `MovePose.luau` and `MoveClip.luau` map copies are byte-identical), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). `test_hl_lm_parity` failures stay on the map side; `test_every_push_posts` and `test_standing_rules` stay on the board.
**New problems:** Pass 17 is closed on the repo side only; no round is marked done. Real Studio Play frames on Master's MP4 clips are still owed for all 20 rounds (R6 only, joint C0 only, no Right Shoulder.Transform, no R15); open owner calls (sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier gate, 320 px HUD overlap, canonical names, 7 notyet girls, Boofy authorship, old headingless commits) remain open. Final state recorded in `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`.

**Correction 03c (after round 19, fixed in `358b5149`):** rounds 03 and 04 left a stray `end` on the Luau if-expressions in `MovePose.turnToward` and `MovePose.easeHeadingYaw`, which is invalid Luau and broke `MovePose` compile / client movement boot. Another stream fixed both BETA and the map copy in `358b5149` without changing the guarded tokens or line pins; its commit records Studio Play verification `HG_LinkErr` nil and `HG_MoveStage` 4. The pass 17 tests stay green; all rounds remain TEST ONLY and real motion proof on Master's MP4 clips is still owed.


**Count note after pickaxe carry:** the pickaxe carry stream added 7 tests on top of the pass 17 close tree, so `README.md` and `projects/hidden-gems/progress.json` mirror **3169 tests**. The 3162-test full suite above stays the pass 17 close record; no pass 17 source, test pin or Play claim changed.
