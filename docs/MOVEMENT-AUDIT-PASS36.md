# Movement audit pass 36 (repo side, R6, TEST ONLY)

Pass 35 was already closed on `main` when this cycle started (doc `docs/MOVEMENT-AUDIT-PASS35.md`, close `5f5c97e7`, tests `test_movement_pass35_round01.py` to `round20.py`). Pass 36 is the next free number; pass 35 and passes 1 to 34 were not overwritten or repeated. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass36/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch, prone, slide, roll, vault, climb, dash, wall run, boost and strafe, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round. No save, no publish; `SAVE-LOCK.md` read only; Boofy read-only files, pickaxe files, NPC and world files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** pass 35 landed on newest main and guards operand types in `MovePose` (`easeHeadingYaw`, `strideFor`, `cadenceFor`, `gaitPhase`, `footAt`, `hipFor`, `travelAxis`, `axisStep`, `lockDistance`, `legDirection`), `Parkour` (`wallNormal`, `canVault`, `step` dt/fallSpeed/cooldown/state.t/state.uses/state.energy) and `MoveClip` (`sideAngle`, `phaseStep`); passes 1 to 34 guarded numeric ranges, finite checks, table shapes and BasePart rig parts across the movement files. None of those are repeated. Pass 36 adds new guards on a different fault family: a finite negative stored seconds value (`SprintStamina.seconds`), corrupted stored plan fields (`Parkour.step` state.height and state.vaultDir), non-string published parkour fields (`PlayerMoves.writeParkour` plan.mode and plan.climbPhase), a truthy non-boolean `grounded` flag (`FootDust.canStep`), and non-Instance characters, rig parts, joints and IK control objects passed straight into runtime functions that indexed `:FindFirstChild`, `:IsA`, `.Parent`, `.CFrame` or `SetAttribute`: `PlayerMoves.probeVault`/`probeClimbWall`, `FootDust.footAt`/`landingSurface`, `FootIK.start`/`step`, `StancePoseRunner.capture`, `MoveStride.publish`/`capture`, `MoveFeel.publishArms`/`clipPitch`, `SprintWind.buildHost`, `Locomotion.build`.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `SprintStamina.seconds` | Clamps a finite negative stored state.value to 0 instead of reporting negative seconds. | `b2b375f5` | TEST ONLY |
| 2 | `Parkour.step` | Sanitizes a corrupted non-number, NaN, infinite or negative state.height to 0. | `45b0d62a` | TEST ONLY |
| 3 | `Parkour.step` | Clears a corrupted non-table state.vaultDir before copying it into state.dir. | `45b0d62a` | TEST ONLY |
| 4 | `PlayerMoves.writeParkour` | Defaults a non-string plan.mode to ground before publishing HG_ParkourMode. | `d45d4f6a` | TEST ONLY |
| 5 | `PlayerMoves.writeParkour` | Replaces a non-string plan.climbPhase with none before publishing HG_ClimbPhase. | `d45d4f6a` | TEST ONLY |
| 6 | `PlayerMoves.probeVault` | Refuses non-Instance hum, root or character before MoveDirection, CFrame and params reads. | `d45d4f6a` | TEST ONLY |
| 7 | `PlayerMoves.probeClimbWall` | Refuses non-Instance hum, root or character before the finite vector and raycast reads. | `d45d4f6a` | TEST ONLY |
| 8 | `FootDust.canStep` | Requires grounded to be boolean true so a truthy string cannot fire a step. | `88430e22` | TEST ONLY |
| 9 | `FootDust.footAt` | Refuses a non-Instance character before character:FindFirstChild. | `88430e22` | TEST ONLY |
| 10 | `FootDust.landingSurface` | Refuses a non-Instance character before assigning the ray filter. | `88430e22` | TEST ONLY |
| 11 | `FootIK.start` | Refuses a non-Instance character before character:FindFirstChildOfClass. | `4c64f2a5` | TEST ONLY |
| 12 | `FootIK.step` | Refuses a non-Instance root, foot or torso before indexing .Parent. | `4c64f2a5` | TEST ONLY |
| 13 | `FootIK.step` | Refuses non-Instance control, target or attachment before CFrame or Enabled writes. | `4c64f2a5` | TEST ONLY |
| 14 | `StancePoseRunner.capture` | Refuses a non-Instance character before character:FindFirstChildOfClass. | `65a48053` | TEST ONLY |
| 15 | `MoveStride.publish` | Refuses a non-Instance character before reading character.Parent. | `65a48053` | TEST ONLY |
| 16 | `MoveStride.capture` | Refuses a non-Instance character before character:FindFirstChildOfClass. | `65a48053` | TEST ONLY |
| 17 | `MoveFeel.publishArms` | Refuses a non-Instance character before writing the run-arm attributes. | `65a48053` | TEST ONLY |
| 18 | `MoveFeel.clipPitch` | Refuses a non-Instance joint before calling joint:IsA. | `65a48053` | TEST ONLY |
| 19 | `SprintWind.buildHost` | Refuses a non-Instance character before clearHost and character:FindFirstChild. | `65a48053` | TEST ONLY |
| 20 | `Locomotion.build` | Refuses a non-Instance character before char:FindFirstChildOfClass. | `65a48053` | TEST ONLY |

## Round details

### Round 01 - SprintStamina.seconds
**New in pass 36:** pass 29 guarded non-finite stored values, pass 32 clamped a negative value in step and pass 34 clamped above-full values in step and spend, not a negative value in seconds.
**Roasted:** A finite negative stored value returned negative seconds.
**Fixed:** seconds clamps a finite negative stored value to 0 before the pinned conversion line.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b2b375f5`. Proof under `captures/movement-audit-pass36/round-01/`.
**Play check:** Sprint and rest; a negative stored value reads 0 seconds. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - Parkour.step
**New in pass 36:** pass 35 guarded Parkour.step dt, fallSpeed, cooldown and stored t/uses/energy, not stored state.height.
**Roasted:** A string height reached the returned plan.
**Fixed:** step normalizes state.height with tonumber and finite non-negative guards.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `45b0d62a`. Proof under `captures/movement-audit-pass36/round-02/`.
**Play check:** Crouch and slide with a bad height probe; the plan height stays finite. Check knee lift and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - Parkour.step
**New in pass 36:** pass 35 guarded wallNormal, canVault and stored step operands, not a non-table state.vaultDir.
**Roasted:** A string vaultDir became state.dir and was returned in the plan.
**Fixed:** the vault branch clears a non-table state.vaultDir to nil before copying it.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `45b0d62a`. Proof under `captures/movement-audit-pass36/round-03/`.
**Play check:** Vault an obstacle with a bad vaultDir probe; the plan direction stays a table. Check reversal and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - PlayerMoves.writeParkour
**New in pass 36:** pass 34 round 14 guarded a non-table plan, pass 32 stance and pass 31 numbers, not a non-string plan.mode.
**Roasted:** A table plan.mode reached SetAttribute and errored.
**Fixed:** writeParkour derives a local mode string, defaulting to ground, and uses it for climb, vault and the published mode.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `d45d4f6a`. Proof under `captures/movement-audit-pass36/round-04/`.
**Play check:** Climb and vault with a bad plan mode probe; the published parkour mode reads ground. Check lean into turn and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - PlayerMoves.writeParkour
**New in pass 36:** earlier passes guarded plan stance, numbers and non-table plan, not a table climbPhase.
**Roasted:** A table climbPhase errored SetAttribute.
**Fixed:** writeParkour replaces a non-string climbPhase with none before publishing.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `d45d4f6a`. Proof under `captures/movement-audit-pass36/round-05/`.
**Play check:** Climb and mantle with a bad phase probe; HG_ClimbPhase reads none. Check knee lift and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - PlayerMoves.probeVault
**New in pass 36:** pass 34 round 15 and pass 27 round 17 guarded non-finite vault geometry, not non-Instance objects.
**Roasted:** A number or string character/root errored on FindFirstChild, CFrame or params.
**Fixed:** probeVault returns nil for a non-Instance hum, root or character at entry.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `d45d4f6a`. Proof under `captures/movement-audit-pass36/round-06/`.
**Play check:** Press jump at an obstacle with a bad probe; the normal jump stays. Check stride and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - PlayerMoves.probeClimbWall
**New in pass 36:** pass 29 round 14 and pass 32 round 17 guarded non-finite and huge reveal geometry, not non-Instance objects.
**Roasted:** A number or string character/root errored on FindFirstChildOfClass, MoveDirection or params.
**Fixed:** probeClimbWall returns nil for a non-Instance hum, root or character at entry.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `d45d4f6a`. Proof under `captures/movement-audit-pass36/round-07/`.
**Play check:** Hold forward into a wall with a bad probe; no climb starts. Check planted feet and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - FootDust.canStep
**New in pass 36:** pass 30 round 15 guarded a non-finite speed, not a truthy non-boolean grounded flag.
**Roasted:** canStep(18, "yes") returned true.
**Fixed:** canStep requires grounded == true before the speed check.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `88430e22`. Proof under `captures/movement-audit-pass36/round-08/`.
**Play check:** Walk on the floor with a bad grounded probe; no step dust or step sound fires. Check planted feet and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - FootDust.footAt
**New in pass 36:** pass 33 round 16 guarded the root BasePart fallback, not a non-Instance character.
**Roasted:** A number or string character errored on Character:FindFirstChild.
**Fixed:** footAt returns the root fallback point for a non-Instance character.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `88430e22`. Proof under `captures/movement-audit-pass36/round-09/`.
**Play check:** Take a step with a bad character probe; the foot point falls back to root. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - FootDust.landingSurface
**New in pass 36:** pass 33 round 17 and pass 27 round 21 guarded the root BasePart and ray flags, not a non-Instance character.
**Roasted:** A number or string character entered FilterDescendantsInstances.
**Fixed:** landingSurface returns nil, nil, nil for a non-Instance character before the filter.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `88430e22`. Proof under `captures/movement-audit-pass36/round-10/`.
**Play check:** Land from a drop with a bad character probe; the landing ray is skipped. Check reversal and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - FootIK.start
**New in pass 36:** pass 25 round 11 and pass 27 round 11 guarded Health, pass 29 round 16 guarded the root BasePart, not a non-Instance character.
**Roasted:** A number or string character errored at FindFirstChildOfClass.
**Fixed:** FootIK.start returns nil, "no character" for a non-Instance character.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `4c64f2a5`. Proof under `captures/movement-audit-pass36/round-11/`.
**Play check:** Spawn with a bad start probe; foot IK builds no target or control. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - FootIK.step
**New in pass 36:** pass 34 round 08 required BaseParts before Position, but a number rig part still errored at the earlier foot.Parent read.
**Roasted:** A number root, foot or torso errored on .Parent before the BasePart guard.
**Fixed:** step returns false for a non-Instance root, foot or torso before indexing .Parent.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `4c64f2a5`. Proof under `captures/movement-audit-pass36/round-12/`.
**Play check:** Walk on stairs with a bad rig part probe; no IK write happens. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - FootIK.step
**New in pass 36:** no earlier pass guarded the IK control trio; a string target passed the truthy check and errored on CFrame.
**Roasted:** A string target or number control/attachment errored on CFrame or Enabled.
**Fixed:** step returns false for a non-Instance control, target or attachment before writing.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `4c64f2a5`. Proof under `captures/movement-audit-pass36/round-13/`.
**Play check:** Walk on stairs with a bad IK target probe; no control is written. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - StancePoseRunner.capture
**New in pass 36:** pass 34 round 05 guarded live HipHeight and pass 28 round 17 guarded recapture, not a non-Instance character passed to capture.
**Roasted:** A number or string character errored on FindFirstChildOfClass.
**Fixed:** capture returns nil for a non-Instance character.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-14/`.
**Play check:** Crouch and prone with a bad character probe; no stance pose is captured. Check crouch and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - MoveStride.publish
**New in pass 36:** pass 28 round 03 cleared stride attributes and pass 29 round 12 guarded infinite dt, not a non-Instance character passed to publish.
**Roasted:** A number errored on .Parent and a string character skipped only by luck.
**Fixed:** publish returns for a non-Instance character before reading .Parent.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-15/`.
**Play check:** Walk and sprint with a bad publish probe; no stride attribute write happens. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - MoveStride.capture
**New in pass 36:** pass 28 round 05 guarded the root and torso BaseParts, not a non-Instance character.
**Roasted:** A number or string character errored on FindFirstChildOfClass.
**Fixed:** capture returns nil for a non-Instance character.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-16/`.
**Play check:** Walk with a bad character probe; no stride capture happens. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - MoveFeel.publishArms
**New in pass 36:** pass 34 round 13 guarded round1 negative ties and earlier passes guarded arm speed and root, not a non-Instance character passed to publishArms.
**Roasted:** A number or string character errored on SetAttribute.
**Fixed:** publishArms returns for a non-Instance character.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-17/`.
**Play check:** Sprint with sprint arms and a bad publish probe; no arm attribute write happens. Check stride and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - MoveFeel.clipPitch
**New in pass 36:** pass 32 round 15 guarded armFrame root and pass 34 round 13 guarded arm rounding, not a non-Instance joint passed to clipPitch.
**Roasted:** A number or string joint errored on joint:IsA.
**Fixed:** clipPitch returns 0 for a non-Instance joint before IsA.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-18/`.
**Play check:** Sprint with sprint arms and a bad joint probe; the clip pitch reads 0. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - SprintWind.buildHost
**New in pass 36:** pass 31 round 20 guarded the root BasePart and pass 32 round 19 guarded follow root, not a non-Instance character passed to buildHost.
**Roasted:** A number or string character errored on FindFirstChild.
**Fixed:** buildHost returns false for a non-Instance character before clearHost and the root lookup.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-19/`.
**Play check:** Sprint with the wind on and a bad character probe; no wind host is built. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - Locomotion.build
**New in pass 36:** pass 29 round 16 guarded the HumanoidRootPart BasePart, not a non-Instance character passed to build.
**Roasted:** A number or string character errored on FindFirstChildOfClass.
**Fixed:** build returns false for a non-Instance character before the rig lookup.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass36_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `65a48053`. Proof under `captures/movement-audit-pass36/round-20/`.
**Play check:** Spawn and move with a bad character probe; the locomotion state does not build. Check reversal and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 36 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass36_round*.py'` -> `Ran 40 tests OK` (round 1 and the 19 later rounds each failed first on old source before the fix); all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 912 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2626 rows`.

**Stale pins updated:** none; the guarded source kept every active movement test green.

**Full suite and maintain:** `python3 scripts/maintain.py --check` was run at close: `Ran 5762 tests ... FAILED (failures=12, errors=1, skipped=1836)` with Pillow missing. The failures are outside this lane (world pass 7 round 14 FindGround pin, count mirrors and board/standing checks; full list in `captures/movement-audit-pass36/final-check/suite-failures.log`); `maintain.py --write` was not run because the full suite is not green, so the README/progress count mirror was not changed.

**State coverage:** stamina seconds clamp via `SprintStamina.seconds` (round 01); parkour plan height and vault direction via `Parkour.step` (rounds 02-03); parkour plan mode and climb phase publish, vault and climb probe guards via `PlayerMoves` (rounds 04-07); step grounded gate, foot point, landing surface via `FootDust` (rounds 08-10); foot IK start, rig part and IK control trio guards via `FootIK` (rounds 11-13); stance capture via `StancePoseRunner` (round 14); stride publish and capture via `MoveStride` (rounds 15-16); sprint arm publish and clip pitch via `MoveFeel` (rounds 17-18); sprint wind host via `SprintWind` (round 19); locomotion build via `Locomotion` (round 20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868, and check each round's Play check line above. R6 joint `C0` only, never `Right Shoulder.Transform`, no R15; gait R3 and all open owner calls unchanged.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 36 rounds are TEST ONLY.
