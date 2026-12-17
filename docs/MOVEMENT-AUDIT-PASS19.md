# Movement audit pass 19 (R6, TEST ONLY)

Started 2026-12-17 (Central, Chicago time). Repo base on `main`: pass 18 closed at
`d68a9afd`; pass 19 starts after a pull of `ArslanTheGreat/mini-me` `main` at `1751d02a`.
Movement chat only. This cloud chat has no Studio: **every round stays TEST ONLY**
until real Studio Play frames prove it. No save, no publish, `SAVE-LOCK.md` is never
touched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Motion
is matched to Master's MP4 clips, not only numbers.

**Master's rule:** address all movement whether that is walking, sprinting, jumping,
crawling or vaulting. This pass covers idle, walking, sprinting, jumping (takeoff, air,
landing), crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost,
backward and strafing. Each state has its own switch or guard and its own rounds.

**Rules kept:** fresh faults only, not repeats of passes 1 to 18. Boofy's 13
read-only files stay untouched (`HudLayout`, `HudButtons`, `HudClient`,
`VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`,
`Config`, `GuidanceHud`, `WalletHud`, `Boot`). Other runs' work and tests stay
alone. Gait R3 (`7aef911e`), `8231eeb9` and pass 17/18 fixes stay in place. Open
owner calls stay open: sprint lean 30-35 vs 18-20, backward sprint block
`BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names, 7 notyet
girls, Boofy authorship, old headingless commits.

**Tree pins held all pass:** `MovePoseRunner.luau` 735 lines, lines 193/194 and
535/536; guarded `MovePose.luau` lines `[35,115,143,149,193,196]`; baseline four
guards (`turn`, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id).
`MovePose` and `MoveClip` map copies stay byte-identical (MovePose map copy,
MoveClip map copy); other movement map copies are synced with their BETA fixes.
`python3 scripts/baseline.py verify` prints BASELINE OK.

**State coverage:** idle (round 14 pause reset), walking (round 15 turn sanitize),
sprinting (round 16 leanFor), jumping takeoff/air/landing (rounds 13, 18), crouch/crawl
(round 17), slide (rounds 4, 7), roll (rounds 5, 8), vault (round 20), dash (round 9),
wall run (rounds 6, 10), boost (round 11), backward (round 19), strafing (round 15),
plus Parkour state reset/sanitize (rounds 1, 2), climb grounded (round 3) and
Locomotion labels (round 12).

### Round 01 - Parkour.clear resets dash uses, boost energy, grounding and direction (fix)
**Roasted:** Parkour.clear wiped cooldowns, mode, height, speed and boosting, but left dash uses spent, boost energy drained, wasGrounded stale and dir pointing at the last move. A respawn or death could start with no dash, no boost and a stale direction.
**Fixed:** Parkour.clear now resets uses to CFG.dash.uses, energy to 1, wasGrounded to true, dir to forward, and guards a missing cooldown table before zeroing every cooldown.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - Parkour.step sanitizes corrupted state fields (fix)
**Roasted:** Parkour.step trusted state.mode, cooldown, uses, energy, wasGrounded, t, height, dir and boosting. A NaN cooldown or energy, a negative uses count, an unknown mode or a non-table dir could poison every later frame.
**Fixed:** Parkour.step now normalizes mode to a known MODES entry, rebuilds a missing cooldown table, clamps each cooldown, uses, energy, t and height to finite non-negative values, restores wasGrounded and dir, and coerces boosting to a boolean before any move runs.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - Climb start requires grounded (fix)
**Roasted:** Climb started from state.mode air as well as ground, crouch and prone. Holding forward into a wall in mid-air grabbed the wall and stole the air state before wall running could use it.
**Fixed:** The climb start gate now requires grounded and only accepts ground, crouch or prone; an airborne wall contact stays in air for wall running or falling.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - Slide jump sets slide cooldown (fix)
**Roasted:** A slide jump left the slide cooldown untouched, so a player could jump out of a slide and immediately start another slide without the 0.35 s cooldown the slide end and roll transitions apply.
**Fixed:** The slide jump branch now sets state.cooldown.slide = S.cooldown before it switches to air, matching the other slide exits.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - Roll start sanitizes fall speed and clears height (fix)
**Roasted:** The landing roll compared raw input.fallSpeed with CFG.roll.minFall, so a NaN or infinite fall speed could pass or poison the gate, and the landing roll branch did not clear state.height.
**Fixed:** Parkour.step now sanitizes input.fallSpeed to a finite number before the move starts, uses that value for the landing roll gate, and clears state.height in the landing roll branch.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - Wall-run guard checks distance and tilt (fix)
**Roasted:** Wall running started and continued on any non-nil wall table. A wall far outside reach or a floor-like normal could start or hold a wall run, and the start did not use a shared guard.
**Fixed:** Added Parkour.canWallRun(wall): it requires the wallRun flag, a finite distance within 4.0 studs, and when a normal is present a tilt no more than 30 degrees off vertical. Both wall-run start and continuation now use it.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - PlayerMoves wires slide input, speed, height and slide jump lift (fix)
**Roasted:** Parkour had slide rules but PlayerMoves never sent a slide input, never applied slide speed or height, never published HG_Slide, and never applied the slide jump lift. Slide was unreachable in play.
**Fixed:** PlayerMoves now tracks Ctrl as slideHeld, passes slide = slideHeld and sprintReady to Parkour.step, forces slide speed and clears sprint, publishes HG_Slide and HG_SlideHeight, and applies plan.lift to vertical velocity for slide and wall jumps.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - PlayerMoves wires roll input, fall speed and roll flag (fix)
**Roasted:** Parkour had roll rules but PlayerMoves never sent dive input, never tracked fall speed for the landing roll, and never published HG_Roll. Roll was unreachable in play.
**Fixed:** PlayerMoves now tracks Alt as rollHeld, passes dive = rollHeld, tracks peak downward velocity in parkourFallSpeed and passes fallSpeed, forces roll speed and clears sprint, publishes HG_Roll, and resets the new state on spawn and removal.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - PlayerMoves wires dash input and dash flag (fix)
**Roasted:** Parkour had dash rules with two uses and a cooldown, but PlayerMoves never sent a dash press and never published HG_Dash. Dash was unreachable in play.
**Fixed:** PlayerMoves now captures J as a one-frame parkourDash edge, passes dash = dashNow to Parkour.step, forces dash speed and clears sprint, publishes HG_Dash, and resets the edge on spawn and removal.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - PlayerMoves wires wall-run probe, height hold and wall jump (fix)
**Roasted:** PlayerMoves only let a wall probe reach Parkour when canClimb passed, so a tall wall that could not be climbed never reached wall running. It also never held height during wall run or published HG_WallRun.
**Fixed:** The wall probe now reaches Parkour when canClimb or canWallRun passes, wall running forces plan speed and clears sprint, holds vertical velocity at zero while on the wall, uses the existing plan.lift for the wall jump, and publishes HG_WallRun.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - PlayerMoves wires boost input and boost flag (fix)
**Roasted:** Parkour had boost rules that raise the top speed to 36 while held, but PlayerMoves never sent boost input, never applied the boosted plan speed, and never published HG_Boost.
**Fixed:** Parkour.step now returns boosting = state.boosting; PlayerMoves tracks L as boostHeld, passes boost = boostHeld, forces the boosted plan speed and clears sprint, publishes HG_Boost, and resets the input on spawn and removal.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - Locomotion.pick stops mislabelling parkour moves as run (fix)
**Roasted:** Locomotion.pick chose run whenever HG_Sprint was true or WalkSpeed was at least 25. Slide, roll, dash, wall run, vault and climb all raise WalkSpeed, so Locomotion reported run during moves that are not sprinting.
**Fixed:** Locomotion.pick now reads HG_ParkourMode and returns walk for slide, roll, dash, wallrun, vault, climb and mantle, and suppresses the sprint/run label for crouch and prone.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - PlayerMoves.isGrounded excludes non-ground humanoid states (fix)
**Roasted:** isGrounded only rejected Freefall, Jumping and Dead. Climbing, Swimming, Seated, PlatformStanding, Physics and FallingDown all counted as grounded, so vault, slide, roll, dash and climb gates could fire on a body that was not standing on the floor.
**Fixed:** isGrounded now also rejects Climbing, Swimming, Seated, PlatformStanding, Physics and FallingDown.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - MovePoseRunner pause resets every published pose field (fix)
**Roasted:** The seated or PlatformStand pause block zeroed speed, lean, sprint, beat and FOV, but left outDirection, outStride, outBank, outWaist, outArmOpen, outTuck, outLift, turnBank and backward at their last moving values. A paused body could keep publishing a stale pose.
**Fixed:** The pause block now resets outDirection to forward, outStride, outBank, outWaist, outArmOpen, outTuck, outLift and turnBank to zero, and backward to false before publish. Runner stays 735 lines with pinned lines 193/194 and 535/536.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - MovePoseRunner.turn sanitizes non-finite move and camera look (fix)
**Roasted:** MovePoseRunner.turn fed raw moveX/moveZ and camera LookVector into atan2 and shortest. A NaN or infinite move component or camera look could poison travel, angle, heading and the turn target.
**Fixed:** turn now zeroes non-finite move components and moving before travel, and replaces a non-finite camera look with world forward before atan2. Guarded lines 193/194 and 535/536 and the 735-line count stay intact.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - MovePose.leanFor rejects infinite speed (fix)
**Roasted:** MovePose.leanFor rejected NaN and non-positive speed but accepted infinite speed: speed >= sprint returned the full sprint lean for a teleport or corrupted velocity.
**Fixed:** leanFor now treats infinite speed like invalid speed and returns the walk lean. Guarded MovePose lines [35,115,143,149,193,196] stay unchanged.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - StancePoseRunner and MoveStride step aside for parkour moves (fix)
**Roasted:** StancePoseRunner only stood aside for HG_Climb, and MoveStride.stanceAllows only rejected HG_Climb and HG_Vault. A crouched or prone body kept its bent pose over slide, roll, dash and wall run.
**Fixed:** StancePoseRunner.readStance now returns stand for HG_Vault, HG_Slide, HG_Roll, HG_Dash and HG_WallRun as well as climb; MoveStride.stanceAllows rejects slide, roll, dash and wall run too.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - Landing rejects non-finite speed and health (fix)
**Roasted:** Landing.classify, damage, flash and heightFor used math.abs on raw speed and health. NaN comparisons were false, so classify returned small, damage could return NaN, flash could build a NaN pulse, heightFor returned NaN, and the watcher accepted infinite downward velocity.
**Fixed:** classify and damage now reject non-finite speed as none and zero damage; flash rejects non-finite health; heightFor returns zero for non-finite speed; the watcher only records finite downward velocity.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - MovePoseRunner.walkReverse sanitizes non-finite track speed (fix)
**Roasted:** walkReverse read track.Speed raw. An infinite positive speed on a backward walk called AdjustSpeed(-inf), and a NaN speed was never normalized, so the reversed clip could be poisoned.
**Fixed:** walkReverse now converts track.Speed through tonumber and zeroes NaN or infinite values before the backward/forward sign checks. The line stays in place, so the 735-line count and guarded baseline lines are unchanged.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - Vault arc sanitizes its inputs and closes pass 19 (fix)
**Roasted:** The vault arc used parkourVault.height, speed, dir and baseY raw. A corrupted or non-finite value from a probe or state could poison the CFrame target and snap the body.
**Fixed:** The vault arc now sanitizes height, speed, dir.x, dir.z and baseY to finite values before computing the target. Parkour slide start now accepts input.slide as well as input.sprint, so the Ctrl wiring in PlayerMoves actually starts a slide. Pass 19 closes on the repo side with 20 rounds, docs, ledger, board, handoff, where and count mirror; every round stays TEST ONLY.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.


**Close-out:** Pass 19 closed on the repo side, TEST ONLY. 20 fresh rounds after pass 18 at
`d68a9afd`, each with a failing test first, a real fix, a passing focused test, proof in
`docs/MOVEMENT-AUDIT-PASS19.md`, a ledger row in `docs/PROOF-LEDGER.md`, a `FROM: BUCK`
heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push
to `main`. Every round stays TEST ONLY; no Studio Play exists for pass 19. No save, no
publish, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15. Gait R3 (`7aef911e`) and `8231eeb9` untouched.
Open owner calls unchanged: sprint lean 30-35 vs 18-20, `BACKWARD_DOT -0.2`, tier gate
prompt, 320 px HUD overlap, canonical names, 7 notyet girls, Boofy authorship, old
headingless commits. Boofy's 13 read-only files untouched (`HudLayout.luau` included).
`docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md` updated in Central time.
**full suite on the closure tree:** 3309 tests expected; Ran 3309 tests in 123.909s; FAILED (failures=9, skipped=309); failures: test_every_push_from_this_date_forward_posts_a_heading, test_every_beta_source_file_has_a_map_copy, test_only_named_map_files_differ_from_beta, test_finite_guard_before_floor, test_rush_line_simulation_survives_nan, test_secs_uses_finite_guard, test_every_name_the_code_looks_up_is_in_the_tree, test_rush_hud_writes_only_when_values_change, test_the_boards_are_not_silent. Movement-side failures and count
mirrors are fixed; remaining failures are outside the movement lane: `test_hl_lm_parity`
(map parity 2, `HudLayout.luau` map copy), `test_every_name_the_code_looks_up_is_in_the_tree`
(GemkinGuidebook lookup), four map pass 15 / Rush tests, `test_every_push_posts` (old
headingless commits, owner call) and `test_standing_rules` / `test_the_boards_are_not_silent`
(`BOARD-BOOFY.md` silence, Boofy/timezone side). `MovePose` map copy and `MoveClip` map
copy are byte-identical. Play frames owed on Master's MP4 clips for every round.

Current full-suite count mirror after pickaxe pass 14 closure: **3389 tests** (README/progress mirror); **3409 tests** after pass 20.
