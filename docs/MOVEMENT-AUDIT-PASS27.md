# Movement audit pass 27 (repo side, R6, TEST ONLY)

Pass 27 runs on `main` after pass 26 (`c07feb125`, `docs/MOVEMENT-AUDIT-PASS26.md`) and the complete v794 baseline. Round 1 (`9203709b`, proof `f71ef23a`, `MovePose.tuckAt`) was already on `main` when this pass started; it is preserved and listed here. This pass adds **20 fresh rounds, rounds 2 to 21**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass27/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's 13 read-only files, the 5 protected R6 body/movement files outside the movement lane, and pickaxe files untouched. Stock Roblox R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`), sprint lean (open owner call) and the turn bank unchanged.

## Round table

| round | owner area | fault fixed | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.tuckAt` (already on main) | non-number, NaN or infinite elapsed time rejected before the 0.20 s tuck window | `9203709b` | TEST ONLY |
| 2 | `MovePose.step` | MovePose.step sanitizes corrupted beat state | `9a508eb9` | TEST ONLY |
| 3 | `MovePose.step` | MovePose.step sanitizes stored sprint and speed before easing | `14b28ffa` | TEST ONLY |
| 4 | `MovePoseRunner.turn` | MovePoseRunner.turn sanitizes runner.state.speed before moving01 | `cc401118` | TEST ONLY |
| 5 | `MovePoseRunner.tick` | MovePoseRunner.tick sanitizes non-finite Humanoid.MoveDirection components | `0daecba5` | TEST ONLY |
| 6 | `MoveClip.warpPhase` | MoveClip.warpPhase reduces a huge finite phase before the sine | `db65dac9` | TEST ONLY |
| 7 | `MovePoseRunner.trackFor` | MovePoseRunner.trackFor rejects non-string and unknown clip states | `c76fb5cd` | TEST ONLY |
| 8 | `MoveStride.frame` | MoveStride.frame rejects an infinite flat look magnitude | `162bc0ee` | TEST ONLY |
| 9 | `MoveFeel.armFrame` | MoveFeel.armFrame recaptures destroyed R6 shoulder joints | `fd32c337` | TEST ONLY |
| 10 | `MoveFeel.r6Shoulders` | MoveFeel.r6Shoulders scopes shoulder lookup to the Torso | `5d83305d` | TEST ONLY |
| 11 | `FootIK.start` | FootIK.start refuses infinite Health | `ea137f79` | TEST ONLY |
| 12 | `FootIK.planted` | FootIK.planted sanitizes a non-finite weight | `eea9a9a7` | TEST ONLY |
| 13 | `StancePoseRunner.publish` | StancePoseRunner.publish sanitizes non-finite HipHeight | `058f2b8a` | TEST ONLY |
| 14 | `GaleWind.play` | GaleWind.play refuses infinite Health | `2647ef5f` | TEST ONLY |
| 15 | `Locomotion.pick` | Locomotion.pick reads seated and PlatformStand bodies as idle | `a2be7352` | TEST ONLY |
| 16 | `PlayerMoves.probeVault` | PlayerMoves.probeVault scales huge finite move and look vectors before Unit | `8b9f4a6a` | TEST ONLY |
| 17 | `PlayerMoves.probeVault` | PlayerMoves.probeVault rejects non-finite ray-hit values | `c75502e4` | TEST ONLY |
| 18 | `Parkour.step` | Parkour.step clears stale climb fields when a climb ends | `8b67e6f9` | TEST ONLY |
| 19 | `Parkour.step` | Parkour.step trims whitespace around the stance name | `b2af9566` | TEST ONLY |
| 20 | `FootDust.step` | FootDust.step sanitizes corrupted gait phase | `f916c018` | TEST ONLY |
| 21 | `FootDust.landingSurface` | FootDust.landingSurface sets RespectCanCollide and IgnoreWater | `83a878ed` | TEST ONLY |

## Round 01 (already on main before this pass)

### Round 01 - MovePose.tuckAt rejects non-number and non-finite elapsed (fix)
**Roasted:** A non-number, NaN or infinite elapsed time could reach the tuck window compare and produce a bad 65 degree hip tuck or error.
**Fixed:** MovePose.tuckAt now refuses a non-number, NaN or infinite elapsed time and returns 0 tuck before the 0.20 s window compare.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass27_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `9203709b`, proof/heading commit `f71ef23a`.
**Play check:** Double jump in air: the 0.20 s tuck still peaks at 0.10 s (65 degree hips, 6 degree torso); pass NaN, inf or a non-number elapsed through a probe and the tuck reads 0.
**New problems:** No round marked done; real Studio Play frames on Master's clips are owed; 0 Studio Play frames.

### Round 02 - MovePose.step sanitizes corrupted beat state (fix)
**Roasted:** Fault: MovePose.step read state.beatLeft, state.beatSeconds and state.beat without checking for non-number, NaN or infinite values, so corrupted beat state poisoned the beat multiplication. Fix: MovePose.step now normalizes a non-number, NaN or infinite beatLeft, beatSeconds or beat (and negative beatLeft) before the beat math.
**Fixed:** MovePose.step sanitizes corrupted beatLeft, beatSeconds and beat before the beat math.
**Verified:** TEST ONLY. Round 02 test `scripts/test/test_movement_pass27_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `9a508eb9`. Proof under `captures/movement-audit-pass27/round-02/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint start and stop: the 0.25 s beat still leans in and settles; pass NaN or infinity as beat state via probe and the beat holds 0 instead of NaN.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 03 - MovePose.step sanitizes stored sprint and speed before easing (fix)
**Roasted:** Fault: MovePose.step passed stored state.sprint and state.speed straight into MovePose.ease, so a corrupted stored value produced a non-finite ease. Fix: MovePose.step now normalizes a non-number, NaN or infinite state.sprint and state.speed to 0 before MovePose.ease.
**Fixed:** MovePose.step sanitizes stored state.sprint and state.speed before easing.
**Verified:** TEST ONLY. Round 03 test `scripts/test/test_movement_pass27_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `14b28ffa`. Proof under `captures/movement-audit-pass27/round-03/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint and stop: the eased lean and speed still track the gear; probe NaN or infinity in stored sprint or speed and the pose stays finite.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 04 - MovePoseRunner.turn sanitizes runner.state.speed before moving01 (fix)
**Roasted:** Fault: MovePoseRunner.turn computed moving01 from runner.state.speed without checking for a non-number, NaN or infinite value. Fix: MovePoseRunner.turn now normalizes runner.state.speed to 0 before the pinned moving01 line, so bank, waist and armOpen scales stay finite.
**Fixed:** MovePoseRunner.turn sanitizes runner.state.speed before moving01 and the bank/waist/armOpen scale.
**Verified:** TEST ONLY. Round 04 test `scripts/test/test_movement_pass27_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cc401118`. Proof under `captures/movement-audit-pass27/round-04/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Strafe and turn at a walk: the heading, arms and bank still ease from the same row; probe a NaN or infinite stored speed and moving01 clamps to 0.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 05 - MovePoseRunner.tick sanitizes non-finite Humanoid.MoveDirection components (fix)
**Roasted:** Fault: MovePoseRunner.tick copied Humanoid.MoveDirection.X/Z straight into moveX/moveZ, so a NaN or infinite axis reached the stride, step lift and feel math. Fix: MovePoseRunner.tick now zeroes a non-number, NaN or infinite moveX or moveZ on the same line, keeping the 735-line pin.
**Fixed:** MovePoseRunner.tick sanitizes non-number, NaN or infinite Humanoid.MoveDirection X and Z to 0 before the pose, lift and feel math.
**Verified:** TEST ONLY. Round 05 test `scripts/test/test_movement_pass27_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0daecba5`. Proof under `captures/movement-audit-pass27/round-05/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, strafe and back up: the pose and step lift follow the stick; probe a NaN or infinite MoveDirection axis and the pose receives 0 on that axis.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 06 - MoveClip.warpPhase reduces a huge finite phase before the sine (fix)
**Roasted:** Fault: MoveClip.warpPhase passed a huge finite phase straight into 4*pi*p, so the sine argument lost precision or overflowed and the phase stayed huge. Fix: MoveClip.warpPhase now reduces p modulo 1 when abs(p) exceeds 1e6 before the warp.
**Fixed:** MoveClip.warpPhase reduces a huge finite phase modulo 1 before the 4*pi*p sine, so swingAt inherits the guard.
**Verified:** TEST ONLY. Round 06 test `scripts/test/test_movement_pass27_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `db65dac9`. Proof under `captures/movement-audit-pass27/round-06/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and run stride: the 0.029 warp still advances the same stride; feed a huge phase from a probe and the warp returns a finite phase offset.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 07 - MovePoseRunner.trackFor rejects non-string and unknown clip states (fix)
**Roasted:** Fault: MovePoseRunner.trackFor built the HG_ animation name and indexed LocomotionSet.IDS with any state, so a non-string or unknown state could error or make a broken track. Fix: MovePoseRunner.trackFor now returns nil for a non-string or unknown state before caching.
**Fixed:** MovePoseRunner.trackFor rejects a non-string or unknown clip state with nil before the TRACKS cache and HG_ name.
**Verified:** TEST ONLY. Round 07 test `scripts/test/test_movement_pass27_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c76fb5cd`. Proof under `captures/movement-audit-pass27/round-07/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Idle, walk, run, jump and fall still play one track each; call trackFor with nil, a number, a table or an unknown name and it returns nil without building an Animation.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 08 - MoveStride.frame rejects an infinite flat look magnitude (fix)
**Roasted:** Fault: MoveStride.frame only rejected a NaN or tiny flat look magnitude, so an infinite flat look reached flatLook.Unit. Fix: MoveStride.frame now restores and returns for an infinite flat look magnitude too.
**Fixed:** MoveStride.frame treats an infinite flat look magnitude like a NaN or near-zero look and restores instead of calling Unit.
**Verified:** TEST ONLY. Round 08 test `scripts/test/test_movement_pass27_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `162bc0ee`. Proof under `captures/movement-audit-pass27/round-08/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint forward and strafe: the leg stride still locks to the ground; pass an infinite flat look and the stride restores instead of dividing a bad vector.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 09 - MoveFeel.armFrame recaptures destroyed R6 shoulder joints (fix)
**Roasted:** Fault: MoveFeel.armFrame kept the first cached shoulder joints forever once armState.character matched, so a destroyed shoulder Parent made the function return every frame with stale joints. Fix: MoveFeel.armFrame now forgets and recaptures the R6 shoulders when either cached joint lost its Parent.
**Fixed:** MoveFeel.armFrame recaptures destroyed cached shoulder joints after forgetCharacter instead of returning forever.
**Verified:** TEST ONLY. Round 09 test `scripts/test/test_movement_pass27_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `fd32c337`. Proof under `captures/movement-audit-pass27/round-09/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint arm swing after a respawn or rig rebuild: the shoulders still drive the arm lean; if a cached shoulder joint is destroyed, armFrame recaptures the new R6 joints.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 10 - MoveFeel.r6Shoulders scopes shoulder lookup to the Torso (fix)
**Roasted:** Fault: MoveFeel.r6Shoulders scanned every descendant of the character for Left/Right Shoulder Motor6Ds, so a decoy joint on a tool, hat or accessory could be captured instead of the Torso joints. Fix: MoveFeel.r6Shoulders now searches the Torso descendants first and requires the joint Parent to be that Torso.
**Fixed:** MoveFeel.r6Shoulders scopes the Motor6D shoulder lookup to the stock R6 Torso and ignores decoys elsewhere on the character.
**Verified:** TEST ONLY. Round 10 test `scripts/test/test_movement_pass27_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `5d83305d`. Proof under `captures/movement-audit-pass27/round-10/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Idle and sprint on the stock R6 body: the real Torso shoulders still receive the arm lean; a decoy Left Shoulder under a hat is ignored.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 11 - FootIK.start refuses infinite Health (fix)
**Roasted:** Fault: FootIK.start accepted an infinite Health value because it only rejected non-number/NaN and Health <= 0. Fix: FootIK.start now refuses an infinite Health with nil, dead before the stop and rig setup.
**Fixed:** FootIK.start refuses an infinite Health value with nil, dead before building targets or controls.
**Verified:** TEST ONLY. Round 11 test `scripts/test/test_movement_pass27_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ea137f79`. Proof under `captures/movement-audit-pass27/round-11/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Stairs and flat ground still plant the feet; probe infinite Health on a Humanoid and FootIK.start returns nil, dead without creating controls.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 12 - FootIK.planted sanitizes a non-finite weight (fix)
**Roasted:** Fault: FootIK.planted compared weight > 0 directly, so a NaN, string or infinite stored weight could take the wrong branch. Fix: FootIK.planted now normalizes a non-number, NaN or infinite weight to 0 before the flat and airborne check.
**Fixed:** FootIK.planted sanitizes a non-number, NaN or infinite weight to 0 before deciding whether to keep the foot planted.
**Verified:** TEST ONLY. Round 12 test `scripts/test/test_movement_pass27_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eea9a9a7`. Proof under `captures/movement-audit-pass27/round-12/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Standing on stairs: a planted foot still stays down while the body settles; pass NaN or an infinite weight and planted returns false instead of holding.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 13 - StancePoseRunner.publish sanitizes non-finite HipHeight (fix)
**Roasted:** Fault: StancePoseRunner.publish formatted currentHip into the signature and HG_StancePoseHipHeight without a finite check, so a NaN or infinite Humanoid.HipHeight wrote a non-finite attribute. Fix: StancePoseRunner.publish now falls back to a finite baseHipHeight or 0 before the signature.
**Fixed:** StancePoseRunner.publish falls back from a non-number, NaN or infinite current HipHeight to finite baseHipHeight or 0 before formatting and publishing.
**Verified:** TEST ONLY. Round 13 test `scripts/test/test_movement_pass27_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `058f2b8a`. Proof under `captures/movement-audit-pass27/round-13/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Crouch and prone in place: HipHeight still publishes the posed value; probe a NaN or infinite HipHeight and the signature and HG_StancePoseHipHeight stay finite.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 14 - GaleWind.play refuses infinite Health (fix)
**Roasted:** Fault: GaleWind.play accepted an infinite Health value because the dead guard only checked non-number/NaN and Health <= 0. Fix: GaleWind.play now refuses infinite Health with false after the existing guard and before stop.
**Fixed:** GaleWind.play rejects an infinite Health value with false before stop and the wind window attributes.
**Verified:** TEST ONLY. Round 14 test `scripts/test/test_movement_pass27_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `2647ef5f`. Proof under `captures/movement-audit-pass27/round-14/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Long Wind on a live body still schedules the 6.0 s wind window; probe infinite Health and Gale.play returns false without touching attributes.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 15 - Locomotion.pick reads seated and PlatformStand bodies as idle (fix)
**Roasted:** Fault: Locomotion.pick ignored Humanoid.Sit and Humanoid.PlatformStand, so a seated or platform-standing body with a residual move vector or speed reported walk or run. Fix: Locomotion.pick now returns idle when Sit or PlatformStand is true, after the dead/climb/swim check and before Jumping.
**Fixed:** Locomotion.pick returns idle for a seated or PlatformStand Humanoid before Jumping, Freefall or the move/speed gait pick.
**Verified:** TEST ONLY. Round 15 test `scripts/test/test_movement_pass27_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a2be7352`. Proof under `captures/movement-audit-pass27/round-15/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sit in a seat or stand on a moving platform and release the stick: HG_MoveState reads idle instead of walk or run; normal walking and sprinting are unchanged.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 16 - PlayerMoves.probeVault scales huge finite move and look vectors before Unit (fix)
**Roasted:** Fault: PlayerMoves.probeVault took flat.Unit directly from a move or look vector whose components could be huge finite numbers, letting Magnitude overflow to infinity and Unit produce a non-finite direction. Fix: PlayerMoves.probeVault now normalizes through flatUnit using max-component scaling and returns nil for non-finite or tiny input.
**Fixed:** PlayerMoves.probeVault uses max-component flatUnit scaling for move and look directions before Unit, returning nil for non-finite input.
**Verified:** TEST ONLY. Round 16 test `scripts/test/test_movement_pass27_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8b9f4a6a`. Proof under `captures/movement-audit-pass27/round-16/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Jump at a 2.0 to 4.0 stud flat-top obstacle: the vault still starts at the same reach and height; feed a huge finite move or look vector and the direction is a finite unit vector.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 17 - PlayerMoves.probeVault rejects non-finite ray-hit values (fix)
**Roasted:** Fault: PlayerMoves.probeVault trusted floor, front, top, clearance and behind ray hit values and the derived feetY/distance/height/clear/topY numbers without checking for NaN or infinity. Fix: PlayerMoves.probeVault now validates each hit position, normal and distance and the final numbers before returning an obstacle.
**Fixed:** PlayerMoves.probeVault validates every ray hit and feetY/distance/height/clear/topY/direction as finite before returning an obstacle.
**Verified:** TEST ONLY. Round 17 test `scripts/test/test_movement_pass27_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c75502e4`. Proof under `captures/movement-audit-pass27/round-17/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Vault a normal flat-top 2.0 to 4.0 stud obstacle: the probe still returns distance, height, clear and flat top; a NaN or infinite ray hit returns nil and the normal jump happens.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 18 - Parkour.step clears stale climb fields when a climb ends (fix)
**Roasted:** Fault: Parkour.step cleared phase and stance when a climb ended but left state.climbTop, state.climbDistance and state.climbNormal populated, so stale wall geometry stayed on the state after release or mantle. Fix: Parkour.step now clears all three fields in both climb end branches.
**Fixed:** Parkour.step clears climbTop, climbDistance and climbNormal when a climb is released or a mantle completes.
**Verified:** TEST ONLY. Round 18 test `scripts/test/test_movement_pass27_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8b67e6f9`. Proof under `captures/movement-audit-pass27/round-18/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Climb a wall, hold forward through the mantle, then walk on flat ground: no stale wall top or normal steers the next move; cancel a climb with jump and the fields are nil too.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 19 - Parkour.step trims whitespace around the stance name (fix)
**Roasted:** Fault: Parkour.step lowercased input.stance without trimming it, so a padded stance string like ' crouch ' matched none of stand, crouch or prone and the stance request was dropped. Fix: Parkour.step now trims leading and trailing whitespace with string.match before the stance match.
**Fixed:** Parkour.step trims whitespace from input.stance before matching stand, crouch or prone.
**Verified:** TEST ONLY. Round 19 test `scripts/test/test_movement_pass27_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b2af9566`. Proof under `captures/movement-audit-pass27/round-19/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Press C to crouch or Z to go prone: the stance attribute still switches; a padded stance string from a probe is accepted instead of ignored.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 20 - FootDust.step sanitizes corrupted gait phase (fix)
**Roasted:** Fault: FootDust.step used state.phase or 0 directly, so a NaN or infinite corrupted phase produced a non-finite nextPhase and stopped the contact-frame dust. Fix: FootDust.step now converts phase with tonumber and resets non-number, NaN or infinite values to 0 before advancing.
**Fixed:** FootDust.step converts state.phase with tonumber and resets a NaN or infinite phase to 0 before the cycle advance and contact frames.
**Verified:** TEST ONLY. Round 20 test `scripts/test/test_movement_pass27_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `f916c018`. Proof under `captures/movement-audit-pass27/round-20/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint across dirt: footstep dust still fires on the contact frames; probe a NaN, infinity or string phase and the next phase is finite.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

### Round 21 - FootDust.landingSurface sets RespectCanCollide and IgnoreWater (fix)
**Roasted:** Fault: FootDust.landingSurface built a downward landing ray with only the character filter, so it could hit water or non-collidable parts unlike FootIK. Fix: FootDust.landingSurface now sets params.RespectCanCollide = true and params.IgnoreWater = true before the raycast.
**Fixed:** FootDust.landingSurface sets RespectCanCollide and IgnoreWater on the landing ray params before the downward raycast.
**Verified:** TEST ONLY. Round 21 test `scripts/test/test_movement_pass27_round21.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `83a878ed`. Proof under `captures/movement-audit-pass27/round-21/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Land from a jump on flat ground, stairs or a platform: the landing dust uses the same collidable non-water surface as the foot IK; verify water or non-collidable parts are ignored by the landing probe.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 21 pass 27 round test files (round 01 plus rounds 02 to 21) `Ran 42 tests in 2.973s OK`; `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 552 tests in 14.458s OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 1938 rows`.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 4945 tests`; count mirror `README.md` and `projects/hidden-gems/progress.json` synced to **4945** via `scripts/maintain.py --write --tests 4945 --ack-source`. This close also updates the stale movement pin `scripts/test/test_move_pose_runner.py` so `LocomotionSet.IDS[state]` may be read twice (round 07 state guard plus the one asset-id load); single `LoadAnimation` ownership pin kept. Nine outside-lane stale-pin failures remain and are not edited here: card pass 7 rounds 05/06/18 (card lane, 3), NPC pass 2 round 06 (NPC lane, 1), pickaxe pass 23 rounds 16/17 (pickaxe lane, 2), world pass 2 round 17 and world pass 6 round 14 (world/map lane, 3). Owner lanes need to refresh those pins.

**State coverage:** idle, walk and run clip/state selection are guarded by Locomotion.pick (round 15), MovePoseRunner.trackFor (round 07) and MovePoseRunner.tick (round 05); sprint and beat easing by MovePose.step (rounds 02 and 03); jumping tuck by round 01; grounded stroking/stance by StancePoseRunner.publish (round 13), FootIK.start/planted (rounds 11 and 12) and FootDust.step/landingSurface (rounds 20 and 21); slide/roll/vault/dash/wallrun/climb shared plan by Parkour.step (rounds 18 and 19) and PlayerMoves.probeVault (rounds 16 and 17); boost/wind by GaleWind.play (round 14); backward/turn by MovePoseRunner.turn (round 04); strafing and stride by MoveStride.frame (round 08), MoveClip.warpPhase (round 06) and MoveFeel arm/shoulder guards (rounds 09 and 10). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for idle, walk, sprint, jump takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing. Check the specific Play lines in each round above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 21 pass 27 rounds are TEST ONLY.
