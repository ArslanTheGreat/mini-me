# Movement audit pass 21 (TEST ONLY)

Pass 21 for `projects/hidden-gems-beta`, started from `main` at `caf42975` (pass 20 close-out). This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Master's rule: "address all movement whether thats walking sprinting jumping crawling or vaulting".

**State coverage:** idle (rounds 07, 08, 15, 20), walking and striding (06, 07, 08, 13, 16, 17), sprinting (07, 12, 13, 17, 20), jumping (takeoff 10, air 10/15, landing 18/19), crouch/crawl (11, 12), sliding (01, 05), rolling (02, 05), vaulting (04), dashing (03, 05), wall running (05, 09), boost (05), backward and strafe (06, 08, 14). Each state keeps its own switch or guard and no state breaks another. Gait R3 (`7aef911e`) and `8231eeb9` untouched; MovePose guarded lines [35,115,143,149,193,196]; MovePoseRunner 735 lines with pins 193/194 and 535/536; `BASELINE OK`; Boofy's 13 read-only files untouched; no R15. NaN and infinite inputs are rejected at every new guard.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof here, ledger row, `FROM: BUCK` board heading in Central time, push to `main`. One close-out commit (`6b2f7ef`) missed its own heading; the follow-up close-out commit posts it for the owner record. No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds (Play checks below). Pass 21 closes on the repo side with 20 fresh rounds; MovePose and MoveClip map copies are byte-identical; HudLayout.luau is one of Boofy's read-only files and was not touched. Pass 21 added 20 fresh tests (3457 base to 3477 movement-added tests before concurrent additions); count mirror 3524 on current main after map pass 18 and pickaxe pass 16 rounds 1-3. full suite note and remaining failures are recorded in the close-out section and in docs/BUCK-HANDOFF.md and docs/WHERE-WE-ARE.md.

### Round 01 - Parkour slide switch off keeps speed (fix)
**Roasted:** Parkour.step decayed state.speed before the slide switch or ground check. Turning CFG.slide.on off mid-slide still lowered the plan speed and could push it under the slide floor and end the move through the speed guard.
**Fixed:** The slide branch now applies the decay only while CFG.slide.on is true; with the switch off the speed is left as the caller gave it, while the exit still clears height, sets the slide cooldown and marks ended.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** slide on a flat floor, then switch CFG.slide.on off mid-slide; HG_ParkourMode leaves slide at once and HG_MoveWalkSpeed does not step down from a decay frame.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - Parkour roll switch off and expiry keep speed (fix)
**Roasted:** The roll branch raised state.speed to CFG.roll.speed before checking CFG.roll.on or the timer. Turning roll off mid-roll or ending the timer on that frame still forced the plan to the roll speed floor.
**Fixed:** The roll exit check now runs first; only an active roll (R.on and state.t > 0) applies the R.speed floor, while exit clears height and marks ended.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** roll with Alt, then switch CFG.roll.on off or let the roll timer end; the plan speed is not raised and HG_ParkourMode returns to ground or air.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - Parkour dash switch off and expiry keep speed (fix)
**Roasted:** The dash branch raised state.speed to CFG.dash.speed before checking CFG.dash.on or the timer. Switching dash off mid-dash or expiring the last dash frame still raised the plan speed to the dash value.
**Fixed:** The dash exit check now runs first; only an active dash (D.on and state.t > 0) applies D.speed, while exit clears mode and marks ended.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** dash with J, then switch CFG.dash.on off mid-dash or let the timer end; HG_MoveWalkSpeed does not jump to dash speed and the dash flag clears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - Parkour vault switch off and expiry keep speed (fix)
**Roasted:** The vault branch raised state.speed to CFG.vault.speed and rewrote state.dir from vaultDir before checking CFG.vault.on or the timer. Turning vault off mid-vault or expiring it still changed speed and direction.
**Fixed:** The vault exit check now runs first, clearing height, vaultHeight, vaultDir and marking ended; only an active vault applies V.speed, sanitizes vaultDir and writes state.dir.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** vault an obstacle, then switch CFG.vault.on off mid-vault or let the arc timer end; the plan speed is not raised and vault attrs clear when it ends.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - Parkour move starts clear boost (fix)
**Roasted:** Vault, climb and stance starts cleared state.boosting, but dash, slide, roll (dive and landing) and wall run starts did not. A held L boost stayed true into those moves and its top speed could override the move plan speed.
**Fixed:** Every remaining move start in the priority block now clears state.boosting: dash, slide, dive roll, landing roll and wall run. Boost is re-entered only by the held boost block on a later frame.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** hold L boost then press J dash, Ctrl slide, Alt roll, fall-land roll or enter a wall run; HG_Boost clears for the new move and its own speed is used, not boost top speed.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - Parkour unit handles huge finite move input (fix)
**Roasted:** Parkour unit squared x and z before taking the square root. Two finite huge components overflowed to infinite magnitude, so x / m and z / m became 0 and the move direction collapsed to {0, 0} instead of a unit vector, corrupting walking, strafing and backpedal direction.
**Fixed:** unit now scales by max(abs(x), abs(z)) first, rejects magnitudes under 0.01, and divides the scaled components by their finite magnitude so a huge finite move still yields a unit direction.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, strafe and backpedal with a large finite move input via probe; Parkour returns a unit direction with finite components and HG_ParkourDir never becomes {0, 0} or NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - MovePose infinite dt guard for alpha and step (fix)
**Roasted:** MovePose.alpha accepted infinite dt because only dt <= 0 was rejected, so 1 - 0.1 ^ (inf / seconds) returned 1 and every eased turn, lean and pose snapped in one frame. MovePose.step also let infinite dt through to beat timing and row easing.
**Fixed:** alpha now returns 0 for infinite dt, and step normalizes infinite dt to 0 in place; guarded line anchors [35,115,143,149,193,196] stay unchanged and the line count is untouched.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** drive walk, sprint, idle and air with a probe dt of inf; pose values stay at their prior values with no one-frame snap and no NaN attribute.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - MovePose travel axis handles huge finite inputs (fix)
**Roasted:** MovePose.travelAxis and axisStep squared f, r and the step result before taking magnitude. Huge finite move or target values overflowed to infinite magnitude and returned (0, 0) instead of a normalized swing axis, so a fast diagonal or backpedal could lose its leg swing direction.
**Fixed:** Both helpers now scale by max(abs(right), abs(forward)) first and compute magnitude from the scaled components, keeping the 1e-6 zero fallback and returning a finite unit axis.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** strafe, backpedal and diagonal walk with large finite move values; HG_Stride axis stays finite and unit length, never (0, 0).
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - PlayerMoves wall run velocity guard (fix)
**Roasted:** While wall running, PlayerMoves copied root.AssemblyLinearVelocity.X and Z straight into a new velocity with Y zero. A NaN or infinite horizontal component was written straight back every frame, so the wall run kept a poisoned velocity instead of falling back to zero.
**Fixed:** The wall run block now checks X, Y and Z for NaN or infinite values and replaces a corrupt velocity with Vector3.zero before the existing Vector3.new(v.X, 0, v.Z) write; the pinned wall run write line is unchanged.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** wall run with a probe forcing a NaN or infinite horizontal velocity; the horizontal velocity resets to zero and the run continues finite with no NaN position.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - PlayerMoves JumpRequest fresh press consume order (fix)
**Roasted:** JumpRequest marked usedJumpPress only after the max jump and 0.2 s air delay gates. A fresh press blocked by either gate stayed unconsumed, so a held JumpRequest repeat with the same token could spend the double jump later without a new press.
**Fixed:** After confirming jumpPressToken differs from usedJumpPress, JumpRequest now records usedJumpPress = jumpPressToken before reading the clock and before the max jump and air delay returns; the grounded path still consumes the press as before.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** in air with one jump left, press Space inside the 0.2 s delay or at max jumps and keep it held or repeat JumpRequest with the same token; no extra double jump happens until a fresh press arrives.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - PlayerMoves respawn clears stale stance fields at once (fix)
**Roasted:** On CharacterAdded, PlayerMoves reset HG_Stance and HG_Climb at once but left the old HG_StanceHeight, HG_StanceSpeed, HG_StanceStamina, HG_ClimbPhase, HG_ClimbTop and HG_ParkourMode attributes on the player and new character until the 0.6 s resetSpawn settle. A new body could inherit crouch or prone height and stamina values before the settle ran.
**Fixed:** The immediate CharacterAdded clear now also resets HG_StanceHeight, HG_StanceSpeed, HG_StanceStamina to 0, HG_ClimbPhase to none, HG_ClimbTop to 0 and HG_ParkourMode to ground on the player, and the body copies of stance height, climb phase and climb top on the character, before the 0.6 s wait.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch or prone, climb a wall, then respawn; before 0.6 s the new body reads HG_Stance stand, HG_StanceHeight 0, HG_StanceSpeed 0, HG_StanceStamina 0, HG_ClimbPhase none, HG_ClimbTop 0 and HG_ParkourMode ground.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - PlayerMoves stepSprint infinite Health guard (fix)
**Roasted:** stepSprint's first guard rejected zero, negative and NaN Health but accepted positive infinite Health, because the check only asked whether Health > 0. A body with infinite Health kept sprint state, speed writes and stamina calls active instead of stopping and clearing HG_Sprint and HG_SprintBurst.
**Fixed:** A new guard right after the pinned existing guard stops stepSprint when Health is a number with infinite magnitude, clearing active, burstLeft, lastSprint, lastBurst, HG_Sprint and HG_SprintBurst and returning before any move, speed or stamina work.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** force Health to inf via probe while idle, sprinting or crouched; HG_Sprint and HG_SprintBurst clear, WalkSpeed is no longer driven and no NaN or infinite attribute appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - MoveFeel left arm sprint with tool (fix)
**Roasted:** The sprint arm gate used if rightAllowed and HG_Sprint == true, so carrying a tool or having HG_IKControl disabled the entire sprint target. The left shoulder lost its extra swing even though the comments and apply code only skip the right shoulder when rightAllowed is false.
**Fixed:** The sprint target now checks only HG_Sprint; rightAllowed still gates only the right shoulder apply, so the left shoulder gets the extra swing while a tool or IK holds the right arm.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint with a tool equipped or HG_IKControl present; HG_RunArmsWeight rises, HG_RunArmsExtraLeft is non-zero and the left shoulder animates while Right Shoulder.Transform is never written and the right shoulder stays on its base C0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - MovePoseRunner turn infinite dt guard (fix)
**Roasted:** MovePoseRunner.turn rejected NaN and negative dt but accepted infinite dt, so the turn and lean ease ran with infinite dt and snapped the facing and every deferred row in one frame.
**Fixed:** The turn dt guard now also rejects math.abs(dt) == math.huge and sets dt to 0 in place; MovePoseRunner stays 735 lines with pinned lines 193/194 and 535/536 unchanged.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, strafe, backpedal and turn with a probe dt of inf; heading and lean hold their previous values without a one-frame snap and no NaN attribute appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - MovePoseRunner tick infinite Health guard (fix)
**Roasted:** MovePoseRunner.tick rejected non-positive and NaN Health but accepted positive infinite Health, so a body with infinite Health kept driving stride and pose writes instead of stopping and clearing the tracks.
**Fixed:** The tick guard now also rejects a numeric Health with infinite magnitude in the same line condition; MovePoseRunner stays 735 lines and the pinned lines 193/194 and 535/536 are unchanged.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, jump or idle then force Health to inf via probe; pose and stride writes stop, tracks clear and no NaN or infinite pose attribute appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - MoveStride capture and last position finite guards (fix)
**Roasted:** MoveStride capture stored root.Position as lastPos without checking it, and frame trusted state.lastPos after its new-position guard. A NaN or infinite root position or stale lastPos made delta and the stride swing non-finite or wrote hips from a corrupt origin.
**Fixed:** capture now refuses a character whose root.Position fails finiteVector, and frame replaces a non-finite state.lastPos with the current finite position before computing delta; the existing finite here guard and restore path stay in place.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint the R6 stride, then corrupt root position or lastPos via probe; MoveStride refuses or resets the baseline and no hip C0 or stride phase becomes NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - MoveClip phaseStep overflow guard (fix)
**Roasted:** MoveClip.phaseStep divided finite speed by stride and multiplied by dt without checking the product. Huge finite speed or dt overflowed step to infinity, and infinity modulo 1 returned NaN, poisoning the walk and sprint phase.
**Fixed:** phaseStep now returns the old phase p0 when step or the wrapped next phase is NaN or infinite, keeping normal finite walking and sprinting phase advances unchanged.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint with a probe passing huge finite speed or dt; HG_StridePhase and MoveClip phase stay at the previous finite value with no NaN or infinite phase.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - Landing landed fall speed fallback (fix)
**Roasted:** Landing.start's Landed handler used local v = state.fallSpeed or math.abs(root.AssemblyLinearVelocity.Y). In Luau zero is truthy, and an invalid saved value was not cleaned, so a landing frame where the Heartbeat accumulator had not yet run or held NaN passed 0 or NaN to Landing.landed instead of the downward root velocity.
**Fixed:** The Landed handler now sanitizes root velocity Y, uses state.fallSpeed only when it is a finite positive number, otherwise falls back to math.abs(vy), resets state.fallSpeed to 0 and passes the cleaned fall speed to Landing.landed.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** fall and land, including a frame where state.fallSpeed is still 0; Landing.landed gets the real downward speed, damage and crater tiers match the fall, and HG_Damage is finite.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - FootDust crater surface finite guards (fix)
**Roasted:** FootDust.showCrater accepted a landing normal, position and fall height without finite checks. A NaN or infinite normal passed normal.Y < cos(maxTilt) because NaN comparisons are false, then hit CFrame.lookAt or normal:Cross with invalid vectors; NaN fall height sized and threw chunks from non-finite values.
**Fixed:** showCrater now rejects non-finite position components, non-finite normal components and a non-number, NaN, infinite or below-minFall fallHeight before the tilt and crater pool work.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** land on a flat top with a corrupt normal, position or fall height via probe; no crater or chunks are created and no error or NaN part size appears; a normal landing still makes the crater.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - Locomotion pick finite WalkSpeed and pass 21 close-out (fix)
**Roasted:** Locomotion.pick compared raw humanoid.WalkSpeed >= sprintSpeed - 1 for the run label. A NaN WalkSpeed failed the comparison and labeled a moving body walk, while an infinite WalkSpeed passed and labeled a walk as run even without HG_Sprint.
**Fixed:** pick now reads WalkSpeed into walkSpeed, resets nil, NaN, infinite or negative values to 0, and compares walkSpeed for the sprint label; the sprint gate prefix and crouch/prone exclusions stay intact. The round also closes pass 21 on the repo side with report, ledger, board, progress, handoff and where updates.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** idle, walk, strafe and crouch with normal WalkSpeed; then force WalkSpeed to inf or NaN via probe: HG_MoveState stays walk or idle, never run from a corrupt speed, and crouch stays walk.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Pass 21 close-out

Pass 21 closed on the repo side (TEST ONLY). Every round from 01 to 20 failed first on old source, passed after its fix, and stays TEST ONLY. **Full suite on current main at 3524 tests (after pickaxe pass 16 rounds 1-3 landed):** `Ran 3524 tests in 134.637s`, `FAILED (failures=6, errors=1, skipped=309)`. The two count-mirror failures from 3521 vs 3524 were fixed by this close-out mirror sync to 3524 and pass in focused checks. Movement side: 0 failures; all 20 pass 21 tests pass; movement-side stale pins were updated in `test_movement_pass16` (rounds 02, 03, 04 dt guards) and `test_movement_pass17` (round 02 MovePose map copy parity) for the new infinite dt guards. Remaining failures are outside movement and were left alone: `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call; also flags pass 21 close-out commit `6b2f7ef` which missed its own heading, noted below); `test_drift_checks_fog_end_environment_and_ground_fields` (`test_map_pass11_round1`, EnvironmentDiffuseScale 0.28 vs 0.20 pin, lighting/map lane); `test_tool_cooldown_and_all_eight_tier_gaps` (`test_r6_audit_round10` old `PickaxeTiers.HIT_INTERVAL` pin, pickaxe pass 16 lane); `test_the_boards_are_not_silent` (BOARD-BUFFY/BOARD-BOOFY silence read with UTC clock on mixed Central headings, board/standing-rules side); ERROR `test_light_pass2_round1` (missing `light2_helpers` import, lighting audit pass 2 lane). Pass 21 close-out commit `6b2f7ef` touched docs and tests without its own board heading; the close-out follow-up commit posts the heading and cannot rewrite shared `main` history. `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md` were updated; `SAVE-LOCK.md` untouched; Boofy's 13 read-only files untouched; R6/C0 only, never `Right Shoulder.Transform`, no R15.

**Play checks owed (all TEST ONLY; TahaLaptop Studio, R6, Master's MP4 clips):**

- Round 01: slide on a flat floor, then switch CFG.slide.on off mid-slide; HG_ParkourMode leaves slide at once and HG_MoveWalkSpeed does not step down from a decay frame.
- Round 02: roll with Alt, then switch CFG.roll.on off or let the roll timer end; the plan speed is not raised and HG_ParkourMode returns to ground or air.
- Round 03: dash with J, then switch CFG.dash.on off mid-dash or let the timer end; HG_MoveWalkSpeed does not jump to dash speed and the dash flag clears.
- Round 04: vault an obstacle, then switch CFG.vault.on off mid-vault or let the arc timer end; the plan speed is not raised and vault attrs clear when it ends.
- Round 05: hold L boost then press J dash, Ctrl slide, Alt roll, fall-land roll or enter a wall run; HG_Boost clears for the new move and its own speed is used, not boost top speed.
- Round 06: walk, strafe and backpedal with a large finite move input via probe; Parkour returns a unit direction with finite components and HG_ParkourDir never becomes {0, 0} or NaN.
- Round 07: drive walk, sprint, idle and air with a probe dt of inf; pose values stay at their prior values with no one-frame snap and no NaN attribute.
- Round 08: strafe, backpedal and diagonal walk with large finite move values; HG_Stride axis stays finite and unit length, never (0, 0).
- Round 09: wall run with a probe forcing a NaN or infinite horizontal velocity; the horizontal velocity resets to zero and the run continues finite with no NaN position.
- Round 10: in air with one jump left, press Space inside the 0.2 s delay or at max jumps and keep it held or repeat JumpRequest with the same token; no extra double jump happens until a fresh press arrives.
- Round 11: crouch or prone, climb a wall, then respawn; before 0.6 s the new body reads HG_Stance stand, HG_StanceHeight 0, HG_StanceSpeed 0, HG_StanceStamina 0, HG_ClimbPhase none, HG_ClimbTop 0 and HG_ParkourMode ground.
- Round 12: force Health to inf via probe while idle, sprinting or crouched; HG_Sprint and HG_SprintBurst clear, WalkSpeed is no longer driven and no NaN or infinite attribute appears.
- Round 13: sprint with a tool equipped or HG_IKControl present; HG_RunArmsWeight rises, HG_RunArmsExtraLeft is non-zero and the left shoulder animates while Right Shoulder.Transform is never written and the right shoulder stays on its base C0.
- Round 14: walk, strafe, backpedal and turn with a probe dt of inf; heading and lean hold their previous values without a one-frame snap and no NaN attribute appears.
- Round 15: walk, jump or idle then force Health to inf via probe; pose and stride writes stop, tracks clear and no NaN or infinite pose attribute appears.
- Round 16: walk and sprint the R6 stride, then corrupt root position or lastPos via probe; MoveStride refuses or resets the baseline and no hip C0 or stride phase becomes NaN.
- Round 17: walk and sprint with a probe passing huge finite speed or dt; HG_StridePhase and MoveClip phase stay at the previous finite value with no NaN or infinite phase.
- Round 18: fall and land, including a frame where state.fallSpeed is still 0; Landing.landed gets the real downward speed, damage and crater tiers match the fall, and HG_Damage is finite.
- Round 19: land on a flat top with a corrupt normal, position or fall height via probe; no crater or chunks are created and no error or NaN part size appears; a normal landing still makes the crater.
- Round 20: idle, walk, strafe and crouch with normal WalkSpeed; then force WalkSpeed to inf or NaN via probe: HG_MoveState stays walk or idle, never run from a corrupt speed, and crouch stays walk.
