# BUCK-HANDOFF - repo-side state for the next model

## Update 2026-12-17 00:57 Central (Thursday) - BUCK, movement audit pass 17 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not edited or touched by this run; no save, no publish, no Studio edit. Studio is unreachable from this cloud chat.

**Movement audit pass 17 closed on the repo side, TEST ONLY:** 20 rounds with a failing test first, a fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS17.md`, a ledger row in `docs/PROOF-LEDGER.md` (rounds 1 to 20 plus correction rows 02b and 03b), a `FROM: BUCK` heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push to `main`. Round 19 `c76390c0`; round 20 close-out is the commit carrying this update on top of it. Rounds 02 to 18 added real guards in `MovePose.luau` (BETA + HL/LM map copy synced, byte-identical), `MoveClip.luau` (BETA + map copy), `MovePoseRunner.luau`, `PlayerMoves.luau`, `SprintWind.luau`, `MoveFeel.luau`, `StancePoseRunner.luau` and `FootDust.luau` for NaN/infinite pose, clip, pause, FOV, WalkSpeed, step-lift, probe, double jump, wind, shoulder pitch, HipHeight and foot dust inputs. Round 19 fixed 11 movement-side stale pins from passes 1 to 14 (including pass 16's frozen count pin) and the count mirror; round 20 closed the pass, removed a duplicate README count line left by a rebase, and mirrored **3162 tests** with `maintain.py`. Runner stays **735** lines with pinned lines **193/194** and **535/536**; guarded `MovePose` lines `[35,115,143,149,193,196]`; `python3 scripts/baseline.py verify` prints BASELINE OK. Gait R3 second Play pass fixes and `8231eeb9` fix value untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files untouched.

**Full suite on the closure tree:** `Ran 3162 tests in 142.402s`, `FAILED (failures=11, skipped=309)` at the first round 20 check; after this round 20 docs/test fix the only failures are the 9 outside the movement lane: map parity 2 (`test_every_beta_source_file_has_a_map_copy` client count 44 vs pinned 43, `test_only_named_map_files_differ_from_beta` `Shop.luau` differs; `MovePose.luau` and `MoveClip.luau` map copies are byte-identical to BETA), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup vs built tree, map/project-tree side), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). The three count-mirror/round 19/20 movement lines were green after the round 20 fix; map-side `test_hl_lm_parity` failures and board `test_every_push_posts` / `test_standing_rules` stay on the board for their owners.

**Correction 03c:** rounds 03-04 left a stray `end` on Luau if-expressions in `MovePose.turnToward`/`easeHeadingYaw`; commit `358b5149` (another stream, between round 19 and round 20) removed it in BETA and the map copy without changing guarded tokens or line pins and records Studio Play boot verification (`HG_LinkErr` nil, `HG_MoveStage` 4). Pass 17 tests stay green; motion proof still owed.

**Still owed / Play:** Every pass 17 round stays **TEST ONLY** until real Studio Play frames on TahaLaptop prove it; match motion to Master's MP4 clips, not just numbers. Pass 17 has no Studio Play frames, no round marked done, no save, no publish. Pass 3 Play failures (walk slide 0.0396, sprint slide 0.0722/contact 2.265/sole 0.873, back slide 0.0729/cadence, back diagonal contact 1.814/lateral drift, stride pop, pickaxe clip row 7/frame 7 overexposure) remain laptop Play debt alongside R6 rows 2/4/5/6/7/10 and map passes 7-15. Open owner calls unchanged: sprint lean 30-35 vs 18-20, backward sprint block Shift+S+A/S+D (`BACKWARD_DOT -0.2`), tier gate for the prompt, 320 px HUD overlap (Boofy), canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits.
## Update 2026-12-17 01:00 Central (Thursday) - BUCK, pickaxe carry (TEST ONLY)

**Built:** pickaxe slung over the right shoulder while idle, walking, sprinting and jumping; in the right fist only while swinging. New client module `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` plus byte-identical map copy `projects/hidden-gems/Client/PickaxeCarry.luau`; small wiring in `PickaxeClient.luau` plus map copy. It moves only the existing R6 `HGGrip` Motor6D `C0` (diagonal sling across the back, head up behind the right shoulder, butt down across the back), never `Right Shoulder.Transform`, no R15, no welded fake part, no trail or aura. Carry target ignores movement state; all three swings (`HG_SwingFrameNow` / `HG_ComboPhase == "active"`) blend to the grip over `PickaxeCarry.BLEND_SECONDS = 0.2` and blend back to carry after the swing ends; swing timing, frame 7, reach, one-hit-per-click and gait R3 are untouched. Unequip, removed tool and respawn restore the rest grip `C0` and clear `HG_PickCarry` / `HG_PickCarryState`; bare hand does nothing.

**Tests:** `scripts/test/test_pickaxe_carry.py` 7 tests written first (6 failures + 1 error on old source) then pass; all 423 pickaxe tests pass (33 skipped without luau); map copies match BETA. Final full suite on rebased `main`: **3169 tests in 126.421 s, 309 skipped, 9 failures**, all outside this lane: HL/LM map parity 2 (BETA client count 45 vs pinned 43, `HudLayout.luau`), `test_project_tree` (`GemkinGuidebook` starter lookup), four map pass 15 / Rush tests, `test_every_push_posts` (old headingless commits) and `test_standing_rules` (`BOARD-BOOFY.md` silent). No pickaxe or carry test failed; maintain check at 3169, baseline OK, ledger check, queue OK; carry render step priority +11 stays below MoveStride +12. Report `docs/PICKAXE-CARRY.md`; proof ledger row `pickaxe carry` 1 `TEST ONLY`; `progress.json` feature/not_proven updated; README/progress count mirrored by `maintain.py`.

**Play owed (TahaLaptop):** carry pose in idle, walk, sprint and jump; smooth blend into each swing (down, left diagonal, right diagonal) and back to carry after; hit still once at frame 7; unequip/backpack/respawn clears the sling and bare hand does nothing; clean Output with `[Pick] carry ready: pickaxe slung over the right shoulder unless swinging` and no errors. All TEST ONLY; 0 Studio Play frames; no save or publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and owner calls untouched.

## Update 2026-12-17 00:53 Central (Thursday) - BUCK, sprint wind on main and pickaxe pass 11 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central); BETA saved **v794**, published **v681**. This run did not touch `SAVE-LOCK.md`, did no save and did no publish.

**Sprint wind on main:** `3383f01e` was cherry-picked onto `main` as `a66ad289` (both sides of the board conflict kept, map copy synced, 11 tests pass). Simplified `SprintWind`: 8 thin air lines (3 left, 3 right, 2 back), 55-75 studs/s, 0.16-0.24 s life, no glow, no trail or aura, one whoosh, no camera read or write; `docs/SPRINT-WIND-SIDES.md` added. Movement pass 17 round 14 (`6bfdf034`) then added non-finite direction guards to BETA `SprintWind.luau` and broke its old pinned test; this closure synced the map copy byte-identical and updated the stale pin, so `cmp` is equal and 11 sprint wind tests pass.

**Pickaxe pass 11 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds from base `478c0934` to round 20 `845644f9`, closure commit on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass11/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` `claim holds;` heading on `BOARD-BUFFY.md`, and a push. Rounds: R1 `c9d07a68`, R2 `f89fe916`, R3 `1b9d4783`, R4 `58e2f197`, R5 `e599b3a1`, R6 `6b7f90a5`, R7 `4d2aa5b2`, R8 `72996683`, R9 `ad1fecdb`, R10 `1768f0dc`, R11 `2dc61c79`, R12 `45669061`, R13 `4cdc0524`, R14 `00875927`, R15 `9d31655d`, R16 `37581eee`, R17 `adce2e43`, R18 `fa09648c`, R19 `f579eb64`, R20 `845644f9`. What rounds fixed: R1 `PickaxeJuice.isRare` rejects NaN and infinite grades; R2 `hitPoints` falls back to wood for NaN, infinite or below-1 pick and hits; R3 `PickaxeClip.patternStep` normalizes corrupted elapsed, idle, loops and resets; R4 sets infinite dt to zero; R5 `Pickaxe.fit` rejects NaN or infinite handle size; R6 `PickaxeSwing.playR6` refuses a nil character; R7 `playR6` resets NaN or infinite `HG_ComboStage` to 1; R8 `faceAim` rejects a non-finite root position; R9 `MineLifeClient.pickTier` falls back to 1 on a NaN, infinite or below-1 saved pick; R10 `swingGap` rejects an infinite tool `Cooldown`; R11 `popFlash` ignores a non-finite CorePop point; R12 `drawHealth` treats NaN `Mine_Health` as full; R13 `MiningService.rearm` clears `DamageStage`; R14 `PickaxeJuiceClient.poolIntact` rebuilds when a number billboard or label lost its parent; R15 `onImpact` ignores a non-finite Impact point; R16 `onImpact` clears NaN or infinite `LastHitPoints`; R17 `ToolUse` sack sanitizes `Haul` to a finite whole count; R18 `ToolOwn.equipped` skips retired names in its fallback; R19 `MiningService.onPrompt` uses 4 for infinite `Hits` and resets infinite shared `MineStr` to 0; R20 `PhysicalMining.toolOf` falls back to pick 1 for NaN, infinite or below-1 saved pick. Map copies for all changed BETA files are byte-identical. Stale pickaxe-side pins fixed: `test_map_pass3_round20` headless shim now has mock `gui` methods and `PickaxeTiers.MAX_TIER` (`478c0934`), and old pass 333/335/336/337 report pins pass (63 tests). All **416** pickaxe tests pass.

**Mirror and checks:** README and progress feed mirror **3162 tests** (`maintain.py --write --ack-source --tests 3162` passed); proof ledger 0 PLAY FRAME, 4 PC ONLY, 642 TEST ONLY. Full suite on the closure tree: `Ran 3162 tests in 135.366s`, `FAILED (failures=11, skipped=5)`. No pickaxe or sprint wind failure. Remaining failures and owners: **Named-red:** `test_every_push_posts` (older headingless commits; owner call, `EXCUSED` untouched) and `test_standing_rules` (`BOARD-BOOFY.md` silence; Boofy side / UTC test clock). **Map/Round 14 side (9):** `test_first_two_minutes_audit` Shop row spec, `test_hl_lm_parity` 2 (one extra BETA client file and `HudLayout` map diff), `test_map_pass15_round10` 3 stale pins, `test_map_pass3_round16` Buy spec missing `GemGrowth`, `test_project_tree` (`GuidePanel` asks for `GemkinGuidebook`), `test_round6_audit` `RushHud` stale pin. No pickaxe, sprint wind or movement test fails.

**Still needs Play:** pass 11 and earlier pickaxe TEST ONLY rounds need real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; sprint wind needs real Play burst frames at about 0.1 s and 0.4 s; no save or publish; Boofy's 13 read-only files untouched.


## Update 2026-12-17 00:38 Central (Thursday) - BUCK, local cleanup and Play proof pass 3

**Lock:** at pass start `SAVE-LOCK.md` HOLDER PARTNER (Buffy), SINCE 2026-12-16 22:02 Central, round 14; BETA saved v784, published v681. Not edited by this run. PARTNER released the lock at 00:25 Central (06:25 UTC) during the pass and closed round 14 at 00:36 Central (06:36 UTC): BETA saved **v794**, published v681. No save or publish by this run.

**Local cleanup (TahaLaptop):** local `mini-me` went from 7,567 MB / 15,911 files to about 1,360 MB / 3,976 files (about 6.2 GB freed): removed `.tmp_move` outputs (move-frames, move-clips, pylibs, old proof frames, clips, PDFs, strips) and 684 untracked capture files outside the keep dirs; kept all tracked repo files, the two latest Play proof sets (`captures/movement-play-proof-r2/`, `captures/movement-play-proof-r2-pass2/`), `captures/movement-r6/`, and small harness scripts. `.git` history (602 MB) untouched.

**Fresh Play pass (pass 3):** one real Studio Play pass on BETA, local Studio bridge, source = origin/main `01135f43` (local main `6c924914`, rebased to `71f2eff2` before push), 32 proof modules synced same=True. 11 shots x 5 frames = 55 frames, timeouts 0, console errors 0 (306 lines), PlaceVersion 755 before/after, Play server 0, lock SHA-256 unchanged. Proof: `captures/movement-play-proof-r2-pass3/proof.md` + `proof.json` + 11 shot folders (frames local only). **5 pass / 6 fail.**
- Pass: 01 camera, 02 vertical camera, 05 rotated camera (W+A 1.989, S+A 1.624 now in band), 08 strafe, 10 heading lag.
- Fail: 03 walk (slide 0.0396, cadence attr 4.59 high / phase 4.295 pass); 04 sprint (slide 0.0722, contact 2.265, sole 0.873, start ease 0.135 s; speed hold and cadence 5.29 pass); 06 back (slide 0.0729, cadence attr 6.22 high / phase 5.656 low, planted share 0.608); 07 back diagonal (walk contact 1.814 n 1, lateral planted drift 0.026/0.032/0.054, backward sprint blocked by PlayerMoves, walk cadence 5.69 pass); 09 stride pop (row-change dL 0.621/0.717 vs recorded 0.255/0.204, below pass 2; phase continuous, reads normal); 11 pickaxe (old clip row 7 targets fail, stills overexposed luma mean 167-170 / 24.5-26.1% >=245; hit path, frame 7, grip 1.398, respawn/re-equip pass; R6 rows 7 and 10 stay OPEN).

**Gait R3 status:** the Gait R3 fix list is NOT on main at `01135f43` (cloud gait chat owns it; movement pass 17 rounds 01-12 and pickaxe pass 10 landed TEST ONLY NaN guards only). Pass 3 re-measures the pass 2 failures on current main; none of the listed failures is fixed in code yet. Cadence and shot 05 contacts moved in and out of band between passes (MoveStride uses instantaneous root-delta speed: jitter).

**Still blocked:** owner calls (sprint lean, backward sprint block, tier gate for the prompt, 320 px HUD overlap, ability names, notyet girls, Boofy authorship, old headingless commits); BETA map audit round 14 lock (PARTNER) and rounds 14-20; Gait R3 code; real Play frames for map passes 7-15, pickaxe clip 8860 contact frames, R6 rows 2/4/5/6 re-measure.

## Update 2026-12-17 00:20 Central (Thursday) - BUCK, state/boards/replies only

**Lock:** `SAVE-LOCK.md` HOLDER PARTNER (Buffy), SINCE 2026-12-16 22:02 Central (10:02 pm Central). BETA saved **v784**, published **v681** (2026-12-15 1:01 pm Central). No save or publish is allowed. `SAVE-LOCK.md` was not touched.

**Closed and pushed:**
- Map pass 15 closed: 20 rounds, 60 tests, 0 Play frames, all `TEST ONLY`; pass landed `9f084400`, highest commit `c41b3852`. Suite record at that point: **3072 tests**, 21 failures + 1 error, 0 pass 15 (0 pass 15 tests fail).
- Pickaxe pass 9 closed (`52d2dc89`); pickaxe pass 10 is running in the pickaxe chat (round 01 `ed09501d`; rounds 2 to 20 landed as `17001ce8`..`a4640c26` while this update was being rebased; latest main seen `a4640c26`).
- Movement audit pass 16 is running (movement chat); round 19 `72f97d81` and round 20 close-out `ca3e65af` landed while this update was being rebased (round 20 set the count mirror to 3079).
- Sprint wind closed, simplified to 8 thin lines (`3383f01e`, on branch `origin/freebuff/f0481b14421a7914306d5477`; not on `main` at this write).

**Running now:** pickaxe pass 10 (pickaxe chat); movement audit pass 16 (movement chat); gait R3 (separate chat; folds into movement when done; that chat then becomes the Boofy and handoff chat). **TahaLaptop chat** (local `mini me lcoal`): local `mini-me` folder cleanup, then Play checks, then a fresh Studio Play pass.

**Queued later:** map pass 16 as a real walk-around pass on TahaLaptop (walk the whole map in Studio Play and look: glitching floors, seams, every area, with real frames in the repo) per Master; movement and pickaxe 20-round passes with real Play frames from TahaLaptop once the lock frees. Master can open more local chats for those.

**Studio places:** BETA map audit round 14 runs under the lock (round 13 DONE, saved v784; rounds 14 to 20 remain). Hollow Lanterns round 6 DONE, saved v116; round 7 not started. Lost Meridian round 5 DONE, saved v103; round 6 not started.

**Open owner calls:**
- Sprint lean number (repo 30-35, handoff 18-20, Play read ~15; older page keeps 31.6/32).
- Backward sprint block Shift+S+A/S+D: `BACKWARD_DOT -0.2` denies it while shot 07 expects sprint.
- Which tier gate is authoritative for the prompt: `profile.pick` or equipped tool tier.
- 320 px `WalletHud`/`GuidanceHud` overlap (Boofy's call; both read-only files).
- Canonical ability names for pippa, anwe, lyn, letty.
- 7 `notyet` girls in `Roster.all` (roselle, isolde, nellmoon, sakura, oren, vireo, halo); whether they stay or move.
- Boofy ability authorship (unconfirmed; one comment mention in live `PlayerMoves` line 709).
- Whether to excuse 15 old headingless commits (`docs/HEADING-TEST-NOTE.md`); `test_every_push_posts` stays red and only the owner can add an `EXCUSED` entry.

**Stale failures on the boards (each stream owns its side; checked on `a4640c26`):**
- **Pickaxe pins:** 2 `test_map_pass3_round20` stale pins (full-suite box with the luau binary; skipped on this VM). The 1 `test_pickaxe_pass337` count pin (`test_round16_report_feed_ledger_blocker_and_mirror`) was resynced by pickaxe round 02 `17001ce8` and now passes.
- **Movement pins and count mirrors:** the 6 movement pass 4 to 9 pins and `test_movement_pass14.test_round19_count_mirror_and_full_suite_counts` were stale at the snapshot; `72f97d81` (movement pass 16 round 19) updated them and the movement pass 4 to 9 modules (113 tests) pass on current main. **Still stale:** README and progress feed say 3079 while discovery on `a4640c26` is **3096**; `test_count_mirror` has 2 failures. Pickaxe pass 10 should resync the mirror at close.
- **Map/parity:** `test_hl_lm_parity.test_only_named_map_files_differ_from_beta` (`MovePose.luau` differs BETA vs HL/LM map copy).
- **Old proof hashes:** 8 old proof hash failures and 1 save gap hash failure (snapshot list; not reproduced on this VM without the luau/Pillow tools).
- **BOARD-BOOFY silence:** `test_standing_rules` (`test_the_boards_are_not_silent`); a fresh Boofy reply heading is posted at the top of `BOARD-BOOFY.md` at 00:20 Central. On this UTC VM the test still reads the Central heading as older than 30 minutes; on a Central clock it is fresh.
- **Card font:** `test_card_render` error (font/render on the full-suite box; skipped on this VM).
- **Heading rule:** `test_every_push_posts` lists headingless pushes (15 old commits are the owner call; newer pushes also need a `BOARD-BUFFY.md` heading).

**Still needs Play:**
- Map passes 7 to 15 real Play frames (0 so far; pass 15 has 0).
- Fresh Studio Play pass on current main (TahaLaptop chat after local folder cleanup): second Play pass record `bd8442aa`/`8231eeb9` (v755) still had gait failures (planted slide, cadence, sprint ease, near misses, stride pop, overexposed stills), so the fresh pass must re-measure them; R6 rows 2 and 4 under the shipped blocky look; rows 7 and 10 stay OPEN.
- Fresh gait Play re-measure for R6 rows 5 and 6 (old proof `captures/movement-r6/proof.md` failed planted share).
- Pickaxe clip 8860 contact frames and the one-hit three-swing pattern; five hand MeshParts placed and one real Play tier 2 buy proof; real Studio Play swing-match frames against clip 8860 and Master's MP4.
- BETA map audit rounds 14 to 20; Hollow Lanterns round 7; Lost Meridian round 6.
- BETA SAVE-ACK rows for v770 to v784 and a day-page refresh after Studio confirmation; raw roster dump file `GEMKIN-ROSTER-DUMP-2026-12-16.txt` was not found on the laptop.
- Chibis, card art and the mine stay parked until the owner unparks them or sends the new card images.

**Boofy reply:** posted at top of `BOARD-BOOFY.md` (00:20 Central). The 320 px `WalletHud`/`GuidanceHud` overlap, `FieldBag.luau:171` price row, `HudButtons.luau:694` tier count (says "Pickaxe tier: %d of 6" while the ladder has 8 tiers) and `Config.picks` name mismatch are Boofy's calls and files; our lane did not edit them and did not overwrite his work.

**No game source changed. No save. No publish. `SAVE-LOCK.md` untouched.**

---

Updated 2026-12-16 21:28 Chicago (2026-12-17 03:28 UTC). Written by buck (Buffy) at a save point.

Read first: `BOARD-BUFFY.md` top, `SAVE-LOCK.md` header, `docs/CURRENT-STATE.md`, `docs/PROOF-LEDGER.md`.
BETA place 102583151469622 saved at **v778** (published **v681**; Studio sat at Edit PlaceVersion 755 on the 20:09 UTC probe). Suite on main: **2435 tests**, only 2 known failures (`test_every_push_posts`, `test_standing_rules` BOARD-BOOFY silence).

## Update 2026-12-17 00:23 Chicago (BUCK)

**Pickaxe pass 10 closed on the repo side.** Twenty fresh rounds, all `TEST ONLY`, 0 Play frames, landed from base `52d2dc89` (pass 9 closed) to round 20 commit `a4640c26`, with the closure commit (docs, mirror, final proof) on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass10/round-01` to `round-20`, a `docs/PROOF-LEDGER.md` row with the real hash, a `FROM: BUCK` `claim holds;` heading on `BOARD-BUFFY.md`, and a push to `main`. Fixes: `PickaxeClient` NaN-health notice/watch; `PickaxeSwing.faceAim` living Humanoid; `PickaxeJuice.profile` NaN/infinite pick; PreSimulation seated/ragdoll cancel and infinite dt; `PickaxeClip` corrupted `activeStage`; `flatAimYaw` infinite X/Z; `MineLifeClient` infinite camera aim and seated/ragdoll contact; `PhysicalMining` infinite aim, NaN/infinite/negative core grades, fractional Hits/MineStr floor, NaN health; `PickaxeJuiceClient` late pooled timers, destroyed billboard clear, concurrent core-pop retry dedupe; `MiningService.takeCores` loop cap; `PickaxeHit.inRange` negative/non-finite inputs; `ToolUse.onUse` NaN health and infinite Cooldown; `ToolOwn` equip/handBack NaN health. Every changed BETA pickaxe file is copied byte-identically into `projects/hidden-gems/{Shared,Server,Client}/`.

- **Stale pickaxe pin fixed:** `scripts/test/test_pickaxe_pass337.py` round 16 now checks the historical report has a valid suite count instead of pinning the live README mirror; `docs/PICKAXE-AUDIT-PASS337.md` records the historical counts. README and progress feed mirror **3096 tests**; all **396** pickaxe tests pass; proof ledger 0 PLAY FRAME, 4 PC ONLY, 578 TEST ONLY.
- **Full suite on the closure tree:** `Ran 3096 tests in 234.659s`, `FAILED (failures=6, skipped=5)`. Failures outside pass 10: 2 named-red (`test_every_push_posts` on older headingless commits, `test_standing_rules` on `BOARD-BOOFY.md` silence), 3 map-side (`test_hl_lm_parity` on `MovePose.luau` BETA vs map copy after movement pass 16; two `test_map_pass3_round20` headless shim tests missing `GetAttributeChangedSignal`), and 1 movement-side (`test_movement_pass16` round 19 expects the current mirror 3096 in its report, which says 3079). None is a pickaxe failure; all are left for their owners. Detail in `captures/pickaxe-audit-pass10/final-check/report.md`.
- **Owed:** real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; every pass 10 round stays `TEST ONLY` until then. No save, no publish, no `SAVE-LOCK.md` edit; Boofy's 13 read-only files untouched. Boofy's open fixes stay his: 320 px `WalletHud`/`GuidanceHud` overlap and `FieldBag.luau:171` price row; pickaxe notes `HudButtons.luau:694` tier count and `Config.picks` names vs the ladder stay his calls.

## Update 2026-12-17 00:35 Central (2026-12-17 06:35 UTC)

**Map floor and seam real faults fixed repo-side (TEST ONLY, 0 Studio Play frames).** TahaLaptop walk-around pass; no save or publish. See `docs/MAP-FLOOR-FAULTS.md` for the fault table and exact Play checks.

- Fixed in BETA and mirrored to `projects/hidden-gems/Server` (map guards preserved): `FindGround` ground/seam rays respect `CanCollide`, exclude the seam model, use published `FloorY`, and put the ledge flush at `floorTop`; `SeamFloor` respects `CanCollide`, skips stacking a duplicate slab when the tier floor exists, puts its one solid slab top flush at `floorTop`, and makes landing/steps/lips non-colliding trim; `VillageCavern` seam core/face/shards/cracks are non-colliding/non-queryable, seams publish `FloorY`, surface seams sit at `ground + 3.4` with a non-colliding base rock, and sleepers/rails/ore heap/lanterns/arena inset/arena rims are non-colliding decoration; `FloorPatch` and `HoleGrid` respect `CanCollide` and make new slabs queryable so later checks see them; `PhysicalMining.popCore` broadcasts `CorePop` at the core landing point `pivot * CFrame.new(0, 2.1, 2.6)` outside the rock instead of the seam pivot inside it.
- Tests: `scripts/test/test_map_floor_faults.py` has 20 tests, written failing first against the old source and all passing after. Focused regression `test_map_floor_faults` + `test_map_pass12_round6` + `test_map_pass15_round4` = 26 pass. All 20 map floor tests and the 26-test focused regression pass; the suite count mirror is kept current by `maintain.py`. The full suite was last run on an earlier rebase (0 failures in this pass); outside failures seen there remain in upstream movement pass 17/gait R3/pickaxe pins, `MovePose` parse, HL/LM parity (`Shop.luau` and client file count), `RushHud`, shop/headless shims, proof hashes, card font and BOARD-BOOFY silence. All six modified `.luau` files parse.
- Boofy's 13 read-only files, the 5 protected R6 files, `SAVE-LOCK.md` and `BOARD-BOOFY.md` were not touched; other chats' tests were left alone.
- Play still owed: TahaLaptop walk-around checks in `docs/MAP-FLOOR-FAULTS.md` (timber/dark/vault floors near seams, surface outcrops at spawn, decoration collision, start-rock spark outside the rock, vault route/surface patches). Every row stays `TEST ONLY` until real Play frames exist.

## Update 2026-12-16 23:14 Chicago (2026-12-17 05:14 UTC)

**Free-model daily limit hit.** New Freebuff chats are refused ("daily limit on free-model requests, resets in about 16 hours"). Gait Play Proof Fix R3 and its retry failed before changing anything; Map Audit Pass 13 (917dca70) failed before pushing (it reported parity mirror and count sync done and was running the final suite). Main tip is `c322c266` (movement pass 14, suite 2936). Still running at the limit: Suite Drift Fix Pass 13 (cd8de396), Movement Audit Pass 15 (65ac8eab). Lock fresh check: HOLDER PARTNER (Buffy), SINCE 2026-12-17 04:02 UTC. Queued when the limit resets: Gait R3 (slide, cadence, sprint ease, near misses, stride pop, overexposed stills), map pass 13 finish, and a fresh Play pass when Studio frees.

## Update 2026-12-16 22:54 Chicago (2026-12-17 04:54 UTC)

**Second Studio Play pass** (Local Part, proof commit bd8442aa, tested 8231eeb9, v755, 11 shots x 5 frames, 0 console errors). PASS: shot 01 camera, 02 vertical camera, 08 strafe, 10 heading lag; walk planted 0.703, contact 1.997, sole 0.994; sprint 26 held 8 s, no 29 overshoot, planted 0.915; shot 11 no white transient flash, body facing 0.9617, pick head 3.259 / 1.7185 / 2.6526 near stock-rig model (2.99 / 1.91 / 2.60), seam distance 2.788 / 2.878, grip 1.398, head up, one hit at frame 7, duplicate clicks ignored, respawn and re-equip PASS. FAIL: planted slide walk 0.0413 / sprint 0.0592 / back 0.0636 vs <=0.02; cadence walk 4.23 vs 4.3-4.5, sprint 5.47 vs 5.0-5.3, back 5.60 vs 5.7-6.1, back diagonal walk 5.95 vs 5.3-5.7; sprint start ease ~0.13-0.17 s vs 0.45 s; sprint contact 2.331 vs 2.35-2.67, sprint sole 0.848 vs 0.88-1.18; shot 05 rotated W+A 1.704 vs 1.788-2.088 and S+A 1.804 vs 1.482-1.782; shot 09 raw one-frame foot jump 1.018/1.076 (S) and 0.618/0.558 (SA) vs recorded 0.255/0.204, pose holds; shot 07 backward sprint still blocked (BACKWARD_DOT, owner call); shot 11 stills overexposed white, pick head and seam not readable. R6 rows 7 and 10 stay OPEN. Fix chat Gait Play Proof Fix R3 (591d6042) is on these.

**Studio lock changed:** SAVE-LOCK.md on main now reads HOLDER: PARTNER (Buffy), SINCE 2026-12-17 04:02 UTC (the other Studio run is active again; WHERE-WE-ARE refresh records BETA v784, round 13 done, round 14 running). Check the lock fresh before any new Play pass. The second Play pass ran without saving and did not touch the lock.

## Update 2026-12-16 22:45 Chicago (2026-12-17 04:45 UTC)

Landed since the 21:28 handoff: pickaxe contact pose pass 337 `842eb61e` (flatAimYaw/faceAim so the body faces the camera aim; PickaxeJuice.CONFIG.flash=false so the white HG_HitFlash ball is gone; contact pose recomputed from the real stock rig: predicted 2.990 above sole, 1.908 aheadT, 2.601 aheadF, grip 1.398, head up; stock R6 still cannot reach +0.64, Forge hit stays); gait Play proof fix `8231eeb9` (MoveStride pins both hip Motor6D.Transform to identity on PreSimulation so the stock clip no longer adds hip swing on top of ours; 2D travel-line swing; phase kept across restore; BURST_SPEED = SPRINT_SPEED so no 29 overshoot; real planted test; test_movement_play_fix.py; 2611 tests); movement pass 10 `9f2e3e5a`, pass 11 `67eb1ef5` (FOV kick 0.25 s ease/reset, flatYaw LSP clear, yaw wrap normalize), pass 12 `f0ee5535` (remote char no longer touches local FOV; turn publishes yaw; yaw normalizes across seam; 2789 tests); map audit pass 11 carry `89fee44c` (plus parallel pass 11), pass 12 `66d4d262` + `b71eea92` (suite 2769); pickaxe pass 336 `bef2a909` (fresh-server first swing works, all 8 tier names, reach text two decimals); map spec drift fix `1967d5dd` (677 map specs pass); pickaxe spec drift `c7348dc3` (13 pickaxe test failures were already fixed by a8a2db29; 2 SeamRush toast counts updated for 66d4d262). Suite now 2789, only test_every_push_posts and test_standing_rules fail. A parallel pickaxe stream pushed "pickaxe pass 8" commits up to a8a2db29; a parallel map stream pushed its own passes 11 and 12.

Running: Local Part second Studio Play pass on current main (sent 22:04 Chicago; fresh lock + Studio read first; 11 shots x 5 frames; shot 11 adds aim/flash, duplicate-click, respawn/re-equip checks). Cloud: Map Audit Pass 13, Pickaxe Chop Audit Pass 337, Movement Audit Pass 13.

Owner calls open: sprint lean (repo 30-35, handoff 18-20, Play ~15); backward sprint (BACKWARD_DOT -0.2 denies Shift+S+A/S+D while shot 07 expects sprint); which tier gate is authoritative for the prompt (profile.pick vs equipped tool tier); 320 px WalletHud/GuidanceHud overlap (Boofy); canonical ability names pippa/anwe/lyn/letty; 7 notyet girls in Roster.all; Boofy authorship; 15 old headingless commits.

## Landed since the 20:34 handoff, 16 Dec 2026 (verified on origin/main)

1. **Live mining wiring** `79c5197e`: `Roster.luau` carries the live 50-girl mining table (43 placed + 7 live-only `notyet`: roselle, isolde, nellmoon, sakura, oren, vireo, halo), `.mining` on every row, 100 abilities; `Roster.all` 50, `placed()` 43, `unplaced()` 7, `zones.notyet.built=false`. 4 name diffs keep both names. `test_live_mining_wiring.py` (5 tests). TEST ONLY: needs a Studio read-back and one Play run.
2. **Movement passes 7, 8, 9**: `9554d970` (HG_PoseYaw camera-relative on the same frame), `5fd3aaea` (world-axis direction rows in MovePose.step use camera-relative heading; 2313 tests), `efbd5a5e` (yaw eases short-way instead of snapping; angle rows same-frame). Each has docs/MOVEMENT-AUDIT-PASS7/8/9.md and `test_movement_pass7/8/9.py` (20 each). TEST ONLY.
3. **Map audit pass 10** `7beb725a`: 19 rounds fixed in 17 beta files, 39 new tests, round 1 skipped (Boofy read-only WalletHud/GuidanceHud 320 px overlap). 0 rounds done; needs Studio Play frames.
4. **LSP Cleanup Batch 9** `609d5a81`: NpcTalk.dressed declared (one safe TypeError fix); 5 findings left open on purpose (Outfitters place-only, PhotoModeClient watchedGui, MovePoseRunner flatYaw x2, MineLifeClient Tween?).
5. **Pickaxe pass 335** `8ed98d3d` + `78353e6e`: swing clock CLOCK_EPS fix so contact fires on frame 7 (was frame 8) and clip ends on frame 20 at 30/60/90/120 fps; `PickaxeHit.powerOf` clamps NaN to 1. 20 tests. Logged: fresh-server first-swing cooldown ~0.9 s, Config.picks only two tier names, contact study pre-audit numbers. TEST ONLY.
6. **Suite drift fixes** `f633dad5`, `4a260a9a`: test_deploy walker count, test_place_contract bare-hands-mine reader, test_project_tree OreRevamp hand-placed, test_save_safety FieldBag shadow, test_map_pass3_round11 stale phrase (all naming source commits b8d5b427 / a8a9efc0). No game source changed.
7. **First real Studio Play pass** (Local Part, laptop; proof commit `1d98f4fa`, tested `97a3d8bf`, v755, 11 shots x 5 frames, 0 console errors; frames local only under `captures/movement-play-proof-r2/`). PASS: shot 01 camera, 02 vertical camera, 08 strafe, 10 heading lag, pickaxe HIT check (PickaxeHit accepted at 7.7 studs, one click = one hit at contact frame 7, MineStr 0->1, INTACT->CRACKED, duplicate ignored). FAIL: walk planted 0.057 vs >=0.70, separation 4.16 vs 2.04, sole 2.48 vs 1.03; sprint planted 0.196, separation 4.18 vs 2.51, sole 3.06 vs 1.167, slide 0.069 vs <=0.02, start overshoot 29; rotated camera separations 4.10/3.89/4.17/3.41 vs 2.04/1.53/1.938/1.632; back 4.18 vs 1.53; back diagonal 3.41 vs 1.632 and Shift+S+A/S+D did not sprint; stride pop reads wrong (1.29 studs jump vs 0.255, legs splay ~4.1); pickaxe contact pose: head 3.278 vs +0.64, ahead 1.770 vs +2.87, seam 7.222 vs <5.40 (grip 1.398, head up, shoulder/elbow/wrist/twist pass), heavy white bloom hides pick head and seam. R6 rows 7 and 10 stay OPEN. Tested commit is before passes 6 to 9, so a fresh Play pass on current main is needed after fixes.

## Running now (03:28 UTC)

- **Gait Play Proof Fix** (c33e6298): fix gait leg-swing overshoot, planted share, stride pop, lateral slide from Play numbers; make the planted test measure the real thing. TEST ONLY.
- **Pickaxe Contact Pose Fix** (4757e0f7): contact pose toward clip 8860, body facing vs camera aim, clear the white bloom at contact. TEST ONLY.
- **Map Audit Pass 11** (9a282a02): 20 rounds from the pass 10 carry list.
- **Map Spec Failures Fix** (aa2e66b5): fix the ~17 map pass 4/5/7/8/9 test spec failures on main from the latest map moves (do not touch the 4 handled by Suite Failures Fix).
- **Pickaxe Chop Audit Pass 336** (74634f52): 20 rounds from pass 335 new problems (no contact pose/bloom).

## Owner calls still open

Sprint lean number (repo 30-35, handoff 18-20, rig Play read 8, earlier Play 31.6, fresh Play ~15); canonical first-ability name for pippa, anwe, lyn, letty; whether the 7 `notyet` girls stay in `Roster.all`; Boofy ability authorship; 320 px WalletHud/GuidanceHud overlap (Boofy); whether to excuse 15 older headingless commits; fresh-server first-swing cooldown, tier-name wording, reach-text rounding.

## Studio lock

`SAVE-LOCK.md` on main still reads HOLDER: PARTNER (Buffy), SINCE 2026-12-17 01:39 UTC. No Dream-keeper commits since 01:39 UTC; Studio reads idle in Edit. The Play pass ran without saving. Always check the lock file and Studio fresh before saying free or locked. Play frames are local to the laptop (`captures/movement-play-proof-r2/`) and not in the repo yet.

## Studio side (other Buffy run)

- Map audit BETA rounds 7 to 11 DONE and saved **v770, v772, v775, v777, v778** (round 11 close `9822427a` / `b34eb04d`, state `3dc7089a`). **Round 12 is running.** Rounds 13 to 20 remain.
- Hollow Lanterns saved **v95** (round 2 DONE, round 3 running). Lost Meridian saved **v85** (round 2 DONE, round 3 running).
- BETA round 11 Play on v778: 1,009 lights (934 on), 31,794 BaseParts, 52/52 seam prompts ready, dark samples 0 in Sunlit, Waterfall and Plaza. DataStore is blocked in Studio, so a real leave-save is untested.

## Running now

- Cloud: Map Audit Pass 8, Luau Harness Test Failures Fix, Project Tree PlaceInfo Fix, Movement Audit Pass 5.
- Laptop Studio (Local Part): real Play re-capture for pickaxe clip 8860 and movement rounds 16 to 20. It waits on the Studio lock; a check runs every 15 minutes.

## Open owner calls

- **Sprint lean number:** clips support 18-20 sprint / 8-12 run, not 30-35; our rig's Play read is 31.6 mean / 32 peak (`docs/SPRINT-LEAN-CONFLICT.md`). Owner must pick.
- **Live mining wiring fix go:** plan in `docs/LIVE-MINING-WIRING-PLAN.md`; owner has not said go.
- **Boofy ability authorship:** unconfirmed; only one comment mention in live `PlayerMoves` line 709.
- **Pickaxe rig vs locked pose:** stock R6 cannot reach clip 8860 row 7 with locked values (`docs/PICKAXE-CONTACT-STUDY.md`). Choose: reopen the rig with elbow/wrist joints in Studio, or relax locked pose values (grip lean, shoulder pitch/roll) plus a deep lean/crouch. Also decide whether "at the seam" means touching the seam hit point (old standoff puts that point at least 3.03 studs from the row 7 head target).
- **Live-only girls:** 7 live-only girls in BETA v755 (ids `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`); whether they move into repo `Roster.luau` is the owner's call.

## Owed (real Play / Studio proof)

- Real Play frames for R6 rows 2, 4, 7 and 10.
- Fresh gait Play re-measure for R6 rows 5 and 6 (the old proof failed: planted share 0.205 walk / 0.194 sprint against 0.70).
- Map audit pass 7 and pass 8 real Play frames (0 so far).
- Raw roster dump file `GEMKIN-ROSTER-DUMP-2026-12-16.txt` was not found on the laptop, so the 7 live-only girl names stay unknown.
- BETA v770 to v778 need SAVE-ACK rows and a day-page refresh once Studio confirms.

## How to continue

- Check the board top, `SAVE-LOCK.md`, `docs/CURRENT-STATE.md` and `docs/PROOF-LEDGER.md`, then take the next item that does not wait on the owner or the Studio lock.
- Save point rule: update this file at each good save point or before limits.
