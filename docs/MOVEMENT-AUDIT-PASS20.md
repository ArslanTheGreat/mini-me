# Movement audit pass 20 (TEST ONLY)

Pass 20 for `projects/hidden-gems-beta`, started from `main` at `45d6f17a` (after pass 19 closure `733e5abd` and map pass 17 `45d6f17a`; rebased on pickaxe pass 14 commits while the pass ran). This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Master's rule: "address all movement whether thats walking sprinting jumping crawling or vaulting".

**State coverage:** idle (round 20 pick, round 09 arm restore), walking and striding (10, 11, 18), sprinting (02, 05, 09, 19), jumping (takeoff 03/06, air and tuck 03/18, landing 14/15/16/17), crouch/crawl (08, 12, 13), slide (03, 07), roll (07, 08, 13), vaulting (04, 07, 08), dashing (07, 08), wall running (01, 08), boost (02, 07), backward and strafing (08, 20; PlayerMoves BACKWARD_DOT and MoveStride pure-strafe gate unchanged). Each state keeps its own switch or guard and no state breaks another. Gait R3 (`7aef911e`) and `8231eeb9` untouched; MovePose guarded lines [35,115,143,149,193,196]; MovePoseRunner 735 lines with pins 193/194 and 535/536; `BASELINE OK`.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof here, ledger row, `FROM: BUCK` board heading in Central time, push to `main`.

### Round 01 - Parkour.canWallRun duplicate definition removed (fix)
**Roasted:** Parkour.canWallRun was defined twice with identical bodies. The second definition shadowed the first, so an edit to the first guard would silently do nothing and the wall-run switch was split across two sites.
**Fixed:** Removed the duplicate Parkour.canWallRun definition and kept one guard with the wallRun switch, finite distance 0..4.0 and 30-degree tilt check; map copy synced.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** wall run starts and holds only at a reachable vertical wall; far wall or sloped floor does not start or hold it, and jump leaves the wall.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - Parkour boost switch off now clears boosting (fix)
**Roasted:** Parkour.step started boost only when CFG.boost.on, but the else branch cleared state.boosting only when input.boost was false. With the switch off while boost was held, boosting stayed true and kept draining energy and applying boost.
**Fixed:** The boost block now clears state.boosting first when CFG.boost.on is false, starts only on input.boost == true at or above minStart, and clears when boost is not held; map copy synced.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** hold L boost, then switch CFG.boost.on off or drain energy; HG_Boost clears, draining stops and speed returns to walk/sprint.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - Parkour slide exit sets air mode when the body is off the floor (fix)
**Roasted:** The slide exit branch (switch off or not grounded) always set state.mode = "ground". Leaving a slide in the air mislabeled the body as grounded, so a slide jump or fall could be treated as ground state.
**Fixed:** The slide exit now sets state.mode = if grounded then "ground" else "air" while keeping the height clear, slide cooldown and ended marker; map copy synced.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** slide off a ledge: HG_ParkourMode becomes air, not ground; slide jump also reads air.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - Parkour vault direction sanitizes non-finite state.vaultDir (fix)
**Roasted:** During a vault the captured state.vaultDir was copied raw into state.dir. A NaN or infinite component in vaultDir poisoned state.dir and every later step, and a zero direction was not repaired.
**Fixed:** The vault branch now sanitizes vaultDir.x and vaultDir.z to finite numbers, restores the forward fallback (0, -1) when both are zero, and writes a fresh table to state.dir; map copy synced.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** vault an obstacle; the arc stays straight, HG_VaultDirection stays finite and no NaN attribute appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - SprintStamina sanitizes corrupted value, pause, exhausted and sprinting state (fix)
**Roasted:** SprintStamina.step, spend and seconds accepted corrupted fields. A NaN state.value stayed NaN through refill, a negative or NaN pause poisoned the refill gate, and non-boolean exhausted or sprinting values were treated as truthy locks.
**Fixed:** Added a sanitize helper that clamps value 0..1, resets non-finite or negative pause to 0, and normalizes exhausted and sprinting booleans; step, spend and seconds call it first. Map copy synced.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint to empty; walk 18 forced, 0.6 s pause then refill; HG_Stamina and HG_StaminaSeconds stay finite; no NaN or lock.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - PlayerMoves JumpRequest refuses infinite Health (fix)
**Roasted:** The JumpRequest health guard rejected non-number, NaN and non-positive Health but not +infinite Health. An infinite-health body still passed the jump gate and could jump while effectively dead or corrupted.
**Fixed:** Added an explicit infinite-Health guard right after the existing JumpRequest guard; it cancels parkourJump and returns before bindJump or the fallback jump velocity. Existing guard and keys unchanged; map copy synced.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** jump with infinite Health via debug/probe; no jump occurs, HG_Jumps stays 0 and parkourJump is cleared.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - PlayerMoves writeParkour sanitizes every numeric parkour attribute (fix)
**Roasted:** writeParkour used tonumber(plan.field) or 0 for stance height, speed, stamina scale, climb top, vault height, vault speed and slide height. NaN is a number in Luau, so tonumber(NaN) stayed NaN and non-finite attributes reached the HUD and pose readers.
**Fixed:** Added safeNumber(value, fallback) and used it for stance height, speed, stamina, climb top, vault height, vault speed and slide height; the pinned apply lift line is untouched; map copy synced.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** drive slide/vault/climb with NaN or infinite plan values; HG_StanceHeight, HG_StanceSpeed, HG_StanceStamina, HG_ClimbTop, HG_VaultHeight, HG_VaultSpeed and HG_SlideHeight are finite (0 fallback).
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - PlayerMoves writeParkour guards mode, stance and climb phase so states cannot leak (fix)
**Roasted:** writeParkour trusted plan.stance, plan.mode and plan.climbPhase. An invalid or non-string stance was published as-is to HG_Stance, an invalid mode was published to HG_ParkourMode while every state flag read false, and an invalid climb phase could mislabel the climb HUD.
**Fixed:** writeParkour now accepts only Parkour.MODES with a ground fallback, maps unknown stances to stand, accepts only climb/mantle/none phases, and uses the sanitized mode for every parkour state flag and HG_ParkourMode; map copy synced.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** request invalid stance/mode/phase; HG_Stance is stand, HG_ParkourMode is a valid Parkour mode and exactly the matching state flag is true.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - MoveFeel refuses a non-finite shoulder base C0 before writing arms (fix)
**Roasted:** MoveFeel captured armState.baseLeft and baseRight from the live R6 shoulder C0 without checking finiteness. A NaN or infinite base C0 then poisoned every arm C0 write on both shoulders and the published arm attributes.
**Fixed:** Added finiteCFrame and cleared baseLeft/baseRight when either captured shoulder C0 is not finite, so the existing guard returns before any joint write. Only C0 is read and written, never Right Shoulder.Transform; map copy synced.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint R6 arms: both shoulder C0 animate and restore to rest; Right Shoulder.Transform is never written.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - MoveStride frame restores and stops on infinite Health (fix)
**Roasted:** The MoveStride frame guard treated only non-positive or NaN Health as dead. An infinite Health passed the numeric > 0 test and the stride writer kept driving the hip C0 on a corrupted body.
**Fixed:** MoveStride frame now restores the base C0 and returns when Health is numeric and infinite, before the existing dead/seated/PlatformStand guard; the old guard stays intact. Map copy synced.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint stride: force Health to 0/inf via probe; hips restore to base C0 and the pose does not freeze or NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - MoveStride capture refuses a non-finite hip base C0 (fix)
**Roasted:** MoveStride capture stored joints.left.C0 and joints.right.C0 as baseC0 without checking finiteness. A NaN or infinite hip base C0 then poisoned every stride C0 write and could never be restored cleanly.
**Fixed:** Moved finiteVector/finiteCFrame above capture, refused capture when either hip C0 is non-finite, and kept the PreSimulation finite checks unchanged; map copy synced.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk with a corrupt hip C0; MoveStride refuses capture and writes no hip pose/NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - StancePoseRunner frame restores and stands down on infinite Health (fix)
**Roasted:** The StancePoseRunner frame guard rejected non-number, NaN and non-positive Health but not +infinite Health. A corrupted infinite-health body kept its crouch or prone pose and published the stance pose attributes.
**Fixed:** StancePoseRunner frame now restores the pose when active, publishes stand and returns for numeric infinite Health, right after the existing dead/seated/PlatformStand guard. Map copy synced.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch then prone; force infinite Health; pose restores to stand and HG_StancePose reads stand.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - StancePoseRunner capture refuses non-finite joint C0 (fix)
**Roasted:** StancePoseRunner capture saved every R6 joint C0 raw into baseC0. A NaN or infinite joint C0 then made pivotRotate write non-finite C0 every frame and restore the bad base later.
**Fixed:** Added finiteVector/finiteCFrame before capture and return nil when any tracked R6 joint C0 is not finite, before baseC0 is stored; map copy synced.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch/prone with a corrupt joint C0; StancePoseRunner refuses capture and writes no NaN C0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - Landing landed sanitizes infinite HG_DawnUntil before the dawn catch (fix)
**Roasted:** Landing.landed read HG_DawnUntil into dawnUntil and compared now < dawnUntil with no finiteness check. An infinite timestamp made the dawn fall catch stay true forever and silently cancelled heavy fall damage.
**Fixed:** Kept the pinned dawnUntil read line and added a finite check that resets NaN or infinite dawnUntil to 0 before the catch test; map copy synced.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** heavy fall with HG_DawnUntil = inf; dawn catch does not trigger, damage applies and HG_Damage is set.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - Landing landed refuses non-finite Humanoid Health before applying fall damage (fix)
**Roasted:** Landing.landed read humanoid.Health raw and wrote math.max(0, before - damage). A NaN or infinite Health made the write NaN or infinite, or compared wrongly for the death call.
**Fixed:** Landed now converts Health with tonumber, skips the damage block when the value is nil, NaN or infinite, and applies the same clamped health write and death check only for finite positive health; map copy synced.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** heavy fall with corrupt Health; no NaN/infinite health write and no false death.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - Landing countDeath sanitizes a corrupt saved death count (fix)
**Roasted:** Landing.countDeath added 1 to p[key] raw. A string, NaN or infinite saved death count raised or stayed non-finite, so the deaths counter and HG_Deaths attribute broke permanently.
**Fixed:** countDeath now converts the saved count with tonumber, resets nil, NaN, infinite or negative values to 0, and stores floor(prev)+1; map copy synced.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** death with corrupt saved deaths value; HG_Deaths increments from a finite base.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - FootDust landed sanitizes non-finite fallHeight before dust and crater (fix)
**Roasted:** FootDust landed passed raw fallHeight into math.min, math.clamp and showCrater. A NaN or infinite drop made the landing puff counts and crater size non-finite and created invalid part sizes.
**Fixed:** landed now normalizes fallHeight with tonumber, resets NaN, infinite or negative values to 0, and uses the cleaned value for every landing and crater read; map copy synced.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** landing with a normal or corrupt fall height; dust count/size and crater parts stay finite and valid.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - MovePoseRunner sanitizes non-finite double-jump timestamp for the air tuck (fix)
**Roasted:** MovePoseRunner read HG_DoubleJumpAt with tonumber(...) or 0. NaN stayed NaN and infinite timestamps stayed infinite, so the air tuck elapsed time and published HG_TuckElapsed could be non-finite.
**Fixed:** The double-jump timestamp line now rejects NaN, infinite and negative values and falls back to 0; line count stays 735 and pinned lines 193/194 and 535/536 are unchanged; map copy synced.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** double jump then watch the 0.20 s tuck; HG_TuckElapsed and HG_PoseTuck stay finite and tuck returns to 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - SprintWind evaluate stops burst and gale wind on infinite Health (fix)
**Roasted:** SprintWind evaluate accepted numeric Health > 0 and treated infinite Health as alive. An infinite-health body kept wind and gale active instead of stopping the burst, gale rate and publish.
**Fixed:** evaluate now nulls hum when Health is numeric and infinite, so the existing dead/seated/PlatformStand guard stops burst and gale and publishes; the existing guard line is kept; map copy synced.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint burst or Gale active, then set Health to inf; wind stops, HG_SprintBurst is 0 and gale attrs turn off.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - Locomotion pick sanitizes non-finite move and velocity magnitudes (fix)
**Roasted:** Locomotion.pick read humanoid.MoveDirection.Magnitude and root.AssemblyLinearVelocity.Magnitude raw. An infinite velocity or move magnitude labeled an idle body as walk or run, and a NaN magnitude missed moving states.
**Fixed:** pick now reads both vectors into locals, resets NaN or infinite magnitudes to 0 and compares those finite values; the sprint gate, backward gate and parkour labels stay unchanged; map copy synced.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** idle/walk/sprint with a corrupted root velocity; idle stays idle, backward and strafe still read walk/run correctly and the backward sprint gate stays -0.2.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

## Close-out

Pass 20 closed on the repo side, TEST ONLY. 20 fresh rounds after pass 19 at `733e5abd` (base `45d6f17a`), each with a failing test first, a real fix, a passing focused test, proof here, a ledger row, a `FROM: BUCK` heading on `BOARD-BUFFY.md` in Central time, and a push to `main`. Every round stays TEST ONLY; **no Studio Play frames**, **no round marked done**. No save, no publish; `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Gait R3 (`7aef911e`) and `8231eeb9` untouched. Boofy's 13 read-only files untouched (including `HudLayout.luau`). Open owner calls unchanged: sprint lean 30-35 vs 18-20, `BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names, 7 notyet girls, Boofy authorship, old headingless commits. `MovePose` and `MoveClip` map copies byte-identical. `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md` updated in Central time. Count mirror **3409 tests** at closure (live suite 3409 after pickaxe pass 14 added 20 tests and pass 20 added 20; concurrent pickaxe pass 15 and lane additions later raised live suite to 3457, mirror synced). The full suite on current main (3457 tests after concurrent pickaxe pass 15 and lane test additions; mirror 3457 consistent): `Ran 3457 tests in 128.815s`, `FAILED (failures=3, skipped=309)`. The pass 20 closure tree (3409 tests) ran `Ran 3409 tests in 130.512s`, same 2 old failures. Movement side: 0 failures; all 20 pass 20 tests and all 20 pass 19 tests pass; count mirror 3409 at pass 20 closure, 3457 on current main. Remaining failures: `test_every_push_posts` (21 old headingless commits, owner call); `test_tool_views_write_only_when_changed` (ToolInput lantern brightness 1.4 pin on the lighting/tool lane, not movement); `test_standing_rules` (BOARD-BUFFY newest 07:45 heading from another lane and BOARD-BOOFY silence, not movement; BUCK pass 20 headings are Central 02:42-03:00 at top).

**Play checks owed (all TEST ONLY; TahaLaptop Studio, R6, Master's MP4 clips):**

- Round 01: wall run starts and holds only at a reachable vertical wall; far wall or sloped floor does not start or hold it, and jump leaves the wall.
- Round 02: hold L boost, then switch CFG.boost.on off or drain energy; HG_Boost clears, draining stops and speed returns to walk/sprint.
- Round 03: slide off a ledge: HG_ParkourMode becomes air, not ground; slide jump also reads air.
- Round 04: vault an obstacle; the arc stays straight, HG_VaultDirection stays finite and no NaN attribute appears.
- Round 05: sprint to empty; walk 18 forced, 0.6 s pause then refill; HG_Stamina and HG_StaminaSeconds stay finite; no NaN or lock.
- Round 06: jump with infinite Health via debug/probe; no jump occurs, HG_Jumps stays 0 and parkourJump is cleared.
- Round 07: drive slide/vault/climb with NaN or infinite plan values; HG_StanceHeight, HG_StanceSpeed, HG_StanceStamina, HG_ClimbTop, HG_VaultHeight, HG_VaultSpeed and HG_SlideHeight are finite (0 fallback).
- Round 08: request invalid stance/mode/phase; HG_Stance is stand, HG_ParkourMode is a valid Parkour mode and exactly the matching state flag is true.
- Round 09: sprint R6 arms: both shoulder C0 animate and restore to rest; Right Shoulder.Transform is never written.
- Round 10: walk and sprint stride: force Health to 0/inf via probe; hips restore to base C0 and the pose does not freeze or NaN.
- Round 11: walk with a corrupt hip C0; MoveStride refuses capture and writes no hip pose/NaN.
- Round 12: crouch then prone; force infinite Health; pose restores to stand and HG_StancePose reads stand.
- Round 13: crouch/prone with a corrupt joint C0; StancePoseRunner refuses capture and writes no NaN C0.
- Round 14: heavy fall with HG_DawnUntil = inf; dawn catch does not trigger, damage applies and HG_Damage is set.
- Round 15: heavy fall with corrupt Health; no NaN/infinite health write and no false death.
- Round 16: death with corrupt saved deaths value; HG_Deaths increments from a finite base.
- Round 17: landing with a normal or corrupt fall height; dust count/size and crater parts stay finite and valid.
- Round 18: double jump then watch the 0.20 s tuck; HG_TuckElapsed and HG_PoseTuck stay finite and tuck returns to 0.
- Round 19: sprint burst or Gale active, then set Health to inf; wind stops, HG_SprintBurst is 0 and gale attrs turn off.
- Round 20: idle/walk/sprint with a corrupted root velocity; idle stays idle, backward and strafe still read walk/run correctly and the backward sprint gate stays -0.2.
