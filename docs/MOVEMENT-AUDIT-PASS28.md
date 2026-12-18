# Movement audit pass 28 (repo side, R6, TEST ONLY)

Pass 28 runs on `main` after the closed pass 27 (`b7d0f10b`, `docs/MOVEMENT-AUDIT-PASS27.md`) and the complete v794 baseline. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass28/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** every round names what it does that pass 27 and passes 1 to 26 did not. Pass 28 adds new guards in MovePose.leanFor/ease, MoveStride publish/frame/capture, MoveFeel.armFrame, PlayerMoves press/stance entries, Parkour.canClimb/canVault flags, FootDust stored air fields/live speed/fractional pitch, MovementClips huge finite scaling, MovePoseRunner zero-length cleanup and purge cap, StancePoseRunner frame/readStance, and FootIK start/targetFor.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.leanFor` | MovePose | `48504ef2` | TEST ONLY |
| 2 | `MovePose.ease` | MovePose | `b19b5005` | TEST ONLY |
| 3 | `MoveStride.publish` | MoveStride | `d2b154df` | TEST ONLY |
| 4 | `MoveStride.frame` | MoveStride | `31b303f5` | TEST ONLY |
| 5 | `MoveStride.capture` | MoveStride | `97049dad` | TEST ONLY |
| 6 | `MoveFeel.armFrame` | MoveFeel | `c9fcfc93` | TEST ONLY |
| 7 | `PlayerMoves.press` | PlayerMoves | `718619ff` | TEST ONLY |
| 8 | `PlayerMoves requestStance/cycleStance/stepSprint` | PlayerMoves trims whitespace on stance names in requestStance, the stepSprint attribute read and cycleStance | `fc93737e` | TEST ONLY |
| 9 | `Parkour.canClimb` | Parkour | `9f3dac1e` | TEST ONLY |
| 10 | `Parkour.canVault` | Parkour | `0c6f8369` | TEST ONLY |
| 11 | `FootDust.step` | FootDust | `09d4d504` | TEST ONLY |
| 12 | `FootDust.step` | FootDust | `ff9ecbc7` | TEST ONLY |
| 13 | `FootDust.playStep` | FootDust | `413d4e4b` | TEST ONLY |
| 14 | `MovementClips.choose` | MovementClips | `a5da9903` | TEST ONLY |
| 15 | `MovePoseRunner.trackFor` | MovePoseRunner | `542ee210` | TEST ONLY |
| 16 | `MovePoseRunner.purge` | MovePoseRunner | `e79cf260` | TEST ONLY |
| 17 | `StancePoseRunner.frame` | StancePoseRunner | `240b0b44` | TEST ONLY |
| 18 | `StancePoseRunner.readStance` | StancePoseRunner | `6d59b2c2` | TEST ONLY |
| 19 | `FootIK.start` | FootIK | `b25a3a64` | TEST ONLY |
| 20 | `FootIK.targetFor` | FootIK | `8e2fe398` | TEST ONLY |

## Round details

### Round 01 - MovePose.leanFor (fix)
**New in pass 28:** MovePose.leanFor now checks type(speed) == "number" before comparing with the walk speed. Pass 27 round 03 guarded state.speed in step; this exported helper is new.
**Roasted:** LeanFor compared a string or table speed with the walk baseline and errored instead of returning the walk lean.
**Fixed:** leanFor normalizes a non-number speed to nil before the existing numeric and NaN guard, so it returns the walk lean.
**Verified:** TEST ONLY. Round 01 test `scripts/test/test_movement_pass28_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `48504ef2`. Proof under `captures/movement-audit-pass28/round-01/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint with the turn lean: the travel pitch stays 3 at a walk and 8 at a sprint; a bad speed probe returns the walk lean. Check the lean into turn in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 02 - MovePose.ease (fix)
**New in pass 28:** MovePose.ease sanitizes both current and target operands before blending. Pass 27 round 03 sanitized state.speed and sprint in step; the shared ease helper is new.
**Roasted:** Ease blended a NaN, infinite or non-number current or target and wrote a bad pose value or errored.
**Fixed:** ease normalizes current and target with tonumber and resets a non-finite current to 0 and target to current before the blend.
**Verified:** TEST ONLY. Round 02 test `scripts/test/test_movement_pass28_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b19b5005`. Proof under `captures/movement-audit-pass28/round-02/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint, crouch and prone transitions: each pose settles smoothly; a bad ease probe keeps the last good value instead of NaN. Check stride and lean easing in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 03 - MoveStride.publish (fix)
**New in pass 28:** MoveStride.publish now clears HG_StridePhase, HG_StrideTarget, HG_StrideDirection and HG_StrideScale when inactive. Pass 25 round 17 cleared only Separation, Cadence and Speed.
**Roasted:** When stride became inactive the four remaining proof attributes kept their last live values on the character.
**Fixed:** publish sets Phase and Target and Scale to 0 and Direction to forward in the inactive branch after the pass 25 zeros.
**Verified:** TEST ONLY. Round 03 test `scripts/test/test_movement_pass28_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `d2b154df`. Proof under `captures/movement-audit-pass28/round-03/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Stand still or stop after a sprint: the stride proof on the character returns to phase 0, forward and scale 0. Check planted feet and stride reset in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 04 - MoveStride.frame (fix)
**New in pass 28:** MoveStride.frame now recaptures a replaced Humanoid or hip joints under the same character. No prior round checked live rig identity in frame.
**Roasted:** A rig rebuild under the same character kept the stale capture and used dead hip joints or a dead Humanoid.
**Fixed:** frame builds a staleRig check for the live Humanoid and both hip joints, restores the old capture and captures the new rig.
**Verified:** TEST ONLY. Round 04 test `scripts/test/test_movement_pass28_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `31b303f5`. Proof under `captures/movement-audit-pass28/round-04/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Respawn or rebuild the R6 rig while moving: the leg stride returns on the new hips instead of freezing. Check stride and knee lift in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 05 - MoveStride.capture (fix)
**New in pass 28:** MoveStride.capture now requires the named HumanoidRootPart and Torso to be BaseParts before reading Position and joints.
**Roasted:** A Folder named HumanoidRootPart or Torso passed the truthy check and failed later on Position or joint reads.
**Fixed:** capture rejects root or torso that is not a BasePart with the same nil return as a missing part.
**Verified:** TEST ONLY. Round 05 test `scripts/test/test_movement_pass28_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `97049dad`. Proof under `captures/movement-audit-pass28/round-05/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Stock R6 character walks and sprints: stride still drives both hips; a decoy Folder named Torso is ignored. Check stride and planted feet in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 06 - MoveFeel.armFrame (fix)
**New in pass 28:** MoveFeel.armFrame treats infinite Health as dead before the Health <= 0 check. Pass 27 round 09 recaptured shoulders and pass 21 guarded sprint arm speed, not infinite Health.
**Roasted:** An infinite Health value passed the NaN check and the dead check, so armFrame kept driving the arms on a dead body.
**Fixed:** armFrame forgets the character and returns when math.abs(humanoid.Health) == math.huge, before the dead check.
**Verified:** TEST ONLY. Round 06 test `scripts/test/test_movement_pass28_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c9fcfc93`. Proof under `captures/movement-audit-pass28/round-06/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint arm swing and death: the right arm lean stops when Health is infinite. Check reversal and arm lead in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 07 - PlayerMoves.press (fix)
**New in pass 28:** PlayerMoves.press now accepts only boolean true so a string or number cannot request sprint.
**Roasted:** A truthy non-boolean on value set requested and held sprint on.
**Fixed:** press normalizes on with on == true before writing requested.
**Verified:** TEST ONLY. Round 07 test `scripts/test/test_movement_pass28_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `718619ff`. Proof under `captures/movement-audit-pass28/round-07/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Hold Shift to sprint and release: sprint starts and stops cleanly; a string or number probe is rejected. Check stride and lean into turn in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 08 - PlayerMoves requestStance/cycleStance/stepSprint (fix)
**New in pass 28:** PlayerMoves trims whitespace on stance names in requestStance, the stepSprint attribute read and cycleStance. Pass 27 round 19 trimmed Parkour input.stance, not these PlayerMoves control entries.
**Roasted:** A padded stance name such as " Crouch " missed the stance table and fell back to stand or cycled to the wrong stance.
**Fixed:** requestStance, stepSprint and cycleStance lower and trim the name with string.match before lookup.
**Verified:** TEST ONLY. Round 08 test `scripts/test/test_movement_pass28_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `fc93737e`. Proof under `captures/movement-audit-pass28/round-08/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Press C to cycle stand, crouch and prone and use the HUD stance button: a padded stance request still lands on the right stance. Check planted feet in crouch in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 09 - Parkour.canClimb (fix)
**New in pass 28:** Parkour.canClimb validates wall.normal before wallTilt, refusing a missing, non-table, non-finite or zero normal. Pass 22 kept wallTilt returning 0 for a zero normal; canClimb now refuses it directly.
**Roasted:** A wall with a missing or zero normal passed the tilt check and could start a climb.
**Fixed:** canClimb reads wall.normal, rejects a non-table, rejects non-finite components and rejects a zero-length vector before the tilt check.
**Verified:** TEST ONLY. Round 09 test `scripts/test/test_movement_pass28_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `9f3dac1e`. Proof under `captures/movement-audit-pass28/round-09/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk into a plain wall and climb: a real wall still climbs; a probe with no normal or a zero normal does not. Check knee lift and lean into turn in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 10 - Parkour.canVault (fix)
**New in pass 28:** Parkour.canVault accepts only nil or boolean true for flat and floorBehind while keeping the legacy plain obstacle API. Pass 27 round 16 guarded probeVault vectors, not these flags.
**Roasted:** Explicit strings, numbers or other truthy values for flat or floorBehind passed canVault because only false was checked.
**Fixed:** canVault rejects flat or floorBehind that is not nil and not true.
**Verified:** TEST ONLY. Round 10 test `scripts/test/test_movement_pass28_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0c6f8369`. Proof under `captures/movement-audit-pass28/round-10/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Run at a low obstacle and vault: a real probe with true flags vaults; a bad flag probe falls back to a normal jump. Check knee lift and reversal in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 11 - FootDust.step (fix)
**New in pass 28:** FootDust.step resets a corrupted stored airTime to 0 and a non-finite airPeak to the current root height before the landing test. Pass 18 round 12 guarded infinite dt and pass 20 round 17 guarded landed fall height, not these stored air fields.
**Roasted:** A corrupted stored airTime or airPeak made the landing drop NaN and skipped landing dust and craters.
**Fixed:** step sanitizes state.airTime and state.airPeak before the wasAir landing block.
**Verified:** TEST ONLY. Round 11 test `scripts/test/test_movement_pass28_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `09d4d504`. Proof under `captures/movement-audit-pass28/round-11/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Jump and land on flat ground and stairs: dust and crater still fire; a corrupted air tracker probe still lands. Check planted feet on landing in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 12 - FootDust.step (fix)
**New in pass 28:** FootDust.step now sanitizes a non-finite horizontal velocity speed to zero. Pass 27 round 20 guarded stored gait phase, not the live velocity speed.
**Roasted:** A NaN or infinite horizontal AssemblyLinearVelocity speed reached canStep and stopped step sounds and gait phase.
**Fixed:** step checks the horizontal magnitude speed for non-number, NaN and infinity and sets it to 0 before canStep.
**Verified:** TEST ONLY. Round 12 test `scripts/test/test_movement_pass28_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ff9ecbc7`. Proof under `captures/movement-audit-pass28/round-12/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint on ground: step sounds and dust keep the same cadence; a bad velocity probe counts as still. Check stride and planted feet in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 13 - FootDust.playStep (fix)
**New in pass 28:** FootDust.playStep floors a fractional stored pitch index after the pass 24 guard. Pass 24 round 10 reset non-number, NaN and infinite pitch, but a finite fractional pitch still indexed pitches with a fraction.
**Roasted:** A finite fractional stored pitch produced a fractional state.pitch and pitches[state.pitch] was nil, so PlaybackSpeed became nil.
**Fixed:** playStep floors state.pitch after the pinned modulo step and before indexing pitches.
**Verified:** TEST ONLY. Round 13 test `scripts/test/test_movement_pass28_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `413d4e4b`. Proof under `captures/movement-audit-pass28/round-13/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint step sounds: pitch cycles through the configured list; a fractional pitch probe still plays at a valid pitch. Check stride and foot contacts in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 14 - MovementClips.choose (fix)
**New in pass 28:** MovementClips.choose scales huge finite wish and facing vectors by their max axis before normalizing, keeping the 0.05 magnitude threshold and the forward fallback.
**Roasted:** A huge finite wish or facing component such as 1e200 overflowed Magnitude in Unit and produced a zero or NaN direction.
**Fixed:** choose sanitizes both vectors, divides by the max axis, keeps the 0.05 threshold and normalizes the scaled vector.
**Verified:** TEST ONLY. Round 14 test `scripts/test/test_movement_pass28_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a5da9903`. Proof under `captures/movement-audit-pass28/round-14/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Strafe and reverse while walking and sprinting: left and right clips still select correctly; a huge vector probe still picks the right direction. Check stride and reversal in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 15 - MovePoseRunner.trackFor (fix)
**New in pass 28:** MovePoseRunner.trackFor destroys an unplayable zero-length built track when no fallback exists. Pass 27 round 07 validated the state key and fallback path, not this leak. MovePoseRunner stays 735 lines with pins 193/194 and 535/536.
**Roasted:** A zero-length clip with no fallback was loaded, left alive and not cached, leaking an animation track on every call.
**Fixed:** trackFor destroys built before returning nil in the final length guard, on the same line count.
**Verified:** TEST ONLY. Round 15 test `scripts/test/test_movement_pass28_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `542ee210`. Proof under `captures/movement-audit-pass28/round-15/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Idle, walk, run, jump and fall: clips still load and fall back normally; a zero-length probe destroys its track. Check stride and knee lift in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 16 - MovePoseRunner.purge (fix)
**New in pass 28:** MovePoseRunner.purge now removes up to 32 stray tracks instead of 6. No prior round tested the purge cap.
**Roasted:** A character with more than six extra playing tracks kept stray tracks after purge and played blended poses.
**Fixed:** the purge loop cap rises from 6 to 32.
**Verified:** TEST ONLY. Round 16 test `scripts/test/test_movement_pass28_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e79cf260`. Proof under `captures/movement-audit-pass28/round-16/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Switch between walk, sprint, crouch and jump quickly: only the wanted animation track remains; a probe with eight stray tracks cleans all eight. Check stride and reversal in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 17 - StancePoseRunner.frame (fix)
**New in pass 28:** StancePoseRunner.frame recaptures a replaced Humanoid, root or hip joints under the same character. Pass 27 round 13 guarded publish HipHeight and round 19 trimmed Parkour input, not replaced rig parts.
**Roasted:** A rig rebuild under the same character kept the stale capture and reused dead joints or a dead Humanoid.
**Fixed:** frame builds a staleRig check for the live Humanoid, root and hip joints, restores the old pose and captures the new rig.
**Verified:** TEST ONLY. Round 17 test `scripts/test/test_movement_pass28_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `240b0b44`. Proof under `captures/movement-audit-pass28/round-17/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Crouch and prone after a respawn or rig rebuild: the stance pose still drives the new hips. Check planted feet and lean in crouch in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 18 - StancePoseRunner.readStance (fix)
**New in pass 28:** StancePoseRunner.readStance trims and lowercases the direct HG_Stance attribute before StancePose.normalize. Pass 27 round 19 trimmed Parkour input.stance, not this client attribute reader.
**Roasted:** A padded HG_Stance value such as " Crouch " did not match crouch or prone and fell back to stand.
**Fixed:** readStance trims raw attribute text with string.match before StancePose.normalize.
**Verified:** TEST ONLY. Round 18 test `scripts/test/test_movement_pass28_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `6d59b2c2`. Proof under `captures/movement-audit-pass28/round-18/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Set HG_Stance on the character or player to crouch and prone: the stance applies; a padded value still applies. Check planted feet and knee lift in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 19 - FootIK.start (fix)
**New in pass 28:** FootIK.start requires the named HumanoidRootPart and Torso to be BaseParts after the pass 27 health guards.
**Roasted:** A Folder named HumanoidRootPart or Torso passed the truthy rig check and failed later on BasePart and IK reads.
**Fixed:** start rejects a root or torso that is not a BasePart with nil, no rig.
**Verified:** TEST ONLY. Round 19 test `scripts/test/test_movement_pass28_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b25a3a64`. Proof under `captures/movement-audit-pass28/round-19/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk on stairs and flat ground: feet still plant; a decoy Folder rig is rejected without controls. Check planted feet in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.
### Round 20 - FootIK.targetFor (fix)
**New in pass 28:** FootIK.targetFor resets non-finite foot coordinates and delta to zero before building the target. Pass 22 round 17 guarded planted weight, not targetFor.
**Roasted:** A NaN or infinite foot coordinate or delta produced a NaN or infinite target Vector3.
**Fixed:** targetFor sanitizes the three foot components and delta, then adds the safe delta to Y.
**Verified:** TEST ONLY. Round 20 test `scripts/test/test_movement_pass28_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8e2fe398`. Proof under `captures/movement-audit-pass28/round-20/`; heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and land on stairs and flat ground: planted feet keep the animation place and only height changes; a bad target probe stays finite. Check planted feet in MP4 clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames on TahaLaptop against Master's MP4 clips 8865 to 8868 are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 28 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass28_round*.py'` -> `Ran 40 tests OK`; all movement tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 592 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `TEST ONLY` rows include 20 `movement pass 28` rows; `PLAY FRAME: 0 rows`.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5015 tests in 105.260s`; `FAILED (failures=11, skipped=1871)`. Eleven outside-lane failures remain and are not edited here: card pass 7 rounds 05/06/18 (card lane, 3), count mirror README/feed (2, test count changed by other lanes while the suite is red), NPC pass 2 round 06 (NPC lane, 1), pickaxe pass 23 rounds 16/17 (pickaxe lane, 2), world pass 2 round 17, world pass 2 round 2 apply_state and world pass 6 round 14 (world lane, 3). `python3 scripts/maintain.py --check` exits 1 on the same suite failures, so `python3 scripts/maintain.py --write` was not run and the count mirror is not changed here. Owner lanes need to refresh those pins and the count mirror.

**State coverage:** idle, walk and run clip/state selection by MovePoseRunner.trackFor/purge (rounds 15 and 16) and MovementClips.choose (round 14); sprint and beat easing by MovePose.leanFor/ease (rounds 01 and 02), PlayerMoves.press (round 07) and MoveFeel.armFrame (round 06); stride and hips by MoveStride.publish/frame/capture (rounds 03, 04 and 05); stance and grounded body by StancePoseRunner.frame/readStance (rounds 17 and 18) and PlayerMoves stance entries (round 08); dust and landing by FootDust.step/playStep (rounds 11, 12 and 13); climb/vault by Parkour.canClimb/canVault (rounds 09 and 10); planted feet by FootIK.start/targetFor (rounds 19 and 20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868. Check each round's Play check line above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 28 rounds are TEST ONLY.
