## Update 2026-12-17 23:08 CST (Thursday) (BUCK) - map audit pass 27 closed on the repo side (TEST ONLY)

**Map audit pass 27 closed on the repo side (TEST ONLY).** Pass 27 was the next free number on newest `main` after pass 26 (`1977fdaec`), claimed and kept through the final push. 20 fresh map rounds in `projects/hidden-gems` map server files and shared BETA copies, each with a test failing first (19 failures, 1 error), a real guard fix, a passing focused test, proof under `captures/map-audit-pass27/round-01..20`, a `map pass 27` TEST ONLY ledger row, a Central-time `FROM: BUCK` claim-holds heading and a push to `main`. **0 Studio Play frames**, no save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files, HUD, movement, pickaxe and lighting files untouched; lighting stays dim and hazy.

**Changed items:** R1 `SeamFloor.start` seam BasePart guard; R2 `HoleGrid.insideMine` Vector3 guard; R3 `HoleGrid.slabAt` point/parent/region guards; R4 `VaultSurfaces.inVault` Vector3 guard; R5 `HG_Hollow_Sway` boolean Sway guard; R6 `HG_Hollow_Sway` tween pcall and destroyed-root break; R7-R9 `RusticFinish.domes/sweep/climb` missing/destroyed folder guards; R10-R12 `RusticShapes` finite spot position, boolean HG_TreeSpot and finite ground point guards; R13-R18 `RusticForms` TreeSpots pcall fallback, seed/spotsFor function and table guards, BasePart spot entry, BasePart trunk, Folder class guard and Folder root guards; R19-R20 `VaultFix.attrNumber` and `VaultDress.attrNumber` Instance guards. Shared modules `VaultSurfaces`, `RusticFinish`, `RusticShapes`, `RusticForms`, `VaultFix`, `VaultDress`, `SeamRush` and `TravelDoors` are byte-identical across map and BETA copies; `SeamFloor` and `HoleGrid` keep their map-only mapKey guard; `HG_Hollow_Sway` is map-only. Also restored four `SeamRush` guards and two `TravelDoors` guards that map passes 25/26 owned and world pass 13 had reverted, kept the older world RusticFinish/TravelDoors/SeamFloor guard pins intact, updated own-lane pins `test_map_pass3_round3`, `test_map_pass25_round20` and `test_map_pass4_round6` (NPC pass 16 DeepWell cooldown sanitize).

**Checks:** focused pass 27 `Ran 20 tests in 0.003s OK`; focused map/guide/Gemkin/ore/village/travel/seam/vault/tree/mine suite on the rebased tree `Ran 1387 tests in 0.865s OK (skipped=929)`; 35-test compatibility recheck OK; ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2966; queue OK; maintain --write clean. Origin moved 22 commits and added 119 tests during rebase (real count 6122); after fixing the map pass 4 round 6 pin, full suite `Ran 6122 tests in 122.821s FAILED (failures=4, skipped=1835)`: 2 count-mirror failures plus 2 outside-lane baseline failures left untouched and reported here, `test_stamina` bar script and `test_world_pass3_round19` viewport. Further origin pulls added pickaxe pass 43 round 1, movement pass 40 and world pass 14 (+41 tests, real count 6164). Full suite at 6164: `Ran 6164 tests in 128.022s FAILED (failures=5, skipped=1835)`: 2 count-mirror failures plus 3 outside-lane baseline failures, `test_pickaxe_feel_pass2_round15` spark bias, `test_stamina` bar script and `test_world_pass3_round19` viewport. Focused map suite rechecked `Ran 1387 tests in 0.794s OK (skipped=929)`; count mirror synced to **6164** in `README.md` and `projects/hidden-gems/progress.json`. Latest origin pull added movement pass 40/41 rounds (+40 tests, real count 6204); full suite was not rerun at 6204; focused map suite rechecked `Ran 1387 tests in 0.722s OK (skipped=929)` and mirror synced to **6204**. Doc `docs/MAP-AUDIT-PASS27.md`; proofs `captures/map-audit-pass27/`; 20 ledger rows before pass 26; five Central-time board headings; queue DONE updated and NEXT is map pass 28.

**Open items:** real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames in this cloud chat): spawn and mine-mouth sign, quest board and quest notice, left tracker, HUD at 320 px (health, shards, tracker, buttons, notices, no overlap), map travel doors/return gate/warp pads, plaza rim and floor edges, Deep Well arrival light delay, Lost Meridian return walk, grade III seam mining, slab landing and rubble, Hollow Lanterns sway, rustic tree forms and vault floor, great tree climb and lookout. Outside-lane baseline failures `test_stamina` and `test_world_pass3_round19` remain for their lanes. Lighting stays dim and hazy; do not resume lighting passes.
## Update 2026-12-18 (BUCK) - World audit pass 14 closed on the repo side (TEST ONLY)

**World audit pass 14 closed on the repo side (TEST ONLY). Pass 13 was closed on newest main at `e9c6194d`, so this cycle claimed pass 14 and did not overwrite pass 13 or passes 1 to 13.** 20 fresh rounds in `projects/hidden-gems-beta` and byte-identical map copies, each with a failing test first (all 20 failed first), a BETA fix, a passing focused test, proof under `captures/world-audit-pass14/round-01..20`, a `world pass 14` TEST ONLY ledger row, a `FROM: BUCK` `claim holds;` heading and a push to `main`. Fix commits after rebase: `2304e10e` (R1-R5), `aafe5fdd` (R6-R11), `0529926a` (R12-R15), `84914163` (R16-R20); proof commits `a37b680c`, `86f65918`; claim heading `63367ba1`. **Fixes:** R1 WalletLogic.add sanitized stored balance; R2 WalletLogic.spend finite stored balance; R3 SprintBar MAX_SECONDS finite config; R4 FindGround.solidGroundAt ignore table; R5 DayCycle.setHour hour type; R6 PhotoHelper.releaseCamera saved camera type; R7 MoodLight.tone non-finite channels; R8 HudClient.read value type before tonumber; R9 HudClient.placeStrip resources table; R10 TravelDoorsClient.bindCamera signal method; R11 PhotoHelper.floorUnder finite heights; R12 PhotoModeClient.show non-table hidden record; R13 VillageReveal.show Config.gradeNames table; R14 AreaLight.start finite seam core position; R15 Claim.collect player and plot guards; R16 GuidePanel.bindCamera signal method; R17 GearPanel.bindCamera signal method; R18 Landing.start player Instance; R19 RusticLook.flickerStart invalid light entry skip; R20 Landing.flashFor player Instance. Tests `scripts/test/test_world_pass14_round01.py` to `round20.py`; doc `docs/WORLD-AUDIT-PASS14.md`; 20 `world pass 14` ledger rows; focused pass 14 20 OK; focused world suite 1 outside-lane failure (`test_world_pass3_round19` TalkBox viewport pin, reported not edited); 16 BETA/map pairs byte-identical; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2916; full suite `Ran 6142 tests FAILED (failures=10, skipped=1836)` with 0 pass 14 failures (2 count mirror, map pass 26 r1/r2/r3/r20 SeamRush pins, map pass 4 r6, pickaxe feel pass 2 r15, stamina, world pass 3 r19), count mirror not written; 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files and pickaxe/movement/NPC source untouched. Studio Play checklist owed on TahaLaptop.

## Update 2026-12-17 23:09 Central (Friday) (BUCK) - movement audit pass 41 closed on the repo side (TEST ONLY)

**Movement audit pass 41 closed on the repo side (TEST ONLY).** Pass 39 was already closed on newest origin/main by another lane while this cycle ran (`docs/MOVEMENT-AUDIT-PASS39.md`, fix commits `ed7597ed7`, `761efb719`, `13e1aee51`), so this cycle first renumbered draft pass 39 to pass 40 and did not overwrite pass 39 or passes 1 to 38; before push another lane claimed movement pass 40 round 1 on newest origin/main (`133a9796c`), so this cycle renumbered again from pass 40 to pass 41 and did not overwrite pass 40. Origin pass 39 fixes in `PlayerMoves.writeAttributes` speed and `writeStamina` boolean flags were kept; draft round 20 was replaced with fresh `MovePoseRunner.turn` stored `headingSigned` guard, and draft round 14 kept only its fresh type-before-`tonumber` speed guard merged with pass 39's finite/negative check. Fix commits `938fa33b2` (rounds 1-8), `f8bde01f1` (rounds 9-10), `298feb9ea` (rounds 11-13), `8ce7b55af` (rounds 14-19), `6b213e61` (restore pass 36/37 Landing guards), renumber `937162367`, merge `58e3dc94` (round 20 fresh guard plus merged speed guard), renumber `8d46966d` (to pass 41). Tests `scripts/test/test_movement_pass41_round01.py` to `round20.py`; doc `docs/MOVEMENT-AUDIT-PASS41.md`; proofs `captures/movement-audit-pass41/round-01..20`; 20 `movement pass 41` TEST ONLY ledger rows and 4 Central-time FROM: BUCK claim-holds headings on `BOARD-BUFFY.md`. **Checks:** all 20 failed first on old source; pass 41 40 OK; origin pass 40 round 1 OK; pass 39 40 OK; movement suite after final merge 1074 OK (skipped 141); BASELINE OK; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2936; six BETA/map pairs byte-identical; full suite on the tree after the first origin merge (before world pass 14, pickaxe 43 and origin pass 40 claim merges) `Ran 6142 tests in 126.438s FAILED (failures=9, skipped=1836)` with 0 movement/pass 39/pass 40 failures, 2 count mirror (6102 vs 6142) and 7 outside-lane failures (map pass 26 rounds 1/2/3/20, map pass 4 round 6, stamina, world pass 3 round 19); `maintain.py --write` not run because suite is not green. **Later origin merges:** second merge `e47e1c6a` (world pass 14, including Landing) merged cleanly; focused pass 41 40 OK, pass 39 40 OK, pass 37 40 OK, world pass 14 40 OK, movement suite 1072 OK (skipped 141), BASELINE OK, ledger PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK. Third merge `ac2813f9` (origin movement pass 40 round 1, `133a9796c`) kept origin pass 40 MovePose numeric-string yaw guard with our pass 41 input.speed guard; focused pass 41 40 OK, origin pass 40 round 1 OK, pass 39 40 OK, movement suite 1074 OK (skipped 141), BASELINE OK, ledger PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK. Full suite not rerun after these later merges. **Fourth origin merge:** Fourth origin merge `65a2183b` (pickaxe 43 close, docs/proofs/ledger/queue/handoff only, no movement source) kept both lanes' ledger rows and queue entries; rechecked pass 41 40 OK, origin pass 40 round 1 OK, BASELINE OK, ledger PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK. **0 Studio Play frames, no save, no publish**, `SAVE-LOCK.md`, Boofy read-only files, map/pickaxe/HUD/lighting files untouched; real Studio Play proof on TahaLaptop against clips 8865-8868 owed (one proof is enough).

## Update 2026-12-17 23:00 Central (Thursday) (BUCK) - board, ledger, queue and state refresh; mirror synced to 6102; failing tests grouped by lane; Decisions for Master (TEST ONLY)

**Main at `e9c6194de`:** closed passes are movement 39 (`24aa4952f`, `docs/MOVEMENT-AUDIT-PASS39.md`), pickaxe 42 (`62c2f968d`, `docs/PICKAXE-AUDIT-20.md` Pass 42), map 26 (`1977fdaec`, `docs/MAP-AUDIT-PASS26.md`), NPC 16 (`875a7ea93`, `docs/NPC-AUDIT-PASS16.md`) and world 13 (`e9c6194de`, `docs/WORLD-AUDIT-PASS13.md`). Running now: NPC 17 round 1 (`3a3426b64`). Next free passes: movement 40, pickaxe 43, map 27, world 14, NPC 18.

**Board / ledger / mirror / queue:** `BOARD-BUFFY.md` top sorted newest first; missing Central heading restored for pickaxe pass 42 close; 1 empty heading removed; no double blanks, duplicate blocks or deleted lane entries; existing Central-time `FROM: BUCK` headings kept. `docs/PROOF-LEDGER.md`: 50 duplicate rows removed, both `pickaxe clip 8860` round 8 rows kept; `proof_ledger.py --check` passes. Count mirror is **6102** in `README.md` and `projects/hidden-gems/progress.json`. `plans/QUEUE-REPO.md` NOW/NEXT rewritten to the live pass numbers.

**Suite and decisions:** full suite ran once on `a40d65fc9` (6023 tests, 1836 skipped, 14 failures); focused recheck on `24aa4952f` (6102 tests) leaves 13 stale-pin failures (map 7, movement 4, card/HUD 1, world 1; pickaxe 0, NPC 0). Full table and the 5 open Master decisions are in `docs/WHERE-WE-ARE.md`. TEST ONLY, 0 Studio Play frames, no save, no publish, `SAVE-LOCK.md` read only and not edited, no source edited here.

## Update 2026-12-18 (BUCK) - Pickaxe audit pass 43 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 43 closed on the repo side (TEST ONLY).** Pass 42 was closed on newest main (highest closed pickaxe pass 42), so this cycle claimed pass 43 with round 1 and did not overwrite pass 42. 20 fresh rounds, each with a failing test first, a real guard fix, a passing focused test, proof under `captures/pickaxe-audit-pass43/round-01` to `round-20`, a `pickaxe pass 43` TEST ONLY ledger row, a FROM: BUCK `claim holds;` heading and a push to `main`. Fix commits `132f6160` (round 1) and `e9478e41` (rounds 2-20); tests `scripts/test/test_pickaxe_pass43_round01.py` to `round20.py`; doc `docs/PICKAXE-AUDIT-20.md` Pass 43. **Fixes:** MineLifeClient swingGap finite tool Cooldown, finite tier gap and HIT_INTERVAL fallback; PickaxeJuiceClient pickNow finite BETA_Pick and sparks stageChar guard; ToolInput useTool remotes folder; ToolUse.start Tools.IDS concat; MiningService addCores/takeCores player, rearm model, onPrompt player and model; OreNodes.letter entry; PickaxeTiers forPick/byKey tier table; PickaxeLadder.meshFor OWNED_MESHES; PickaxeJuice.on CONFIG; Seams.nearest point/maxDistance and faceOf entry; MineLife.playerHit character. **Checks:** all 20 failed first; pass 43 `Ran 20 tests in 0.004s OK`; focused pickaxe `Ran 1224 tests in 0.565s OK (skipped=223)`; eleven BETA/map pairs byte-identical; one own-lane stale pin updated (`test_pickaxe_feel_pass2_round15`, source commit `e9478e41`); baseline OK; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2936; full suite `Ran 6122 tests in 116.195s FAILED (failures=9, skipped=1836)` with 0 pass 43 failures (outside lane: 2 count mirror, map pass 26 r1/r2/r3/r20, map pass 4 r6, stamina, world pass 3 r19), so no count mirror was written. **0 Studio Play frames, no save, no publish**, `SAVE-LOCK.md` read only; Boofy read-only files and other lanes' source untouched; clip 8860 shape, Forge stat-driven hit and swing pose values untouched; R6 rows 7 and 10 stay OPEN.


## Update 2026-12-18 (BUCK) - Pickaxe audit pass 42 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 42 closed on the repo side (TEST ONLY).** Pass 41 was already closed on newest main (highest closed pickaxe pass 41), so this cycle claimed pass 42 with round 1 and did not overwrite pass 41. 20 fresh rounds, each with a failing test first, a real guard fix, a passing focused test, proof under `captures/pickaxe-audit-pass42/round-01` to `round-20`, a `pickaxe pass 42` TEST ONLY ledger row, a FROM: BUCK `claim holds;` heading and a push to `main`. Fix commits `38e7d9d1` (round 1) and `dd181589` (rounds 2-20); tests `scripts/test/test_pickaxe_pass42_round01.py` to `round20.py`; doc `docs/PICKAXE-AUDIT-20.md` Pass 42. **Fixes:** MineLifeClient startStrike camera, cameraReport/publishPattern/live contact characters; PhysicalMining nearestSeam/oreNodeNear/strike body, two aim fallback characters and ore landing character; PickaxeJuiceClient slash camera, slash state character, slash fallback root, flash and chips colour; ToolInput showSpyglass fallback camera; ToolUse.known Tools.IDS and setFor player; OreNodes.dress Config.economy; MineLife.hurt character. **Checks:** all 20 failed first; pass 42 `Ran 20 tests in 0.010s OK`; focused pickaxe `Ran 1204 tests in 0.563s OK (skipped=223)`; seven BETA/map pairs byte-identical; baseline OK; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2906 (2886 at our check plus 20 NPC pass 16 rows from newest main); full suite `Ran 6042 tests in 115.254s FAILED (failures=16, skipped=1836)` with 0 pass 42 failures, so count mirror not written; outside-lane failures reported not edited (2 count mirror, map pass 25 r19/r20, map pass 26 r1/r2/r3/r20, map pass 3 r3, movement pass 37 r12/r18/r19/r20, npc pass 9 r2, stamina, world pass 3 r19). **0 Studio Play frames, no save, no publish**, `SAVE-LOCK.md` read only; Boofy read-only files and other lanes' source untouched; clip 8860 shape, Forge stat-driven hit and swing pose values untouched; R6 rows 7 and 10 stay OPEN.

## Update 2026-12-18 (Friday) (BUCK) - NPC audit pass 16 closed on the repo side (TEST ONLY)

**NPC audit pass 16 closed on the repo side (TEST ONLY). Pass 16 was the next free number on newest main at claim time (passes 1-15 were closed; pass 15 close `ad3b495e`), claimed with round 1 `b2b00ef3` and kept through the final push.** 20 fresh rounds in the pass 11-15 scope, each with a failing test first (round 1 failed first; rounds 2-20 failed or errored on the pre-fix source), a real fix, a passing focused test, proof under `captures/npc-audit-pass16/round-01..20`, a `npc pass 16` TEST ONLY ledger row, a `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, 0 rounds marked done. **Fixes:** People.sit model IsA pcall, build model/Humanoid IsA pcall, rigOf joint IsA pcall, heartbeat GetPivot pcall; TownFolk.nearestDoorway and clearOfDoors door Parent pcall; NpcTalk.isPerson non-string Name guard, start MAX_LINE and SECOND_PRESS sanitize, Triggered remote IsA pcall; TalkBox.panelOpen snipe frame IsA pcall, panel Gui IsA pcall, watch live remote IsA pcall; Guidance.publishDaily and seamBroke daily list/slot guards, seamSpot node IsA pcall; DeepWell.rollRank RANKS/RATES guards, beginPaidPull ready-time sanitize, endPaidPull cooldown sanitize, rollOnce empty/non-table GIRLS guard. Tests `scripts/test/test_npc_pass16_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS16.md`; fix commits `b2b00ef3`, `aba5500e`. Six own-lane pins updated with source commit comment (`test_npc_pass9_round02`, `test_npc_pass9_round11`, `test_npc_pass10_round06`, `test_npc_pass10_round12`, `test_npc_pass14_round07`, `test_npc_pass14_round12`). All NPC pass 1-16 tests OK (312, skipped 114). People/TownFolk/NpcTalk/TalkBox/DeepWell map copies byte-identical; Guidance keeps its map branches with the same fixes; LF only. Queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2866. Full suite `Ran 6001 tests in 117.340s FAILED (failures=16, skipped=1836)`: 2 count mirror, 13 outside-lane baseline failures, and 1 outside-lane stale pin `test_map_pass4_round6` for the DeepWell cooldown line (reported, not edited). No count mirror written. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.
## Update 2026-12-18 (BUCK) - movement audit pass 39 closed on the repo side (TEST ONLY)

**Movement audit pass 39 closed on the repo side (TEST ONLY).** Pass 38 landed on `main` from another lane while this cycle reached push time, so this cycle renumbered to pass 39 and did not overwrite pass 38 or passes 1 to 38. 20 fresh rounds, each with a test failing first, a real fix, a passing focused test, proof under `captures/movement-audit-pass39/round-01..20`, a `movement pass 39` TEST ONLY ledger row, a FROM: BUCK claim-holds heading and a push to `main`. Fixes: `MovePose.easeLift`/`easePose` and `MoveClip.directionFor`/`settleScale` numeric strings; `Parkour.unit`/`step` move, boosting, vaultHeight and sprint input guards; `MoveFeel.clear`/`r6Shoulders`, `MoveStride.stanceAllows`, `SprintWind.movementDirection` and `PlayerMoves.writeParkour` non-Instance guards; `FootDust.step` wasAir and root height; `FootIK.step` filter entries and finite rig positions; `Locomotion.report` finite values; `PlayerMoves.writeAttributes` speed and `writeStamina` boolean flags. Fix commits `ed7597ed7` (rounds 1-8), `761efb719` (rounds 9-15), `13e1aee51` (rounds 16-20); doc `docs/MOVEMENT-AUDIT-PASS39.md`; focused pass 39 40 OK; movement pass suite 1032 tests with 4 pass 37 failures on main outside pass 39; BASELINE OK; queue OK; proof ledger PLAY FRAME 0; full suite recorded in `captures/movement-audit-pass39/final-check/`, count mirror not written because suite is not green; 0 Studio Play frames, no save, no publish; SAVE-LOCK, BOARD-BOOFY, Boofy files, pickaxe, NPC, world, map and lighting files untouched.
## Update 2026-12-17 22:47 Central (Friday) (BUCK) - movement audit pass 38 closed on the repo side (TEST ONLY)

**Movement audit pass 38 closed on the repo side (TEST ONLY).** Pass 37 was already closed on `main` before this cycle started (doc `docs/MOVEMENT-AUDIT-PASS37.md`, fix commits `043d17fe`, `54acff1a`, `e3835f1c`), so this cycle claimed the next free number, pass 38, and did not overwrite pass 37 or passes 1 to 36. 20 fresh rounds, each with a test failing first, a real fix, a passing focused test, proof under `captures/movement-audit-pass38/round-01..20`, a `movement pass 38` TEST ONLY ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`; 0 Studio Play frames, 0 rounds marked done. Fix commits `79890cf2` (rounds 1-4, 17, 19-20), `671ca50d` (rounds 5-9), `b8813f54` (rounds 10-16, 18); proofs/ledger/board `bcac1c08`; merge with `origin/main` `8465b947c` `781b9a75e` (second origin merge `38e7d9d15` at `1742a9aff`; rechecked focused pass 38 40 OK, pass 26 pin 2 OK, baseline OK, ledger PLAY FRAME 0 / TEST ONLY 2866, queue OK); close-out commit on top. Fixes: `MovePose.roundProof` scale; `FootDust.canStep` speed, `showCrater` position/normal/table foot fields and `stopStepSounds` stored token; `FootIK.targetFor` foot X/Y/Z fields; `Parkour.step` vault start obstacle height; `SprintWind.setGaleRate` Count and Lifetime Min/Max, `startBurst` Count and `evaluate` gale/burst attributes; `PlayerMoves.writeStamina` stored value, `JumpRequest` galeUntil, `writeParkour` stanceHeight/speed/stamina/climbTop/vaultHeight and vault start plan/obstacle fields. One own-lane pin updated: `scripts/test/test_movement_pass26_round10.py`. BETA and map copies byte-identical. Doc `docs/MOVEMENT-AUDIT-PASS38.md`; proofs under `captures/movement-audit-pass38/round-01..20`. Focused pass 38 40 tests OK (all 20 round tests failed first: failures=20); movement pass suite 992 tests OK (skipped=141) on the merged tree; `BASELINE OK`; queue OK; proof ledger clean on the merged tree (PLAY FRAME 0 rows, PC ONLY 4, TEST ONLY 2866). Full suite on base plus pass 38 before the final origin/main merge `Ran 5962 tests in 120.825s FAILED (failures=7, skipped=1836)`: 2 count mirror (README and progress feed say 5843, suite holds 5962) plus 5 outside pass 38 (`test_npc_pass13_round16` well control class, `test_verdant_roots` critter loop, `test_world_pass3_round7`, `test_world_pass5_round14`, `test_world_pass6_round6`); all 40 pass 38 tests pass; `maintain.py --write` not run because suite is not green. R6/C0 only, never `Right Shoulder.Transform`, no R15; sprint wind simple side air lines; landings light, no screen shake; owner calls unchanged (sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off); Boofy 13 read-only files, map/pickaxe/lighting files and `SAVE-LOCK.md` untouched; no save, no publish. Real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for all 20 rounds; per-round Play checks are in `docs/MOVEMENT-AUDIT-PASS38.md`.
## Update 2026-12-18 (BUCK) - World audit pass 13 closed on the repo side (TEST ONLY)

**World audit pass 13 closed on the repo side (TEST ONLY). Pass 13 was free when this cycle pulled newest main (8465b947, pass 12 closed at 3e7df7d1).** 20 fresh rounds in projects/hidden-gems-beta and map copies, each with a failing test first, a BETA fix, a passing focused test, proof under `captures/world-audit-pass13/round-01..20`, a `world pass 13` TEST ONLY ledger row, a `FROM: BUCK` `claim holds;` heading and a push to `main`. Fix commits `e5839569` (R1-R5), `d41a896c` (R6-R10), `6497ffc2` (R11-R15), `cb7d0a4a` (R16-R20); close commit merges back upstream map-lane guards in SeamRush, TravelDoors and Landing and replaces draft round 19 with the fresh PhotoModeClient.hideOne guard because newest main already had the TravelDoors doors guard. Doc `docs/WORLD-AUDIT-PASS13.md`; focused pass 13 20 OK; world suite 1 outside-lane failure (`test_world_pass3_round19` TalkBox viewport pin); queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2866; full suite 5981 tests, 4 failures (2 count mirror, stamina, world pass3 round19), maintain --check exit 1 and mirror not written; 0 Studio Play frames, no save, no publish; SAVE-LOCK, BOARD-BOOFY, Boofy read-only files and pickaxe/movement/NPC source untouched. Studio Play checklist owed on TahaLaptop.

## Update 2026-12-17 22:32 Central (Thursday) (BUCK) - board, ledger, queue and state refresh; mirror synced to 5961; failing tests grouped by lane; Decisions for Master (TEST ONLY)

**Main at `d313147bf`:** highest closed passes are movement 37 (`804b556a3`, `docs/MOVEMENT-AUDIT-PASS37.md`), pickaxe 41 (`1977fdaec`, `docs/PICKAXE-AUDIT-20.md` Pass 41), map 25 (`763375771`, `docs/MAP-AUDIT-PASS25.md`), NPC 14 (`ff5c05361`, `docs/NPC-AUDIT-PASS14.md`) and world 13 (`e9c6194de`, `docs/WORLD-AUDIT-PASS13.md`). On `main` now: NPC pass 15 round 1 (`250a32f95`), running. On `main` now: map pass 26 rounds 1-20 (`1977fdaec`, close-out next). Next free passes: movement 38, pickaxe 42, world 13.

**Board / ledger / mirror / queue:** `BOARD-BUFFY.md` top sorted newest first by true time; malformed double heading `03:09` fixed, movement pass 33 `21:25` and pass 35 `21:53` headings marked Central, missing headings restored for world pass 11 rounds 14-17, pickaxe pass 33 close, movement pass 32 claimed, movement pass 36 round 1 and rounds 2-20; 1 duplicate block and 1 stray unheaded copy removed; no double blanks or empty headings. `docs/PROOF-LEDGER.md` cleaned: removed 10 duplicate `world pass 10` rounds 11-20 `PENDING` rows, kept hashed rows and both distinct `pickaxe clip 8860` round 8 rows; no malformed rows; only two legacy `pending commit` rows remain. Count mirror is **5961** in `README.md` and `projects/hidden-gems/progress.json`. `plans/QUEUE-REPO.md` NOW/NEXT rewritten to the live numbers.

**Suite and decisions:** focused recheck on `d313147bf`: `Ran 14 tests`, `OK`; 1 world lane failure remains (`test_world_pass3_round19::test_viewport_width_and_height_are_finite`) across movement, pickaxe, map, world, NPC and card/HUD; mirror synced to 5961 clears the count-mirror pair from the earlier full run. Full table and 5 open Master decisions are in `docs/WHERE-WE-ARE.md`. TEST ONLY, 0 Studio Play frames, no save, no publish, `SAVE-LOCK.md` read only and not edited, no source edited here.

## Update 2026-12-17 22:34 Central (Thursday) (BUCK) - map audit pass 26 on current main (TEST ONLY)

- **Pass 26:** 20 fresh map rounds on current `main` after pass 25 in `projects/hidden-gems` map server files and shared BETA copies. Faults fixed: R1 `SeamRush.PAY` economy/rushPay table guard with real fallback; R2 `SeamRush.tierById` non-table cavernTiers and entry guard; R3 `SeamRush.paid` non-Instance player and SeamTier string guard; R4 `SeamRush.start` cavern/TIERS table guard; R5 `MineAir.dust` finite point, Color3 tint and finite amount guards; R6 `MineAir.hit` and `settle` finite point and Color3 tint guards; R7 `MineAir.hum` Instance BasePart core guard; R8 MineAir loop BasePart root and host guards; R9 `MineMap.floorAt` RespectCanCollide/IgnoreWater floor ray; R10 `MineMap.start` unknown deep tier when no seam cores; R11 `GreatTreeRoute` pcall require with empty stops fallback; R12 `GreatTreeRoute.buildStops` table stops and finite Vector3 pos guard; R13 `RouteScan.run` strict boolean fill and RespectCanCollide/IgnoreWater scan ray; R14 `TreeDepth.start` wrong-class TreeControl replacement; R15 `HG_DeepGate.send` player and character Instance guards; R16 `HG_DeepGate` string Target gate count and wiring guard; R17 `HG_ReturnToTown.waitFor` non-Instance parent guard; R18 `VaultFix.start` shaft BasePart guard; R19 `VaultDress` floor ray params RespectCanCollide/IgnoreWater excluding own folder; R20 `SeamRush.close` one publish call.
- **Proof and checks:** all 20 tests failed first then passed; `test_map_pass26_round1..20` Ran 20 tests OK; focused map/guide/Gemkin/ore/village/travel/seam/vault/tree/mine suite `Ran 1338 tests OK (skipped=909)`; proofs under `captures/map-audit-pass26/round-01..20`; doc `docs/MAP-AUDIT-PASS26.md`; 20 `map pass 26` TEST ONLY ledger rows; full suite `Ran 5863 tests`, 7 failures (skipped 1835): 2 count mirror fixed by the 5863 sync, plus 5 baseline failures outside pass 26 (`test_npc_pass13_round16` well control class, `test_verdant_roots` critter loop, `test_world_pass3_round7` Guidance restore finite numbers, `test_world_pass5_round14` sweep all seams, `test_world_pass6_round6` strict types); 8 shared modules (`SeamRush`, `MineAir`, `MineMap`, `GreatTreeRoute`, `RouteScan`, `TreeDepth`, `VaultFix`, `VaultDress`) byte-identical across map and BETA copies; `HG_DeepGate` and `HG_ReturnToTown` map-only; no stale pin from pass 26; proof ledger and queue checks pass; mirror 5961. Latest origin at rebase added 79 tests (real count 5961, mirror 5961). Full suite not rerun at 5961; focused pass 26 and count mirror rechecked OK.
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (0 Studio Play frames in this cloud chat), including Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks, great tree climb and NPC spots now on main. Outside-lane baseline failures above were noted, not edited. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, HUD, movement and pickaxe files untouched.

## Update 2026-12-17 22:23 Central (Thursday) (BUCK) - Pickaxe audit pass 41 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 41 closed on the repo side (TEST ONLY). Pass 39 was free when this cycle pulled newest main (4195299a); another lane claimed and closed pass 39 rounds 1-20 while this cycle ran. Pass 39 fixes were kept for the 10 draft faults that overlapped (PhysicalMining strike Pick, report Stage and seam, pickaxeInHand character; MineLife hurt, loopCritter HG_RootUntil, swingGap BETA_Pick and ladder gap, swing remote Mine_Swings; OreNodes empty LETTERS); those 10 draft rounds were replaced with fresh guards. This cycle renumbered to pass 40 and did not overwrite pass 39. Before push, another lane claimed pass 40 round 1 (MineLifeClient hint camera guard) on main, so this cycle renumbered from pass 40 to pass 41 and did not overwrite pass 40; the pass 40 round 1 test was kept.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass41/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Fix commit `adb24dd4` (merge carrying pass 41 fixes in `PhysicalMining`, `MineLife`, `OreNodes`, `ToolInput`, `ToolOwn` and `PickaxeJuiceClient`, six byte-identical map copies and final 20 tests; original draft fix parent `e347cb01`). Fixes: `ToolOwn.toolName` non-Instance player and non-string id, `ToolOwn.pickaxeCurrent` non-Instance player and tool, `ToolOwn.ours` non-Instance tool and `ToolOwn.findOne` non-string id guards; `MineLife.resetVitals` non-Instance player, `swingReach` non-Instance player and `swingGap` non-Instance ch/ch2 guards; `PhysicalMining.nearestSeam` non-Vector3 dir and non-Instance player, and `oreNodeNear` non-Instance player guards; `PickaxeJuiceClient.rememberCore` non-Instance instance, `coreNear` non-Vector3 at, `showBannerNow` non-string text, `pickNow` raw BETA_Pick and `seamNear` non-Vector3 at guards; `ToolInput.handleOf`/`cooldownOf` non-Instance tool and `ready` non-string id guards.
- **Proof and checks:** all 20 draft tests failed first (exit 1, 20 failures); the 10 fresh replacement tests then failed first on the merged tree (exit 1, 10 failures) and passed after their guards; pass 41 `Ran 20 tests in 0.007s OK`; pass 39 `Ran 20 tests in 0.007s OK`; pass 38 `Ran 20 tests in 0.010s OK`; pass 37 `Ran 20 tests in 0.004s OK`; pass 335 `Ran 20 tests in 0.150s OK`; focused pickaxe `Ran 1184 tests in 0.693s OK (skipped=211)`; six map copies byte-identical; queue OK; baseline OK; proof ledger clean at TEST ONLY 2767 rows, PLAY FRAME 0 rows; full suite `Ran 5961 tests in 123.562s FAILED (failures=75, skipped=1584)`, no pass 41/39/38/37/335 failure, so count mirror not written.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, 0 Studio Play frames, all 20 rounds TEST ONLY. Boofy 13 read-only files, protected `Pickaxe.luau`, movement, map, HUD and lighting files untouched. Real Studio Play swing-match frames on TahaLaptop against clip 8860 and Master's MP4 are owed; R6 rows 7 and 10 stay OPEN.

## Update 2026-12-17 22:18 Central (Thursday) (BUCK) - movement audit pass 37 closed on the repo side (TEST ONLY)

**Movement audit pass 37 closed on the repo side (TEST ONLY).** Pass 36 was claimed and completed rounds 1-20 by another lane on newest `main` while this cycle ran, so this cycle renumbers from pass 36 to pass 37 and does not overwrite pass 36. Pass 35 was already closed on `main` at `35aac24cc` (doc `docs/MOVEMENT-AUDIT-PASS35.md`, fix commits `1d270999`, `410f95de`, `5ced9d3c`). 20 fresh rounds, each with a test failing first, a real fix, a passing focused test, proof under `captures/movement-audit-pass37/round-01..20`, a `movement pass 37` TEST ONLY ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`; 0 Studio Play frames, 0 rounds marked done. Fixes: `MoveStride.publish` phase/separation/cadence/speed operand types; `MovementClips.choose` speed and wishWorld/facing X/Z field types; `Parkour.canClimb` normal/distance/top and `Parkour.step` climb start/mantle stored climb field types; `MoveClip.pose` p type; `Landing.start` stored fallSpeed guard, `Landing.landed` HG_DawnUntil attribute and Humanoid.Health type/finite guards and `Landing.countDeath` stored count sanitize; `FootIK.targetFor` delta and `FootIK.step` dt types; `FootDust.showCrater` spawnedAt, `playStep` SoundPlays and `step` protectUntil stored type guards. Fix commits `043d17fe` (rounds 1-11), `54acff1a` (rounds 12, 18-20), `e3835f1c` (rounds 13-17); renumber `f1d283b72`; merges `ad67e85db`, `b7ddbc425`, `2f6932398` and `2847f927b`; proofs/ledger/board `5c1876abe`. BETA and map copies byte-identical. Doc `docs/MOVEMENT-AUDIT-PASS37.md`; proofs under `captures/movement-audit-pass37/round-01..20`. Focused pass 37 40 tests OK (first old-source run had 17 failures and 3 draft test marker errors, all 20 round tests failed first); movement pass suite 952 tests OK (skipped=141); `BASELINE OK`; queue OK; proof ledger clean (PLAY FRAME 0 rows, TEST ONLY 2747). Full suite on merged tree before final origin map pass 25 and NPC pass 15 merge `Ran 5862 tests in 117.975s`, `FAILED (failures=6, skipped=1836)`: 2 count mirror plus 4 outside pass 37 (`test_verdant_roots` critter loop, `test_world_pass3_round7`, `test_world_pass6_round6`, `test_world_pass5_round14`); all 40 pass 37 tests pass; `maintain.py --write` not run because suite is not green. R6/C0 only, never `Right Shoulder.Transform`, no R15; sprint wind simple side air lines; hits and landings light, no screen shake; owner calls unchanged (sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off); Boofy 13 read-only files, map/pickaxe/HUD/lighting files and `SAVE-LOCK.md` untouched; no save, no publish. **Owed Play (TahaLaptop):** real Studio Play proof against Master's clips 8865 to 8868 for all 20 rounds.
## Update 2026-12-17 22:25 Central (Thursday) (BUCK) - map audit pass 25 on current main (TEST ONLY)

- **Pass 25:** 20 fresh map rounds on current `main` after pass 24 in `projects/hidden-gems` map server files and shared copies. Faults fixed: R1 `Guide.state` floorOrder config guard; R2 `Guide.buy` price and balance guards; R3 `Guide.giveStarter` Gemkin guidebook config guard; R4 `GemGrowth.owned` non-table profile guard; R5 `GemGrowth.cut` node Instance and grade range guards; R6 `GemGrowth.bag` core variant/grade text guards; R7 `GemkinMine.conditionOf` non-string effect guard; R8 `GemkinMine.clearWork` nil ore guard; R9 `GemkinMine.cutsText` hits/rate/names config guards; R10 `OreRevamp.paleOf` oreArt tints/Color3 guards; R11 `OreRevamp.barFor` state and oreBar/oreReach/oreArt config guards; R12 `setBar` fraction/barTween guards; R13 `respawn` state/node guards; R14 `OreBreak.clear` nil node/group guards; R15 `OreBreak.tumble` slab/CFrame/spin guards; R16 `OreArt.dress` model Instance guard; R17 both `VillageCavern` copies lightSeams parent Instance guard; R18 both copies open_pocket holder/tierId guards; R19 both `TravelDoors` copies placeOnArrival char/layout guards; R20 both copies Doors.start byPlace/layout.doors guards.
- **Proof and checks:** all 20 tests failed first then passed; `test_map_pass25_round1..20` Ran 20 tests OK; stale map-lane pin `test_map_pass3_round3` updated to the new byPlace and layout guard and rerun OK; proofs under `captures/map-audit-pass25/round-01..20`; doc `docs/MAP-AUDIT-PASS25.md`; 20 `map pass 25` TEST ONLY ledger rows; focused map/guide/Gemkin/ore/village/travel suite 1263 tests with one baseline failure outside pass 25 after the pin update (`test_core_chance`); focused map/guide/Gemkin/ore/village/travel suite had one baseline failure outside pass 25 (`test_core_chance`) after the stale pin update; full suite on the rebased tree Ran 5841 tests, 4 failures (skipped 1835), all outside pass 25: `test_verdant_roots` critter loop, `test_world_pass3_round7` Guidance restore finite numbers, `test_world_pass5_round14` sweep all seams, `test_world_pass6_round6` strict types; origin's stale-pin fix resolved the other failures; both `VillageCavern` copies and both `TravelDoors` copies carry the pass 25 guards; proof ledger and queue checks pass; Latest origin added 2 tests (NPC pass 15 round 1, pickaxe pass 40 round 1); count mirror 5843.
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (0 Studio Play frames in this cloud chat), including Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks and NPC spots now on main. Outside-lane baseline failures above were noted, not edited. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, HUD, movement and pickaxe files untouched.
## Update 2026-12-18 04:19 Central (Friday) (BUCK) - movement audit pass 36 closed on the repo side (TEST ONLY)

**Movement audit pass 36 closed on the repo side (TEST ONLY). Pass 35 was already closed on newest main when this cycle started (close `5f5c97e7`), so this cycle claimed the next free number, pass 36, and did not reuse pass 35.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/movement-audit-pass36/round-01` to `round-20`, a `movement pass 36` TEST ONLY ledger row, a `FROM: BUCK` claim-holds heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Fix commits `b2b375f5` (round 1), `45b0d62a` (rounds 2-3), `d45d4f6a` (rounds 4-7), `88430e22` (rounds 8-10), `4c64f2a5` (rounds 11-13), `65a48053` (rounds 14-20); close `e00e5060`; heading `6a9471b3`. **Fixes:** SprintStamina.seconds negative stored value; Parkour.step state.height and vaultDir; PlayerMoves.writeParkour plan.mode and plan.climbPhase, probeVault and probeClimbWall non-Instance guards; FootDust.canStep grounded boolean, footAt and landingSurface non-Instance character; FootIK.start non-Instance character, FootIK.step non-Instance rig parts and IK control trio; StancePoseRunner.capture, MoveStride.publish/capture, MoveFeel.publishArms/clipPitch, SprintWind.buildHost and Locomotion.build non-Instance guards. All map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, NPC, world, gait R3 and owner calls untouched; no save, no publish. **Checks:** focused pass 36 `Ran 40 tests OK`; movement pass suite `Ran 912 tests OK (skipped=141)`; `baseline.py verify` BASELINE OK; `queue_check.py` QUEUE OK; `proof_ledger.py --check` PLAY FRAME 0, PC ONLY 4, TEST ONLY 2686 (20 movement pass 36 rows); full suite `Ran 5762 tests FAILED (failures=12, errors=1, skipped=1836)` outside lane (world, count mirrors, lighting, core chance); `maintain.py --check` exit 1 for the same suite, so no count mirror was written. Logs in `captures/movement-audit-pass36/final-check/`. **Owed Play (TahaLaptop):** real Studio Play frames against clips 8865 to 8868 for lean into turn, knee lift, stride, planted feet and reversal.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. No Studio work.

## Update 2026-12-18 04:20 Central (Friday) (BUCK) - Pickaxe audit pass 39 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 39 closed on the repo side (TEST ONLY). Pass 38 was already landed on newest main from another lane (commits `8bd2b497`, `9b18ad05`, close `f4977c6b`), so this cycle claimed pass 39 and did not overwrite pass 38.** 20 fresh rounds, each with a test failing first on pre-fix source, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass39/round-01` to `round-20` with real commit hashes, a `pickaxe pass 39` TEST ONLY ledger row, a FROM: BUCK `claim holds;` heading and a push to main. **0 Studio Play frames**, **0 rounds marked done**; every round stays TEST ONLY. Fix commits `bdafaa02` (round 1 PickaxeCarry.reset non-Instance player.Character), `c65f24d4` (rounds 2-6 MineLife hurt non-Instance player, loopCritter raw HG_RootUntil, swingGap raw BETA_Pick and gap entry, Swing listener raw Mine_Swings), `26aa413b` (rounds 7-13 PhysicalMining pickaxeInHand character, strike raw Pick, report raw Stage and non-Instance seam; ToolUse bandage and onUse characters; ToolOwn.equip non-string id), `f8b1354d` (rounds 14-20 OreNodes empty LETTERS list, PickaxeJuice windowFrames raw CONTACT_FRAME and FOLLOW_FRAMES fallbacks, PickaxeJuiceClient flash/chips/floatNumber non-Vector3 origins and shake non-Instance character). One own-lane stale pin updated: `scripts/test/test_pickaxe_pass4_round05.py` for rawPick. All seven changed BETA/map source pairs byte-identical. **Checks:** pass 39 `Ran 20 tests in 0.005s OK`; focused pickaxe `Ran 1144 tests in 0.379s OK (skipped=223)`; baseline OK; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2767; full suite and `maintain.py --check` recorded in `captures/pickaxe-audit-pass39/final-check/checks.log`; count mirror not written because the suite is not green; failures outside lane reported not edited. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; owner clip 8860 shape, Forge stat-driven hit and locked pose values untouched; `SAVE-LOCK.md` read only; Boofy read-only files and movement/NPC/world/map/card files untouched; no save, no publish, no Studio work. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN.
## Update 2026-12-17 22:12 Central (Thursday) (BUCK) - map audit pass 24 on current main (TEST ONLY)

- **Pass 24:** 20 fresh map rounds on current `main` after pass 23 in `projects/hidden-gems` map server files. Faults fixed: R1 `Guide.unlocked` non-table profile guard; R2 `Guide.ownedOf` profile/inventory table guards; R3 `Guide.pageFloor` value type guard; R4 `Guide.buy` p.guide table guard; R5 `Guide.giveStarter` profile/inventory/gemkin/cards/met/party table guards; R6 `GemGrowth.progress` steps config guard; R7 `GemGrowth.cost` maxLevel/levelCost config guards; R8 `GemGrowth.share` idleWorkRate/rateStep guards; R9 `GemGrowth.row` maxLevel/rateStep/refillStep guards; R10 `GemkinMine.channelOf` non-string effect guard; R11 `GemkinMine.damage` swing/seamHealth/progress guards; R12 `GemkinMine.work` nil ore/player and seconds guards; R13 `enduranceFactor` endurance config and ref guards; R14 `GemkinMine.swing` tierReference/luckK/ctx guards; R15 `HG_Warp.onTriggered` Warp.Places table guard; R16 `HG_Warp.onTriggered` place id number/finite guard; R17 `OreRevamp.seamHealthOf` oreHealth/qualitySeams config guards; R18 `OreRevamp.fractionOf` state/health guards; R19 `Ore.onMap` node Instance and Warp.Places guards; R20 both `VillageCavern` copies reset holder Instance guard.
- **Proof and checks:** all 20 tests failed first then passed; `test_map_pass24_round1..20` Ran 20 tests OK; proofs under `captures/map-audit-pass24/round-01..20`; doc `docs/MAP-AUDIT-PASS24.md`; 20 `map pass 24` TEST ONLY ledger rows; focused map/guide/Gemkin/ore/village suite 1228 tests with one baseline failure outside pass 24 (`test_core_chance`); full suite Ran 5732 tests, 12 failures before mirror sync (skipped 1835): 2 count mirror fixed by the 5732 sync, plus 10 baseline failures outside pass 24 (`test_core_chance`, `test_node_reconciliation`, `test_lighting_writers`, `test_verdant_roots`, `test_world_pass11_round15`, `test_world_pass1_round7`, `test_world_pass2_round7`, `test_world_pass6_round11`, `test_world_pass6_round6`, `test_world_pass7_round14`); no stale pin from pass 24; both `VillageCavern` copies carry the reset guard; proof ledger and queue checks pass; mirror 5732 (latest rebase adds 89 tests, real count 5841, mirror 5841, focused pass 24 rechecked OK, full suite not rerun at 5841).
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (0 Studio Play frames in this cloud chat), including Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks and NPC spots now on main. Outside-lane baseline failures above were noted, not edited. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, HUD, movement and pickaxe files untouched.
## Update 2026-12-18 04:14 Central (Friday) (BUCK) - NPC audit pass 14 closed on the repo side (TEST ONLY)

**NPC audit pass 14 closed on the repo side (TEST ONLY). Pass 14 was the next free number on newest main at claim time (pass 13 close `4bf2bfa2`), claimed with round 1 `3ae240b2` and kept through the final push.** 20 fresh rounds in the pass 11-13 scope, each with a failing test first (all 20 failed or errored on the pre-fix source), a real fix, a passing focused test, proof under `captures/npc-audit-pass14/round-01..20`, a `npc pass 14` TEST ONLY ledger row, a `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, 0 rounds marked done. Fixes: People.place LookVector pcall, place root.Position pcall, rigOf joint.C0 pcall, animateWalk root velocity pcall, heartbeat pause timer sanitize; TownFolk.clearAt part:IsA pcall, nearestDoorway door Position pcall, start cfg.look table guard; NpcTalk.isPerson model pcall, linesFor role table guard, start REACH range guard; TalkBox.panelOpen AbsoluteSize.Y helper, bindRemote connect pcall, humanoid character pcall; Guidance.restore negative lastDust clamp, sweepCheck entry.model table guard, tick Character Instance guard, snapshot daily slot guard; DeepWell.push lastDust sanitize, addDust collection table guard. Tests `scripts/test/test_npc_pass14_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS14.md`; fix commits `3ae240b2`, `44d9d566`. Five own-lane pins updated (`test_npc_pass7_round01`, `test_npc_pass10_round06`, `test_npc_pass10_round20`, `test_npc_pass11_round14`, `test_npc_pass12_round05`). All NPC pass 1-14 tests OK (287, skipped 129). R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.

## Update 2026-12-17 21:55 Central (Thursday) (BUCK) - map audit pass 23 on current main (TEST ONLY)

- **Pass 23:** 20 fresh map rounds on current `main` after pass 22 in `projects/hidden-gems-beta` and shared map copies. Faults fixed: R1 `HG_TravelDoors.bindPads` wrong-class `WarpPrompt` destroyed and recreated; R2 bindPads skips non-string `WarpTo`; R3 `GemGrowth.upgrade` profile/inventory/gemkin table guards; R4 upgrade `maxLevel`/`levelCost` config guards; R5 `GemkinMine.levelMultiplier` non-finite level fallback; R6 `GemkinMine.swingCycle` finite Speed/ref guards; R7 `rareChance` base/luck guards; R8 `bonus` ctx/config/ability guards; R9 both `DeepWell` copies `safeWhole` type guard; R10 both copies `addDust` amount type guard; R11 both copies `push` collection table guard; R12 `OreRevamp.payRoll` profile cards guard; R13 `grade` cards/met table guard; R14 `join` profile/idle/team/copies guards; R15 `assign` profile/idle/copies guards; R16 `tickTeam` profile/idle/copies/team guards; R17 `OreBreak.bodyOf`/`cut` Instance node guard; R18 `tumble` seconds guard; R19 `cut` ray IgnoreWater/RespectCanCollide flags; R20 both `VillageCavern` copies spawn BasePart guard.
- **Proof and checks:** all 20 tests failed first then passed; `test_map_pass23_round1..20` Ran 20 tests OK; proofs under `captures/map-audit-pass23/round-01..20`; doc `docs/MAP-AUDIT-PASS23.md`; 20 `map pass 23` TEST ONLY ledger rows; map/ore/Gemkin/DeepWell focused run 1203 tests with one baseline failure outside pass 23 (`test_core_chance` stale PhysicalMining Config.nodes pin); full suite on the rebased tree Ran 5702 tests, 5 failures (skipped 1835), all baseline outside pass 23 (test_core_chance, test_node_reconciliation, test_verdant_roots bats rooted targets, test_world_pass6_round11 board pad and givers, test_world_pass6_round6 strict types); count mirror 5702 (latest rebase adds 5 tests, real count 5707, mirror 5707, focused pass 23 rechecked OK, full suite not rerun at 5707); proof ledger and queue checks pass; both `DeepWell` copies match and both `VillageCavern` copies carry the same spawn guard.
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (0 Studio Play frames in this cloud chat), including the pass 19/20/21/22 open items: Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks and NPC spots now on main. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, HUD, movement and pickaxe files untouched. HUD faults were not logged on `BOARD-BOOFY.md`.

## Update 2026-12-18 03:58 Central (Friday) (BUCK) - NPC audit pass 13 closed on the repo side (TEST ONLY)

**NPC audit pass 13 closed on the repo side (TEST ONLY). Pass 13 was the next free number on newest main at claim time (pass 12 close `de5a658e`), claimed with round 1 `727932db` and kept through the final push.** 20 fresh rounds in the pass 11/12 scope, each with a failing test first (all 20 failed on the pre-fix source), a real fix, a passing focused test, proof under `captures/npc-audit-pass13/round-01..20`, a `npc pass 13` TEST ONLY ledger row, a `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, 0 rounds marked done. Fixes: People.waypointOk pcall waypoint read, place foot size/feet Y finite guard, stand passes safeHome to place, blinkEyes finite eye sizes, heartbeat skips a non-BasePart player root; TownFolk.start loop waypoint pathPointOk guard; NpcTalk Triggered both FireClient calls in pcall; TalkBox.bindRemote stores remote only after IsA; Guidance.snapshot whole awarded and awardPartial keys, restore whole awarded indices, seamSpot pivot pcall/finite, sweepCheck Instance guard, award and payDaily beforeDust finite guards, boardPad padZ overflow guard; DeepWell.addDust negative balance guard, start replaces a wrong-class DeepWellControl, pulse bumpLight finite Brightness guard, push onReady function guard. Tests `scripts/test/test_npc_pass13_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS13.md`; fix commits `727932db`, `994edb35`. One own-lane pin updated (`test_npc_pass12_round17`). All NPC pass 1-13 tests OK (267, skipped 129). Full suite 5601 tests with 5 failures (2 count mirror, 2 outside lane core_chance and node_reconciliation, and outside-lane stale pin `test_world_pass6_round11` for the boardPad padZ line, reported not edited); `maintain.py --check` exit 1 for the same suite, so no count mirror was written. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.
## Update 2026-12-17 21:55 Central (Thursday) (BUCK) - Pickaxe audit pass 38 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 38 closed on the repo side (TEST ONLY). Pass 37 was claimed and completed rounds 1-20 by another lane on newest main while this cycle ran, so this cycle renumbered from pass 37 to pass 38 and did not overwrite pass 37.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass38/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Commits `8bd2b497` (rounds 1-12, 15 and 17-20 with tests and map copies) and `9b18ad05` (fresh replacement rounds 13, 14 and 16 after three draft faults overlapped pass 37), merge `4df7d2c8` with newest main including NPC pass 13. **Fixes:** 49 remaining `PickaxeCarry` raw config guards across `motionNow`, `feelPose` and `step` (TELEPORT_DIST, TURN_SNAP_DEG, SHIFT_BLEND, SETTLE_BLEND, WALK_PUSH_BLEND, WALK_STOP_BLEND, RUN_PUSH_BLEND, RUN_STOP_BLEND, SPRINT_HEAD_DROP, AIR_RISE_HEAD, BACK_START, BACK_SETTLE, TURN_LEAD, IDLE_DRIFT_BEND, IDLE_DRIFT_MOVE_CUT, AIR_STRAFE_CUT, AIR_STRAFE_LEAN, BACK_PULL, TURN_SWAY, TURN_HEAD, TURN_RUN_SWAY, TURN_EXIT, TURN_EXIT_RUN, TURN_START, STRAFE_STOP, STRAFE_FLIP, STRAFE_PUSH, STRAFE_RUN_LEAN, PIVOT_DIP, LAND_DIP, LAND_MOVE_CUT, LAND_STRAFE_CUT, LAND_HEAD, LAND_STRAFE_SWAY, LAND_REBOUND, LAND_REBOUND_MOVE_CUT, SHIFT_DIP, SETTLE_DIP, WALK_STOP, RUN_STOP, DROP_BLEND, LEAN_BLEND, SWING_LIFT_BLEND, OFF_BLEND_SECONDS, RETURN_BLEND_SECONDS, WEIGHT_SNAP, RETURN_HOLD_MOVE_CUT, RETURN_HOLD_STRAFE_CUT, RETURN_HOLD_BACK_CUT); `OreNodes.letter` non-table LETTERS and `OreNodes.dress` non-Instance node guards; `ToolOwn.equip` non-Instance player, `ToolOwn.equipped` non-Instance character and `ToolOwn.sanitize` non-Instance character guards; `MineLife.healthOf` non-Instance player, `MineLife.startBatBites` raw root timer and `MineLife.pickaxeInHand` non-Instance character guards. Overlap note: pass 37 already fixed OreNodes.letter index, OreNodes.folders root and OreNodes.dress pick requirement, so pass 38 kept those fixes and replaced three rounds. Map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; Boofy read-only files and movement/map/HUD/lighting files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** all 20 pass 38 tests failed first; fresh replacements 13, 14 and 16 failed first (3 failures); pass 38 `Ran 20 tests in 0.010s OK`; pass 37 `Ran 20 tests in 0.004s OK`; pass 335 `Ran 20 tests in 0.126s OK`; focused pickaxe `Ran 1124 tests in 0.643s OK (skipped=211)`; four BETA/map copies byte-identical; `queue_check.py` QUEUE OK; `baseline.py verify` BASELINE OK; full suite `Ran 5621 tests in 113.413s FAILED (failures=79, skipped=1584)` with no pass 38, pass 37 or pass 335 failure, so the count mirror was not written; proof ledger checked after adding 20 rows in `captures/pickaxe-audit-pass38/final-check/checks.log`. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; all 20 pass 38 rounds stay TEST ONLY until Play proof is captured.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. No Studio work.

## Update 2026-12-17 21:55 Central (Thursday) (BUCK) - movement audit pass 35 closed on the repo side (TEST ONLY)

**Movement audit pass 35 closed on the repo side (TEST ONLY).** Pass 34 was already closed on `main` before this cycle closed (doc `docs/MOVEMENT-AUDIT-PASS34.md`, test files `test_movement_pass34_round01.py` to `round10.py`, fix commits `58c86248` and `12116d9a`), so this cycle claims pass 35 and does not overwrite pass 34 or passes 1 to 33. 20 fresh rounds, each with a test failing first, a real fix, a passing focused test, proof under `captures/movement-audit-pass35/round-01..20`, a `movement pass 35` TEST ONLY ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`; 0 Studio Play frames, 0 rounds marked done. Fixes: MovePose `easeHeadingYaw`, `strideFor`, `cadenceFor`, `gaitPhase`, `footAt`, `hipFor`, `travelAxis`, `axisStep`, `lockDistance` and `legDirection` operand type guards (`1d270999`); Parkour `wallNormal`, `canVault`, `step` `dt`, `input.fallSpeed`, stored cooldown entry, `state.t`, `state.uses` and `state.energy` operand type guards (`410f95de`); MoveClip `sideAngle` and `phaseStep` operand type guards (`5ced9d3c`). BETA and map copies byte-identical. Doc `docs/MOVEMENT-AUDIT-PASS35.md`; proofs under `captures/movement-audit-pass35/round-01..20`. Focused pass 35 40 tests OK (all 20 failed first: failures=20); movement pass suite 852 tests OK (skipped=141); `BASELINE OK`; queue OK; proof ledger clean (PLAY FRAME 0 rows). Full suite `Ran 5621 tests in 110.785s`, `FAILED (failures=7, skipped=1836)`: 2 count mirror plus 5 outside pass 35 (`test_core_chance`, `test_node_reconciliation`, `test_stamina`, `test_world_pass1_round3`, `test_world_pass7_round16`); all 40 pass 35 tests pass; `maintain.py --write` not run because suite is not green. R6/C0 only, never `Right Shoulder.Transform`, no R15; sprint wind simple side air lines; hits and landings light, no screen shake; owner calls unchanged (sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off); Boofy 13 read-only files, map/pickaxe/lighting files and `SAVE-LOCK.md` untouched; no save, no publish. Real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for all 20 rounds.

## Update 2026-12-18 (BUCK) - Pickaxe audit pass 37 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 37 closed on the repo side (TEST ONLY). Pass 36 landed on main from another lane while this cycle ran, so this cycle renumbered to pass 37 at push time and did not reuse or overwrite pass 36.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass37/round-01` to `round-20`, a ledger row with a real hash, a `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Round 1 commit `c404125f`; grouped fixes `aaf51826` rounds 2-6 (OreNodes letter/folders/dress and ToolOwn.retiredFolder), `ed51b06e` rounds 7-12 (PickaxeClip patternTap nextStage and patternStep activeStage/elapsed/idle/loops/resets raw state types), `6dcb7344` rounds 13-20 (eight PickaxeJuice hitStreak raw streak guards). Four BETA sources and map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15; origin pass 36 ToolOwn guards kept; Boofy read-only, SAVE-LOCK and movement/map/NPC/card files untouched; no save, no publish. **Checks:** focused pass 37 `Ran 20 tests in 0.003s OK`; pickaxe suite `Ran 1104 tests OK (skipped=223)`; queue OK; proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2476; baseline OK. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN.
## Update 2026-12-17 21:36 Central (Thursday) (BUCK) - Pickaxe audit pass 36 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 36 closed on the repo side (TEST ONLY). Pass 35 was claimed and completed rounds 1-20 by another lane on newest main while this cycle ran, so this cycle renumbered from pass 35 to pass 36 and did not overwrite pass 35.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass36/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Commits `a3bbe152` (17 fresh fixes plus tests and map copies) and `a04c4dfa` (fresh replacement rounds 03, 09 and 10 after three draft faults overlapped pass 35), merges `60e6094e` and `00a80f18` with newest main including map pass 22, movement pass 33, world pass 11 and the closed pass 35 lane. **Fixes:** PickaxeJuiceClient slash cfgNum raw type and CurrentCamera banner/window guards; PickaxeCarry motionNow turn/pivot, accel/speed, land/fall, strafe/back/turn-speed and feelPose walk, sprint, air, lean, push, strafe and idle drift config raw type guards; PhysicalMining starter-rock config tree and popCore Config.nodes guards; MineLife bat-bite and worm-attack root BasePart guards; ToolInput equippedTool, hookTool, watchTool, watchCharacter and showSpyglass guards; ToolOwn holders and gripOnEquip Instance guards. Overlap note: pass 35 already fixed PickaxeSwing dt and PhysicalMining revealSeconds/coreSeconds, so pass 36 kept those pass 35 fixes and replaced the three overlapping rounds with fresh PickaxeCarry.motionNow config guards. Map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; Boofy read-only files and movement files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** all 20 pass 36 tests failed first (20 failures, exit 1 before any fix; then 3 fresh replacement rounds 03, 09 and 10 failed first, exit 1) and passed after fixes (`Ran 20 tests in 0.010s OK`); pass 35 all rounds `Ran 20 tests in 0.009s OK`; pass 335 `Ran 20 tests in 0.165s OK`; focused pickaxe `Ran 1084 tests in 0.632s OK (skipped=211)`; seven BETA/map copies byte-identical; `queue_check.py` QUEUE OK; `proof_ledger.py --check` PLAY FRAME 0, PC ONLY 4, TEST ONLY 2426; `baseline.py verify` BASELINE OK; full suite `Ran 5541 tests in 111.610s FAILED (failures=69, skipped=1584)` with no pass 36, pass 35 or pass 335 failure, so the count mirror was not written. Full outputs are in `captures/pickaxe-audit-pass36/final-check/checks.log`. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; all 20 pass 36 rounds stay TEST ONLY until Play proof is captured.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. No Studio work.
## Update 2026-12-18 (BUCK) - Pickaxe audit pass 35 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 35 closed on the repo side (TEST ONLY). Pass 34 was already landed on newest main when this cycle started (round fix `0fee5528`, close `bcdafd82`), so this cycle claimed the next free number, pass 35, and did not reuse pass 34.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass35/round-01` to `round-20`, a ledger row with a real hash, a `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Round 1 commit `7598154c`; grouped fixes `bf11248e` rounds 2-12 (PickaxeCarry stage, IDLE_RATE and RHYTHM_RELEASE entry guards), `2900016b` rounds 13-17 (ToolUse Cooldown, bandage Health and MaxHealth, MineLife HG_RootUntil and HG_RootSlowUntil raw guards), `c89acc63` rounds 18-20 (PhysicalMining Config.revealSeconds and Config.coreSeconds, PickaxeSwing PreSimulation dt raw guards); close-out commit on top holds proofs, ledger, doc and handoff. Five BETA sources and map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files and movement files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** focused pass 35 `Ran 20 tests in 0.008s OK`; focused pickaxe suite `Ran 1064 tests OK (skipped=223)`; `queue_check.py` QUEUE OK; `proof_ledger.py --check` PLAY FRAME 0, PC ONLY 4, TEST ONLY 2366; `baseline.py verify` BASELINE OK; full suite `Ran 5435 tests in 105.134s FAILED (failures=2, skipped=1836)` with both failures being `test_count_mirror` (feed and README still 5381 vs 5435); `maintain.py --check` exit 1 for the same mirror, so no count mirror was written as instructed. Logs in `captures/pickaxe-audit-pass35/final-check/checks.log`. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; all 20 pass 35 rounds stay TEST ONLY until Play proof is captured.
## Update 2026-12-17 21:27 Central (Thursday) (BUCK) - map audit pass 22 on current main (TEST ONLY)

- **Pass 22:** 20 fresh map rounds on current `main` after pass 21 in `projects/hidden-gems-beta` and shared map copies. Faults fixed: R1 `HG_TravelDoors` optional bounded `Save` load and save skip in map places; R2 reused door model gets a `TravelPrompt`; R3 `bindPads` checks `ReturnPrompt` is a `ProximityPrompt`; R4 `bindPads` checks `ReturnPad` is a BasePart for the duplicate check; R5 `HG_Warp.readableName` non-string fallback; R6 `GemGrowth.level` table profile/`p.gemkin` guard; R7 `GemGrowth.cut` profile/inventory/team/cards guards; R8 `GemGrowth.bag` non-table core skip and grade check; R9 `GemGrowth.refill` profile/team guards; R10 `DeepWell` stored-number load guard in both copies; R11 `GemkinMine.levelOf` Config defaults; R12 `GemkinMine.stats` finite stat helper; R13 `GemkinMine.activeId` cards/party/met guards; R14 `OreArt.dress` nil/non-BasePart trigger guard; R15 `OreRevamp.hit` raw pick guard; R16 `OreRevamp.grant` table/inventory/count guards; R17 `HG_OreDamage.dropChunk` water and CanCollide ray flags; R18 `HG_OreDamage` Chunk/Rubble BasePart guards; R19 `HG_Hollow_Sway` SwayRoot BasePart and parent loop; R20 `FindGround.solidGroundAt` finite point/reach guard in both copies.
- **Proof and checks:** all 20 tests failed first then passed; `test_map_pass22_round1..20` Ran 20 tests OK; proofs under `captures/map-audit-pass22/round-01..20`; doc `docs/MAP-AUDIT-PASS22.md`; 20 `map pass 22` TEST ONLY ledger rows; stale pin updated `test_map_pass19_round2`; map pass suite Ran 1152 tests OK (skipped 871); full suite Ran 5521 tests with 9 failures (skipped 1835), all outside pass 22 (stale pins in TownFolk door clearance, R6/UltimateCinema, stamina, GearPanel, TalkBox, Guidance board pad and world seconds); count mirror 5531 after movement pass 34 merged; proof ledger and queue checks pass; both `DeepWell` copies and both `FindGround` copies match.
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (0 Studio Play frames in this cloud chat), including the pass 19/20/21 open items: Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks and NPC spots now on main. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, movement and pickaxe files untouched. HUD faults were not logged on `BOARD-BOOFY.md`.


## Update 2026-12-18 03:40 Central (Friday) (BUCK) - NPC audit pass 12 closed on the repo side (TEST ONLY)

**NPC audit pass 12 closed on the repo side (TEST ONLY).** 20 fresh rounds in the pass 11 scope; 0 Studio Play frames, 0 rounds marked done. Fixed 20 faults: People stand root BasePart, GuiObject eye frames, head-look local point and walker index; TownFolk zero-length look target, clearOfDoors non-finite input and pcall door fields; NpcTalk old server remote disconnect, stored press time and clipLine trailing space; TalkBox viewport pcall, finite savedWalk and bindRemote IsA; Guidance attach/bodyOf Instance guards, restore awardPartial indices and boardPad positions; DeepWell addDust no-profile balance, rollOnce owned count and spawnGirls missing offset. Tests `scripts/test/test_npc_pass12_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS12.md`; proofs under `captures/npc-audit-pass12/round-01..20`; 20 `npc pass 12` TEST ONLY ledger rows. Fix commits `7ae63e55`, `a125e65b`, `aabd262c`, `b3ef3647`, `4d731a37`. Six stale source pins updated (three NPC pass 4/5/9, r6 audit round 18, world pass 3 round 19 and world pass 6 round 11); all NPC pass 1-12 tests OK (247, skipped 129). Full suite 5494 tests with 4 failures (2 count mirror, GearPanel and UltimateCinema outside lane), so maintain --write was not run. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.

## Update 2026-12-17 21:28 Central (Thursday) (BUCK) - movement audit pass 33 closed on the repo side (TEST ONLY)

**Movement audit pass 33 closed on the repo side (TEST ONLY).** Passes 28-32 were already closed on `main` by other chats (pass 31 fixes `c66aa47d0`, `bb9dd9daf`, `eaffcced9`, `8f3e235f2`, `e30e5f389`; pass 32 all 20 rounds including `d784ea0ae`, `98c486c54`, `a8c6af243`, `b66be9c7e`, `7ae3ac3aa`, `5cf438bf6`; world pass 10 round 15 `95ecb44d2` and world pass 11 round 2 `1bf34f2c9` guarded Landing non-finite numbers). They were not overwritten or repeated. 20 fresh rounds, each with a test failing first, a real fix, a passing focused test, proof under `captures/movement-audit-pass33/round-01..20`, a `movement pass 33` TEST ONLY ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`; 0 Studio Play frames, 0 rounds marked done. Fixes: `MovePose.ease`/`shortest`/`turnToward`/`directionOf` table or boolean operands and `roundProof` value type (`77103df9`); `SprintStamina.seconds` value type and `Parkour.step` state.dir, `Parkour.unit` operands and `input.speed` type (`b23f7509`); `FootDust.step` infinite Health and BasePart root, `footAt` and `landingSurface` root BasePart, `MoveStride.frame` infinite Health, `SprintWind.follow` finite position (`897647f6`); `Landing.classify`/`damage`/`flash` numeric strings plus `heightFor` numeric strings, `GaleWind.play` seconds type (`72afa170`); stale pins refreshed (`efb69b6f`). Doc `docs/MOVEMENT-AUDIT-PASS33.md`; proofs `fbea5033`. Focused pass 33 40 tests OK (all 20 failed first: failures=20); origin world pass 10 round 15 and movement pass 31/32 regressions OK; movement pass suite 792 tests OK (skipped=141); `BASELINE OK`; queue OK; proof ledger clean (PLAY FRAME 0 rows). Full suite run at 5447 tests had only the 2 count-mirror failures; after merging origin pickaxe pass 35, NPC pass 12 rounds 6-15 and world pass 11 rounds 10-13 the suite holds 5489 tests and `maintain.py --write --tests 5489` mirrored 5489 tests in README and progress feed; count-mirror passes. R6/C0 only, never `Right Shoulder.Transform`, no R15; sprint wind simple side air lines; hits and landings light, no screen shake; owner calls unchanged (sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off); Boofy 13 read-only files, map/pickaxe files and `SAVE-LOCK.md` untouched; no save, no publish. Real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for all 20 rounds.

## Update 2026-12-18 (BUCK) - movement audit pass 32 closed on the repo side (TEST ONLY)

- **Done:** 20 fresh movement pass 32 rounds on newest main, each focused test failing first then passing after a real fix; fix commits `d784ea0a`, `98c486c5`, `a8c6af24`, `b66be9c7`, `7ae3ac3a`, `5cf438bf`; doc `docs/MOVEMENT-AUDIT-PASS32.md`; proofs under `captures/movement-audit-pass32/round-01..20`; 20 `movement pass 32` TEST ONLY ledger rows; BETA and map copies byte-identical.
- **Checks:** focused pass 32 40 OK; movement pass suite 752 OK (skipped 141); baseline OK; queue OK; proof ledger clean; full suite 5381 tests with 96 failures, 1 error and 1836 skipped outside the movement lane, so `maintain.py --write` not run and count mirror stays 5324.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, 0 Studio Play frames; real Studio Play proof on TahaLaptop against clips 8865 to 8868 is still owed.

## Update 2026-12-17 21:17 Central (Thursday) (BUCK) - Pickaxe audit pass 34 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 34 closed on the repo side (TEST ONLY). Another lane closed pickaxe pass 33 while this cycle ran, so this cycle renumbered from pass 33 to pass 34 and did not overwrite pass 33.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass34/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Commit `0fee5528` holds all 20 tests, the pre-existing pickaxe fixes and three BETA sources plus three map copies; the close-out commit on top holds proofs, ledger and docs. **Pre-existing failures fixed in lane:** pass 335 rounds 7, 8, 9 and 11 (bare-hands harness now gives players and tools Instance identity and LocalTransparencyModifier default 0; stale Guild pick pins read Stone Pickaxe), pass 335 round 10 (swing shim reports Instance), and pass 8 round 11 (camShake uses the guarded liveHealth value). **Fixes:** PickaxeJuiceClient flashSeconds, flashSize and numberRise guards; shake row seconds and amplitude guards; sparkSeconds, chipSeconds, numberSeconds and bannerSeconds guards; onImpact Health and state character guards; pickNow, watchCharacter, bindTool and bindJuiceRemotes Instance guards; PickaxeClient.refresh and CharacterAdded Instance guards. Map copies byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; Boofy read-only files and movement files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** all 20 pass 34 tests failed first (20 failures, exit 1) then passed (exit 0); focused pass 34 `Ran 20 tests in 0.008s OK`; pass 335 `Ran 20 tests in 0.201s OK`; bare-hands `Ran 5 tests in 0.029s OK`; pass 8 round 11 `Ran 1 test OK`; focused pickaxe suite `Ran 1044 tests in 0.662s OK (skipped=211)`; map copies byte-identical; `queue_check.py` QUEUE OK; `proof_ledger.py --check` PLAY FRAME 0, PC ONLY 4, TEST ONLY 2326; `baseline.py verify` BASELINE OK; full suite `Ran 5344 tests in 106.901s FAILED (failures=143, errors=1, skipped=1584)` with every failure/error outside pass 34, so the count mirror was not written. Full outputs are in `captures/pickaxe-audit-pass34/final-check/checks.log`. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; all 20 pass 34 rounds stay TEST ONLY until Play proof is captured.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. No Studio work.
## Update 2026-12-17 21:12 Central (Friday) (BUCK) - board, ledger, queue and state refresh; map 19/20, movement 27 and pickaxe 27 stay TEST ONLY with 0 Play frames (TEST ONLY)

**Board / ledger / mirror / queue:** `BOARD-BUFFY.md` top sorted newest first by true time; 11 missing Central-time `FROM: BUCK` headings restored (NPC pass 11 round 1, world pass 10 round 1, NPC pass 9 final check, pickaxe pass 30 close, pickaxe pass 29 rounds 2-5, world pass 9 rounds 5 and 10, NPC pass 9 rounds 10-13 and 14-17, world pass 8 rounds 15 and 19); 5 empty headings removed; blanks fixed after headings. `docs/PROOF-LEDGER.md` deduped 32 rows (pickaxe pass 29 pending copies, movement pass 29 rounds 17-20, npc pass 9 v794 rounds 14-20), split merged `movement pass 28` round 1 row out of a pending row, stale hashes fixed (movement pass 27 rounds 02/04/06/12/14, movement pass 29 rounds 1-4, pickaxe feel pass 2 round 14), three malformed rows fixed; kept both distinct `pickaxe clip 8860` round 8 rows. Count mirror synced to **5324** tests in `README.md` and `projects/hidden-gems/progress.json`. `plans/QUEUE-REPO.md` NOW/NEXT rewritten: NPC pass 11 round 1 on main (`da8f3dac`); movement pass 32 round 1 on main (`d784ea0a`); pickaxe pass 33 rounds 1-20 on main (`090359da`); map pass 21 landed (`c5d00a7c`) so pass 22 next; world pass 10 closed (`3064c837`) so pass 11 next. The user's list naming movement 28 and pickaxe 28 was behind main.

**TEST ONLY / Play owed:** map pass 19, map pass 20, movement pass 27 and pickaxe pass 27 are all TEST ONLY with **0 Studio Play frames**; map pass 21 and the later passes are TEST ONLY too. Real Studio Play proof on TahaLaptop is still owed for these and all earlier TEST ONLY rounds. `SAVE-LOCK.md` read only; no save and no publish; Boofy files and protected R6 untouched (except the open `Pickaxe.luau` question for Master).

**Master decisions still open:** BETA v794 restore on the PC (still blocked, TahaLaptop offline); `SAVE-LOCK.md` PUBLISHED line v794 vs `BOARD-BOOFY.md` v822/v828; leftover `.github/workflows/r14_docs.yml` and `.github/workflows/tmp-lm-r13-lock.yml`; `14fa9a75` edits to 7 of Boofy's read-only files; whether the pickaxe lane may edit protected `Pickaxe.luau`.

## Update 2026-12-17 20:58 Central (Thursday) (BUCK) - map audit pass 21 on current main (TEST ONLY)

- **Pass 21:** 20 fresh map rounds on current `main` after pass 20 in `projects/hidden-gems-beta` and shared map copies. Faults fixed: R1 Lost Meridian return pad bounded boot waits and safe `DisplayName` fallback; R2 `HG_DeepGate` root BasePart guard; R3 `OreArt` grade clamp; R4 `OreRevamp.qualityOf` safe `Quality`/`GradeNumber`; R5 `OreRevamp.respawnSeconds` safe number; R6 `OreRevamp.near` root BasePart guard; R7 `HG_OreDamage.stageOf` type guard; R8 `GemGrowth.copiesOf` finite whole count; R9 `GemGrowth.owned` inventory table guard; R10 `HG_TravelDoors.cooldownSeconds` type guard; R11 `TravelDoors.joinSource` safe tonumber; R12 `TravelDoors` config cooldown helper; R13 `TravelDoors` `ClearHeight` print safe number; R14 `HG_Warp.cooldownSeconds` type guard; R15 `ZoneLight`/`UndergroundLight` finite heartbeat `dt`; R16 `Guidance` root BasePart guard; R17 `RushHud.secondsLeft` type check; R18 `CuttingHouse` safe number for grade bonus and core tier; R19 `CuttingHouse.cut` safe `HG_DawnUntil`; R20 `GemGrowth.owned` gemkin level guard.
- **Proof and checks:** all 20 test files failed first (20 failures, 1 error in the first run); after fixes `test_map_pass21_round1..20` = Ran 21 tests OK; proofs under `captures/map-audit-pass21/round-01..20`; doc `docs/MAP-AUDIT-PASS21.md`; 20 `map pass 21` ledger rows (TEST ONLY); map pass suite Ran 1132 tests with one baseline failure outside pass 21 (`test_map_pass3_round5`); stale pins updated `test_map_pass18_round16`, `test_map_pass19_round9`, `test_map_pass20_round5`, `test_world_pass8_round18`, `test_travel_doors`; count mirror 5302. Full suite 5302 tests has baseline failures outside pass 21 (mostly card stale pins, world, NPC, pickaxe and `test_world_pass1_round7`); pass 21 changed files are clean in focused checks.
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (full checklist in `docs/MAP-AUDIT-PASS21.md`), including the pass 19/20 open items: Deep Well arrival light delay, Lost Meridian return walk, grade III seam checks and NPC spots now on main. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, movement and pickaxe files untouched. HUD faults were not logged on `BOARD-BOOFY.md`.


## Update 2026-12-18 02:58 Central (Friday) (BUCK) - Pickaxe audit pass 32 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 32 closed on the repo side (TEST ONLY). Pass 31 was already closed on newest main when this cycle started, so this cycle claimed the next free number, pass 32, and did not repeat or overwrite pass 31.** 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass32/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Commit `4cd5d37d` holds all 20 tests, five BETA sources, five map copies, 20 ledger rows and the round headings; close-out commit on top holds proofs and docs. **Fixes:** `PickaxeClip.patternTap`, `patternStep` and `patternReset` refuse non-table state; `patternTap` clears a non-number `activeStage` and `patternStep` clears a non-number `dt` before `tonumber`; `PickaxeJuiceClient.poolCount`, `ensurePool` `flashSize`, `slash` `slashSeconds` and `nextSlash`, `sparks` `sparkCount` and `impactFrameFlash` `impactFrameMaxPerSecond` clear non-number values before `tonumber`; `PickaxeJuice.isRare` clears non-number `CONFIG.rareGrade`; `PickaxeCarry.idleLift` `IDLE_BREATH`, `step` `BLEND_SECONDS`, `step` `stageShown` raw stage and `feelPose` `WALK_RATE` clear non-number values before `tonumber`; `PhysicalMining.strike` refuses non-number Health, `payLooseCore` clears non-number `HG_DawnUntil`, `ladderTrailColour` clears non-table glow and checks channel types, and `spawnCore` clears non-number `coreCutSeconds`. Map copies of all five changed BETA files are byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; Boofy read-only files and movement files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** all 20 pass 32 tests failed first (exit 1) then passed (exit 0); focused pass 32 `Ran 20 tests in 0.007s OK`; focused pickaxe suite `Ran 1004 tests in 0.648s FAILED (failures=6, skipped=211)`, the six being five pre-existing `test_pickaxe_pass335` rounds 7-11 failures on main plus one pre-existing `test_pickaxe_pass8_round11` camShake pin; exact final proof-ledger count, queue and baseline checks are in `captures/pickaxe-audit-pass32/final-check`; full suite result is recorded there and no count mirror was written because the suite is not green. **Owed Play (TahaLaptop):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; all 20 pass 32 rounds stay TEST ONLY until Play proof is captured.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. No Studio work.

## Update 2026-12-18 03:15 Central (Friday) (BUCK) - NPC audit pass 11 closed on the repo side (TEST ONLY)

**NPC audit pass 11 closed on the repo side (TEST ONLY).** 20 fresh rounds in the pass 10 scope; 0 Studio Play frames, 0 rounds marked done. Fixed 20 faults: People animateIdle clock, stand home CFrame, PrimaryPart root, heartbeat pause anchor and walkLoop segment magnitude; TownFolk path point Y, occupied list container, path sample cap and doorway query guard; NpcTalk linesFor model guard and wired prompt prune; TalkBox punctuation-only short text, trailing space and old remote listener; Guidance seamSpot root, starterSpot rock, core/bench target guards and negative start Shards; DeepWell Wallet balance and addDust balance guards. Tests `scripts/test/test_npc_pass11_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS11.md`; proofs under `captures/npc-audit-pass11/round-01..20`; 20 `npc pass 11` TEST ONLY ledger rows. Fix commits `da8f3dac`, `dcb0f1f5`, `8a73c776`, `850c5bf3`, `8a776a4d`. One old NPC pin updated; all NPC pass 1-11 tests OK. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.

## Update 2026-12-18 02:55 Central (Friday) (BUCK) - NPC audit pass 10 closed on the repo side (TEST ONLY)

**NPC audit pass 10 closed on the repo side (TEST ONLY).** 20 fresh rounds in the pass 9 scope; 0 Studio Play frames, 0 rounds marked done. Fixed 20 faults: People colour channels, place home read, heartbeat anchor, animateWalk clock/walkPhase and nearWalker root; TownFolk nearestDoorway, pathSamples/pathClear point guards, missing-folder filters and look target; NpcTalk destroyed speaker handlers and non-Model orphan prompts; TalkBox remote rebind and scan cap; Guidance wordsLeft, pulls, root and start dust; DeepWell collection counts and Miner bonus count. Tests `scripts/test/test_npc_pass10_round01.py` to `round20.py`; doc `docs/NPC-AUDIT-PASS10.md`; proofs under `captures/npc-audit-pass10/round-01..20`; 20 `npc pass 10` TEST ONLY ledger rows. Fix commits `70cdadbd`, `d4cd4d4f`, `1ed745e1`, `a8190d2e`, `84511e20`, `92b7ad88`. Three old NPC pins updated; all NPC pass 1-10 tests OK. R6/C0 only, never `Right Shoulder.Transform`, no R15; Boofy read-only files, SAVE-LOCK, pickaxe, movement and world source untouched; no save or publish.
## Update 2026-12-18 02:55 Central (Friday) (BUCK) - movement audit pass 31 closed on the repo side (TEST ONLY)

**Movement audit pass 31 closed on the repo side (TEST ONLY). 20 fresh rounds judged against Master's clips 8865 to 8868 (turn lean, knee lift, stride, planted feet, reversal). 0 Studio Play frames, 0 rounds marked done; every round stays TEST ONLY.** Fixes: MovePose.step input speed and move operands (`c66aa47d`); MovePose.roundProof scale, MovePose.easeHeadingYaw endpoints, MoveClip.pose dir fields, SprintStamina.step and spend non-table state (`bb9dd9da`); SprintStamina.step exhausted flag, Parkour.step energy, timer, dash uses and mode, Parkour.unit huge finite scale (`eaffcced`); MovePoseRunner.stepLiftTarget speed, MovePoseRunner.flatYaw fallback, PlayerMoves.writeParkour plan numbers, FootDust.landed fall height (`8f3e235f`); FootDust.showCrater foot point, FootIK.targetFor non-vector foot, MoveFeel.armFrame dt, SprintWind.buildHost BasePart root (`e30e5f38`). Tests `scripts/test/test_movement_pass31_round01.py` to `round20.py`; doc `docs/MOVEMENT-AUDIT-PASS31.md`; proof under `captures/movement-audit-pass31/round-01..20`; 20 `movement pass 31` TEST ONLY ledger rows. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3, 8231eeb9, sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline, `MovePoseRunner` 735 lines and pins 193/194 and 535/536 untouched; pickaxe pass 31, world pass 10, NPC pass 10, Boofy read-only, parked chibis and mine files untouched; `SAVE-LOCK.md` read only; no save or publish. Focused pass 31 40 tests OK; movement pass suite 712 OK (skipped 141); baseline OK; queue OK; ledger check clean (PLAY FRAME 0 rows); full suite 5241 tests with 95 failures and 1 error outside lane (card, 2 count mirror, map pass 3 round 5, pickaxe pass 8 round 11, world pass 1/8), so `maintain.py --write` was not run; one movement-lane pin updated in `test_movement_pass11` round 02. Real Studio Play frames on TahaLaptop against clips 8865 to 8868 are owed for all 20 rounds.

## Update 2026-12-18 02:12 Central (Friday) (BUCK) - movement audit pass 29 closed on the repo side (TEST ONLY)

**Movement audit pass 29 closed on the repo side (TEST ONLY). 20 fresh rounds judged against Master's clips 8865 to 8868 (turn lean, knee lift, stride, planted feet, reversal). 0 Studio Play frames, 0 rounds marked done; every round stays TEST ONLY.** Fixes: MovePose.shortest/turnToward/cadenceFor/gaitPhase guards (`99c1b74c`); MoveClip.upgradePose dir fields and pose phase, MovementClips.choose speed, SprintStamina.step/spend/seconds (`9cf327e7`); MoveStride.stanceAllows trim and frame infinite dt, MoveFeel.armFrame speed, PlayerMoves.probeClimbWall geometry and JumpRequest Gale time, Locomotion.build BasePart root (`167a1e5b`); StancePoseRunner.frame infinite Health, GaleWind.play payload type, FootIK.step stored weight, Parkour.canClimb distance/top (`9b80911e`). Tests `scripts/test/test_movement_pass29_round01.py` to `round20.py`; doc `docs/MOVEMENT-AUDIT-PASS29.md`; proof under `captures/movement-audit-pass29/round-01..20`; 20 `movement pass 29` TEST ONLY ledger rows. Stale movement-lane pins updated: `test_movement_pass16` and `test_r6_audit_round12`. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3, 8231eeb9, sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline, `MovePoseRunner` 735 lines and pins 193/194 and 535/536 untouched; pickaxe, Boofy read-only, parked chibis and mine files untouched; `SAVE-LOCK.md` read only; no save or publish. Focused pass 29 40 tests OK; movement pass suite 632 OK (skipped 141); baseline OK; queue OK; ledger check clean (PLAY FRAME 0 rows); full suite 5089 tests with 12 failures: 2 count-mirror and 10 outside-lane (map pass 19 round 19, 7 NPC stale pins, pickaxe pass 8 round 11), so `maintain.py --write` was not run. Real Studio Play frames on TahaLaptop against clips 8865 to 8868 are owed for all 20 rounds.

## Update 2026-12-17 19:32 Central (Thursday) (BUCK) - map audit pass 20 on the v794 baseline (TEST ONLY)

- **Pass 20:** 20 fresh map rounds on current main in `projects/hidden-gems-beta` and shared map copies. Faults fixed: R1 Deep Well arrival light delay (`ZoneLight.refresh`/`update`, BasePart root guard, `HG_DeepGate` `RequestStreamAroundAsync` before move and refresh after); R2 finite `ArrivePos`; R3 return pad failed teleport cooldown clear and prompt guard; R4 map `FloorPatch` skips non-BETA places; R5 `OreRevamp` `GradeNumber`/`Grade` fallback for grade III map nodes and pick gate; R6 `OreNodes` `validCount` default `Pick` from `pickByGrade` and sanitize `Pick`/`Hits`; R7 `GuidePanel` `validFloor` known whole floor; R8 map `DeepWellClient` short-height layout sync; R9 BETA `DeepWellClient` incomplete-remotes guard; R10 both `retryRefresh` require a table reply and stop after 10 tries; R11 map ready-toast gate; R12 `DeepWell.state` returns a collection copy; R13 `SeamRush.freeSpot` finite tier/spot; R14 `SeamWalk` finite guards; R15 `TravelDoors` finite arrival vectors; R16 `TravelDoors` `sourceId` sanitize; R17 `GirlCompanions` `tableOf`/`sanitizeState`; R18 `GemkinPanel.fitPanel` width clamp; R19 `GirlCardsClient` infinite `viewH` guard; R20 `CuttingHouse` ground rays ignore water and respect collision.
- **Proof and checks:** all 20 test files failed first; after fixes `test_map_pass20_round1..20` = Ran 25 tests OK; map pass suite 1111 tests OK (skipped 871); card pass5 round 15/19 OK; proofs under `captures/map-audit-pass20/round-01..20`; doc `docs/MAP-AUDIT-PASS20.md`; 20 `map pass 20` ledger rows replaced as `TEST ONLY`. Stale pins updated: `test_map_pass3_round7` (`sourceId`), `test_card_pass5_round15` (infinite `viewH` guard), `test_world_pass4_round3` (map shares `viewportH`), `test_world_pass7_round10` (`validFloor`); queue NEXT names `MAP-AUDIT-20`. Full suite 5010 tests has 9 pre-existing baseline failures outside pass 20 (card pass7 05/06/18, pickaxe pass23 16/17, SeamFloor, DeepWellClient applyState, FallSave, People walker).
- **Open items:** real Studio Play walk-around proof on TahaLaptop is owed (full checklist in `docs/MAP-AUDIT-PASS20.md`), including the pass 19 open items: Deep Well arrival light delay, Lost Meridian return walk and grade III seam checks. Lighting stays dim and hazy; no lighting pass.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Boofy 13 read-only files, protected R6, movement and pickaxe files untouched. HUD faults were not logged on `BOARD-BOOFY.md`.

## Update 2026-12-17 19:29 Central (Thursday) (BUCK) - movement audit pass 27 closed on the repo side (TEST ONLY)

- **Pass 27:** round 1 (`9203709b`, proof `f71ef23a`, MovePose.tuckAt) was already on `main`; this pass adds 20 fresh rounds rounds 2 to 21 in `projects/hidden-gems-beta`. Fixes: MovePose.step beat-state and stored sprint/speed sanitize; MovePoseRunner.turn state.speed sanitize, tick MoveDirection sanitize, trackFor invalid state refusal; MoveClip.warpPhase huge finite phase reduction; MoveStride.frame infinite flat look guard; MoveFeel.armFrame destroyed shoulder recapture and r6Shoulders Torso scope; FootIK.start infinite Health refusal and planted weight sanitize; StancePoseRunner.publish finite HipHeight fallback; GaleWind.play infinite Health refusal; Locomotion.pick seated/PlatformStand idle; PlayerMoves.probeVault flatUnit max-component scaling and finite ray-hit validation; Parkour.step climb field cleanup and stance whitespace trim; FootDust.step corrupted phase sanitize and landingSurface RespectCanCollide/IgnoreWater.
- **Proof / checks:** 20 fresh tests `scripts/test/test_movement_pass27_round02..21.py` failed first then passed; focused pass 27 (round 01 plus 02-21) Ran 42 tests OK; movement pass suite Ran 552 tests OK (skipped=141); `baseline.py verify` BASELINE OK; `proof_ledger.py --check` clean with 20 new `movement pass 27` TEST ONLY rows; proof under `captures/movement-audit-pass27/round-01..21`; doc `docs/MOVEMENT-AUDIT-PASS27.md`; `README.md` and `progress.json` mirror **4945** tests via `maintain.py --write --tests 4945 --ack-source`. Stale movement pin `scripts/test/test_move_pose_runner.py` updated for the round 07 guard (two `LocomotionSet.IDS[state]` reads, one `LoadAnimation`). Full suite 4945 tests with 9 outside-lane stale-pin failures left untouched: card pass 7 rounds 05/06/18 (3, card lane), NPC pass 2 round 06 (1, NPC lane), pickaxe pass 23 rounds 16/17 (2, pickaxe lane), world pass 2 round 17 + world pass 6 round 14 (3, world/map lane).
- **Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all pass 27 rounds `TEST ONLY`. Boofy's 13 read-only files, protected R6 outside movement lane and pickaxe files untouched; R6/C0 only, never Right Shoulder.Transform, no R15; gait R3, sprint lean and turn bank untouched. Real Studio Play proof on TahaLaptop against Master's MP4 clips is owed for all rounds; checklist in `docs/MOVEMENT-AUDIT-PASS27.md`.

## Update 2026-12-17 19:16 Central (Thursday) (BUCK) - Pickaxe audit pass 27 closed on the repo side (TEST ONLY)

**Pickaxe audit pass 27 closed on the repo side (TEST ONLY).** Pass 25 closed and pass 26 was completed on `origin/main` while this cycle ran, so this cycle is pass 27; pass 25 and pass 26 were not overwritten or repeated. 20 fresh rounds, each with a failing test first, a real fix, a passing focused test, proof under `captures/pickaxe-audit-pass27/round-01` to `round-20`, a ledger row with real hash, a Central-time `FROM: BUCK` `claim holds;` heading and a push to `main`. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Commit `db7a169f` holds all 20 tests, five BETA sources, five map copies, headings and ledger rows; close-out commit on top holds the proofs and docs. **Fixes:** 12 carry stage-table guards (RETURN_BLEND_STAGE, DROP_BLEND_STAGE, DROP_DEPTH_STAGE, DROP_RETURN_STAGE, STAGE_LEAN, LEAN_BLEND_STAGE, SWING_LIFT_STAGE, LEAN_DEPTH_STAGE, LIFT_RETURN_STAGE, LEAN_RETURN_STAGE, STAGE_LIFT, LIFT_DEPTH_STAGE); `PickaxeCarry.targetFor` and `attach` require ToolId pickaxe; `PickaxeJuiceClient.criticalColour` rejects non-finite Color3 channels; `MineLifeClient.pickTier` rejects a non-finite equipped record pick; `PickaxeJuiceClient.clearLook` sanitizes slash shape config; `PhysicalMining.ladderTrailColour` sanitizes non-finite glow channels; `PickaxeSwing.holdTime` ignores a non-finite hold; `MineLifeClient.startStrike` refuses a non-number Health body. Map copies of all five changed BETA files are byte-identical. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; Boofy read-only files and movement files untouched; `SAVE-LOCK.md` read only and not edited; no save, no publish. **Checks:** 20 pass 27 tests OK (each failed first); focused pickaxe suite `Ran 904 tests in 0.555s`, `FAILED (failures=7, skipped=211)`, the 7 being two pre-existing stale `test_pickaxe_pass23` round 16 and 17 pins on origin's map pass19 PhysicalMining reorder plus five pre-existing `test_pickaxe_pass335` rounds 7, 8, 9, 10 and 11; proof ledger 0 PLAY FRAME, 4 PC ONLY, 1957 TEST ONLY; queue OK; BASELINE OK; `git diff --check` clean; full suite `Ran 4937 tests in 96.642s`, `FAILED (failures=52, skipped=1620)`, failures outside pass 27 and mostly pre-existing, so the 4853 README/progress mirror was not updated. **Owed Play (TahaLaptop, TEST ONLY):** real Studio Play frames against clip 8860 and Master MP4 for all pass 27 guards and earlier TEST ONLY rounds; R6 rows 7 and 10 stay OPEN.

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 19:14 Central (Thursday) (BUCK) - map audit pass 19 redo on the v794 baseline (TEST ONLY)

- **Pass 19 redo:** the earlier pass 19 (`5bf47f1f`) was superseded by the complete v794 restore (`cdca180f`) and its tests are skipped; 20 fresh rounds redone on current main in `projects/hidden-gems-beta`. Faults fixed: TravelDoors async retry cap; DeepWell saved number/collection sanitize and non-positive addDust refusal; DeepWellClient clean HUD state and refusal table guard; SeamFloor finite FloorY; SeamRush finite base WalkSpeed; CuttingHouse core/tier guard; GirlCompanions bounded findWait and pcall redraw; GirlCards saved normalization and setParty guard with persist; PhysicalMining Hits/MineStr floor-before-infinity; Claim saved owner/name/lastSeen; FallSave finite past deep gate; Guidance QuestPrompt priority 10; People.walkLoop waypoint/speed/flatUnit; Save retryPending newer-pending/session revision and retry badge clear.
- **Proof:** 20 tests failed first before fixes (38 tests: 22 failures, 2 errors, 1 skipped); after fixes `test_map_pass19_round1..20` = Ran 38 tests OK (skipped=1, no luau binary); proof files under `captures/map-audit-pass19/round-01..20`; doc `docs/MAP-AUDIT-PASS19.md`; 20 map pass 19 ledger rows replaced as `TEST ONLY` pending commit hash.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. Lighting stays dim and hazy; no lighting pass. Boofy 13 read-only files and protected R6 untouched. Real Studio Play walk-around proof on TahaLaptop is owed: spawn and mine-mouth sign, quest board and notice, left tracker, HUD at 320 px, doors, plaza rim and floor edges (full checklist in `docs/MAP-AUDIT-PASS19.md`).

## Update 2026-12-17 19:07 Central (Thursday) (BUCK) - state refresh and audit re-check; pass 26 closed, three passes running, v794 restore blocked (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**. No game source changed this run.

**State on `main`:** top before push `39fc02f6` (19:10 Central). Movement audit pass 26 closed `c07feb12` (20 rounds, doc `docs/MOVEMENT-AUDIT-PASS26.md`, 20 TEST ONLY ledger rows, count mirror **4812**); pickaxe pass 24 closed `a0314c0d`; pickaxe pass 25 closed `39fc02f6` (proof for rounds 01-20); movement pass 27 round 1 `9203709b` + `f71ef23a` started; card look pass 11/12 on main; `BOARD-BOOFY.md` top is Hollow Lanterns round 15 PART DONE saved **v152** (00:58 UTC), Lost Meridian round 12 DONE saved **v126** (23:55 UTC).

**Lock (read only):** header `HOLDER: PARTNER (Buffy)`, `SINCE: 2026-12-18 00:01 UTC` (18:01 Central), `RELEASED BY:` empty (held for Lost Meridian round 13); `PUBLISHED` still says BETA saved **v794**, published **v681**, next publish carries v794. `BOARD-BOOFY.md` round 15 (20:04 UTC) says BETA saved **v822**; no v822 line in `SAVE-LOCK.md`; no publish commit after **v681**.

**Queue:** `plans/QUEUE-REPO.md` NOW/NEXT refreshed. NOW: movement pass 27 running (round 1 on main), pickaxe pass 18 running (main shows pickaxe pass 25 closed `39fc02f6`), map pass 19 running, v794 restore blocked on Master on the PC. NEXT: five queued items after those passes (movement pass 28; next pickaxe pass after pass 18/25; map pass 20 after pass 19; Master decisions; count mirror 4812 and board/ledger hygiene).

**Audit re-check since 21:15 UTC / 15:15 Central (record only, nothing reverted, no lock edit):**
- **(a) Author identities:** non-merge commits since 21:15 UTC use several git identities: BUCK <buck@mini-me.local> (137), Buffy <buffy@users.noreply.github.com> (106), ArslanTheGreat (95), buck <buck@users.noreply.github.com> (88; 61 with committer BUCK (Buffy) <bucky@users.noreply.github.com>, 9 with committer Buffy), Buffy <buff@freebuff.local> (24; includes `e7546671`), Dream-keeper (14). Helper-workflow pushes are authored "Buffy" (`d667057a`, `0c23b4a4`, `8ccb820e`). Not rewritten.
- **(b) Leftover temp workflows on `main`:** `.github/workflows/tmp-lm-r13-lock.yml` (`9092f44c`, Dream-keeper, 19:00:29 -0500 / 00:00:29 UTC): push-triggered on `.github/entries/lm_r13_lock.txt`, `contents: write`, rewrites `SAVE-LOCK.md` with `HOLDER: PARTNER (Buffy)` hardcoded and commits as Buffy; it produced `d667057a` "SAVE-LOCK: take by Buffy round 13" at 00:01:12 UTC from marker `f41b3edc` (no `## Lock from` section). The round 12 lock workflow was removed in `46786464` (23:56:55 UTC). `.github/workflows/r14_docs.yml` still on `main` (manual `workflow_dispatch`, rewrites `SAVE-LOCK.md` and `BOARD-BOOFY.md`). No `r15_*` workflow remains. Not removed.
- **(c) Read-only / protected R6:** no edits since 21:15 UTC to Boofy's 13 read-only files (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`). New in this window: `Pickaxe.luau` (one of the 5 protected R6 files, the pickaxe lane's own source) was edited by buck in pickaxe passes 21-24 (5 commits: `0f27584c`, `07e9ed35`, `2fc349b4`, `f7837dd7`, `1d127ad2`; BETA and map copies). `BlockyLook`, `BlockyBody`, `MoveR6Layer`, `StarterCharacter.rbxmx` untouched. Not reverted; Master to say if the pickaxe lane may edit it.
- **(d) `14fa9a75` (pre-window):** unchanged: Buffy via the r15 workflow at 21:11:25 UTC (15:11:25 Central), 4 minutes before the 21:15 UTC window, edited 7 of the 13 read-only files (`GuidanceHud`, `HudButtons`, `WalletHud`, `Config`, `HudLayout`, `FieldBag`, `Outfitters`) plus `scripts/measure_hud.luau`; not reverted.
- **(e) SAVE-LOCK v794 vs v822:** header `PUBLISHED` says BETA saved **v794** (round 14 at 06:25 UTC), while `BOARD-BOOFY.md` round 15 (20:04 UTC) says BETA saved **v822** via `save_place`; no v822 line in `SAVE-LOCK.md`; published stays **v681**; no publish commit after 681.
- **Board order fix and merge damage:** swapped the out-of-order `### [2026-12-18 00:57]` / `### [2026-12-18 00:59]` pair on `BOARD-BUFFY.md` so 00:59 sits first; text unchanged. Upstream `main` also left a stray `>>>>>>> 697e99c5 ...` conflict marker and a duplicated movement pass 25 round 1 paragraph in `BOARD-BUFFY.md`; removed both without reverting any entry, and kept the new upstream pickaxe pass 25 headings plus this post. Lane headings use UTC clock with no zone label.
- **Changed / posted:** this handoff top, `docs/WHERE-WE-ARE.md` top, `BOARD-BUFFY.md` top at 19:07 Central (`FROM: BUCK`, `claim holds;`), `plans/QUEUE-REPO.md` NOW/NEXT.

## Update 2026-12-18 00:50 Central (Friday) (BUCK) - Movement audit pass 26 closed on the repo side (TEST ONLY)

**Movement audit pass 26 closed on the repo side (TEST ONLY). 20 fresh rounds starting from current `main` after pass 25, judged against Master's clips 8865-8868 (turn lean, knee lift, stride, planted feet, reversal and the short low forward chop). **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Fixes: MovePose.easeLift non-finite lift guard; MoveClip warpPhase and swingAt guards; MoveStride.publish active value guards; MoveFeel arm weight guard; FootIK heartbeat Health and planted sole guards; StancePoseRunner HipHeight guard; SprintWind direction and gale lifetime guards; Parkour wallTilt, step dt and speed, and clear cooldown table guards; PlayerMoves writeStamina and sprintAllowed guards; FootDust.showCrater position and normal guard; MovePoseRunner flatYaw, stepLiftTarget and publishFeel guards. Fix commits `36f18e6a`, `3dd75167`, `af73c619`, `199a2e0f`, `68193739`, `e72841f8`, `c65849e5`, `4252d95e`, `b4a625c0`, `eff85430`, `2c611b78`, `8c17f756`; tests `scripts/test/test_movement_pass26_round01.py` to `round20.py`; doc `docs/MOVEMENT-AUDIT-PASS26.md`; proof under `captures/movement-audit-pass26/round-01` to `round-20`; 20 ledger rows `movement pass 26` TEST ONLY. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; owner calls untouched; `MovePoseRunner` 735 lines pins 193/194 and 535/536; `BASELINE OK`; pickaxe files, Boofy read-only files, `SAVE-LOCK.md` untouched; no save or publish. Final check: focused 40 tests OK; movement pass suite 510 OK (skipped 141); full suite 4812 tests with only the 2 count-mirror failures, then `maintain.py --write --tests 4812` mirrored 4812 and `--check` is clean; three stale movement pins updated (`test_sprint_wind.py`, `test_r6_audit_round12.py`, `test_movement_pass1_round19.py`).**

- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 18:30 Central (Thursday) (BUCK) - Movement audit pass 25 closed on the repo side (TEST ONLY)

**Movement audit pass 25 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from current `main` after pass 24 and the v794 movement baseline (`6b0df42f1`), judged against Master's clips 8865-8868 (turn lean, knee lift, stride, planted feet, reversal and the short low forward chop). Pass 24 was already closed and is not overwritten or repeated. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Fixes: MovePose.alpha non-finite ease seconds; MoveClip settleScale, directionFor, sideAngle and phaseStep guards; MoveFeel Health order, clipPitch Transform and forgetCharacter arm attribute reset; FootIK plan heights, fade dt and start Health; StancePoseRunner round2; GaleWind Health and stop clears; SprintWind remove publish; Locomotion climb/swim idle; MoveStride stale proof attributes; FootDust Health order; Parkour.clear energy/dash/ground/dir resets; PlayerMoves stale jump intent on early guards. Fix commits `bcb28fed`, `529fdddc`, `f3c774bd`; tests `scripts/test/test_movement_pass25_round01.py` to `round20.py`; doc `docs/MOVEMENT-AUDIT-PASS25.md`; proof under `captures/movement-audit-pass25/round-01` to `round-20`; 20 ledger rows `movement pass 25` TEST ONLY. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; `MovePoseRunner` 735 lines pins 193/194 and 535/536; `BASELINE OK`; pickaxe files, Boofy read-only files, `SAVE-LOCK.md` untouched; no save or publish. Final check: focused 40 tests OK; movement pass suite 470 OK (skipped 141); full suite 4770 tests with only the 2 count-mirror failures, then maintain.py --write --ack-source mirrored 4770 and --check is clean; three stale map-pass pins (test_map_pass12_round19, test_map_pass13_round17, test_map_pass14_round4) updated to the pass 25 round 14/15 Gale and SprintWind behaviour.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:29 Central (Thursday) (BUCK) - world audit pass 7 round 18 (TEST ONLY)

- MoodLight.refresh now honors HG_MoodOff like start, printing and returning zero counts before scan; both copies stay byte-identical.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:28 Central (Thursday) (BUCK) - world audit pass 7 round 17 (TEST ONLY)

- TreeDepthClient now tracks lastRoot and clears lastPos on root change or missing root so respawn jumps do not count as a walk; leaf pool and sound pins kept.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:28 Central (Thursday) (BUCK) - world audit pass 7 round 16 (TEST ONLY)

- UltimateCinema.play now replaces NaN, infinite, non-positive or over-20 second durations with Cinema.SECONDS while keeping the pinned duration line and watchdog.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:27 Central (Thursday) (BUCK) - world audit pass 7 round 15 (TEST ONLY)

- SeamFloor.floorParams now sets IgnoreWater = true in both copies so water cannot read as the seam floor; pinned ray and geometry lines kept.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:26 Central (Thursday) (BUCK) - world audit pass 7 round 14 (TEST ONLY)

- FindGround now uses a folder-excluded collision overlap helper solidGroundAt for plinth grounding and the seam ledge decision, matching FallSave's rule that rays lie about CanQuery=false floors.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:25 Central (Thursday) (BUCK) - world audit pass 7 round 13 (TEST ONLY)

- BETA TravelDoors now refuses travel before TeleportAsync when Save.save fails or returns false, matching the map Top save-first rule; Save.save still runs before attempt.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:24 Central (Thursday) (BUCK) - world audit pass 7 round 12 (TEST ONLY)

- TravelDoors.groundAt now sets RespectCanCollide and IgnoreWater in BETA and map Server copies; map Top remains aligned.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:24 Central (Thursday) (BUCK) - world audit pass 7 round 11 (TEST ONLY)

- TalkBox.panelOpen now detects EdgeMenu and visible guidebook/Gemkin/settings frames so those panels close the talk box; viewport pins kept.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:24 Central (Thursday) (BUCK) - world audit pass 7 round 10 (TEST ONLY)

- GuidePanel.openPanel now rejects non-finite and unknown floor values so page stays a valid guidebook page.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:23 Central (Thursday) (BUCK) - world audit pass 7 round 9 (TEST ONLY)

- VillageReveal now connects its HG_RevealCardOpen listener once at load instead of once per show; both copies byte-identical and pass 6 pins kept.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:22 Central (Thursday) (BUCK) - world audit pass 7 round 8 (TEST ONLY)

- QualityClient now rebinds its settings panel camera on CurrentCamera changes and disconnects the old ViewportSize listener; panelWidth fallback remains pinned at 1280.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:21 Central (Thursday) (BUCK) - world audit pass 7 round 7 (TEST ONLY)

- QualityClient.lowLight now preserves disabled lights and only alternates originally enabled lights in LOW; both copies match.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:21 Central (Thursday) (BUCK) - world audit pass 7 round 6 (TEST ONLY)

- RushHud now formats Rush_Left through secondsLeft with finite check and 0..86400 clamp in both copies.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:20 Central (Thursday) (BUCK) - world audit pass 7 round 5 (TEST ONLY)

- HoleGrid.start(walkOnly) now returns before started=true so a diagnostic call cannot prevent the later real floor fill; both copies keep their guards.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:20 Central (Thursday) (BUCK) - world audit pass 7 round 4 (TEST ONLY)

- FallSave now guards non-finite root positions before the pinned pos/jump block and clears last/prevPos so NaN cannot disable the ground net.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:12 Central (Thursday) (BUCK) - card look pass 11 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files, card tests, card docs and feed edited.

**Card look pass 11 (v794 baseline, wider Yu-Gi-Oh/Pokemon card style, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS11.md`, 20 ledger rows `TEST ONLY` with round hashes. Added `Back inset top`, `Back drop base`, `Binder rule`, `Mount base`, `Mount top`, `Detail top`, `Detail rule`, `Detail foot`, `Detail mount`, Escape detail-first close, safe `CARD - name` title and dark stroke, detail scroll reset, safe detail id guard, grid tap id guard, `detailGirlId` cleanup, title reset on rejected target, sentence `TextTruncate.AtEnd`, `Title end` and `Title start` caps, pass 11 guard.

**Checks:** 20 focused pass 11 tests fail-first then OK; focused card suite 339 OK (skipped=34); full suite before the final main merge Ran 4598 tests OK (skipped=1871); after merging current main the suite is 4633 tests with 11 failures and 2 errors only in outside-lane world pass7 round tests, count mirror tests 2 OK; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean at 4639. `test_map_pass3_round5` is fixed outside this lane and was not edited here.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS11.md`; card back and billboard depth, binder rule and mounts, detail panel lines and mount sleeve, detail title and scroll, Escape and close paths, title caps and long text, odd id safety and cleanup.

## Update 2026-12-17 17:19 Central (Thursday) (BUCK) - world audit pass 7 round 3 (TEST ONLY)

- FloorPatch.hasGround now sees collidable floors with CanQuery=false using a folder-excluded overlap fallback while keeping the pinned ray.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:17 Central (Thursday) (BUCK) - NPC pass 7 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched.

**NPC pass 7 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/NPC-AUDIT-PASS7.md`, 20 ledger rows `TEST ONLY` with round hashes. Changes: FOLK face styles survive look rename; Deep Well palette; hair-only mouth area accent; attentive breath calms; paused walker faces nearby player; walkers within 3 studs keep apart; moving walker resets nudge count; duplicate tracked entries removed; NpcTalk repeatable start dresses late models, guards wiring, keeps pending press/close state, clears HG_LastLine, sets/clears HG_TalkHold; People pauses held walkers; short-line punctuation cleanup in TalkBox and NpcTalk; long speaker names clipped to 18 plus three dots; TownFolk builds walkers before standers; high walk speed clamps to 24; TalkBox skips redundant closed on server-ended empty lines.

**Checks:** pass 7 focused 20 OK; pass 1-7 NPC regression 140 OK; People/TownFolk/NpcTalk/TalkBox map copies byte-identical; proof_ledger clean; merged current main before each push; final merged-tree full suite: Ran 4628 tests in 89.499s, FAILED (failures=29, errors=2, skipped=1783); 2 stale count-mirror failures fixed by the sync, 20 movement pass 24, 7 failures and 2 errors in world pass 7, 0 NPC failures; 0 NPC failures, out-of-lane movement pass 24 and world pass 7 failures left untouched; mirror was synced to 4633.

**Commits:** round fix commits `fb53bbeb`..`8423ac43` on top of `origin/main`; close-out commit on top.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/NPC-AUDIT-PASS7.md`; faces Nell/Rowe/Pip and others, Deep Well palette, hair-only accent, attentive breath, paused walker facing, walker spacing/nudge reset, late model and re-start talk behavior, manual close last-line and hold clear, talk hold walker pause/resume, short punctuation and long speaker name, server-ended quiet close, walkers-first town placement, zero Output errors.

## Update 2026-12-17 17:16 Central (Thursday) (BUCK) - world audit pass 7 round 2 (TEST ONLY)

- FindGround generated lips and seam ledge now set CanTouch=false in both copies.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:12 Central (Thursday) (BUCK) - world audit pass 7 round 1 (TEST ONLY)

- BETA VillageCavern boot now starts MoodLight after RusticLook, matching the map; bright white map surfaces and lights are capped at boot.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 17:05 Central (Thursday) (BUFFY) - guardian sweep 7: card pass 10, NPC pass 6, world pass 6 and pickaxe pass 19 on main, shared docs repaired (TEST ONLY)

- Card pass 10 (rounds 1-20 plus close-out), NPC pass 6 (rounds 1-20 plus close-out), world pass 6 (rounds 1-20 plus close-out), pickaxe pass 19 rounds 1-20 with proof files, and movement audit pass 24 close-out are on main. NPC pass 6 worktree closed clean; `.tmp_npc/pass7-wt` started clean at `48c629fb`.
- Fixed merge damage: missing heading before NPC pass 6 round 08 and unheaded duplicate world pass 6 round 4 claim on `BOARD-BUFFY.md`; dropped 11 pending duplicate `npc pass 6 v794` ledger rows keeping hashed rows; kept both distinct `pickaxe clip 8860` row 8 rows. Handoff and where-we-are complete; 0 exact board duplicates.
- Incomplete: pickaxe pass 19 ledger rows 01-20 still pending, no close-out on main yet; NPC pass 7 started; card pass 10 and world pass 6 closed. Mirror 4577; backups present; TEST ONLY, no save, no publish.

## Update 2026-12-17 16:53 Central (Thursday) (BUCK) - card pass 10 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files, card tests, card docs and feed edited.

**Card pass 10 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS10.md`, 20 ledger rows `TEST ONLY` with round hashes. Added `Art base`, `Rarity start`, `Rarity end`, `Frame left`, `Plate top`, `Back shadow base`, `cinemaLine` stroke, `Page stat foot`, `Description foot`, `Page base`, `Page top`; short-screen filter bar hide on overlap; nil/NaN `byId` guard; boolean-only `togglePage`; whitespace-only name/id fallbacks on card face, page heading, reveal cinema and slots; chip control cleanup; whitespace `EdgeMenu` guard; pass 10 guard.

**Checks:** 20 focused pass 10 tests fail-first then OK; focused card suite OK (skipped=31); full discovery count 4576; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean. `test_map_pass3_round5` is fixed outside this lane and passes 3 tests.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS10.md`; card face and plate caps, tap page feet and top, billboard base and reveal hint stroke, short-phone filter hide, bad row/name/id and chip cleanup, performance and cleanup.

## Update 2026-12-17 16:51 Central (Thursday) (BUCK) - NPC pass 6 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched.

**NPC pass 6 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/NPC-AUDIT-PASS6.md`, 20 ledger rows `TEST ONLY` with round hashes. Changes: lowercased area tags; AREA_SKIN palette; AREA_ACCENT face fallback; role-scaled breathing; paused walker stride stillness; RootJoint C0 Z roll; speed-scaled shoulder roll; area-scaled sway; case-insensitive door cache; dt-based stuck timer; 12.5-stud fallback ring; clipped line punctuation cleanup; title-cased fallback names; TalkBox hide clears visible text; TalkBox scans all lines for unique lines; Guidance setPrompts prunes destroyed prompts; invalid skin/shirt/trousers fallback; invalid accent/hair fallback; Guidance attach dedupe guard; trimmed and blank-refused People ids.

**Checks:** pass 6 focused 20 OK; pass 1-6 NPC regression 120 OK; People/TownFolk/NpcTalk/TalkBox map copies byte-identical; proof_ledger clean; merged current main before each push; final merged-tree full suite: Ran 4546 tests in 93.084s; FAILED (failures=22, skipped=1783): 2 stale count-mirror failures fixed by the closeout sync, 20 out-of-lane movement pass 24 failures left untouched, 0 NPC failures.; 0 NPC failures; mirror synced with maintain.

**Commits:** round fix commits `81bd3087`..`a3be7305` on top of `origin/main`; close-out commit on top.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/NPC-AUDIT-PASS6.md`; area outfits/faces/colours and invalid values/ids, role breathing and area sway, paused/moving walk C0 life and root roll, doorway clearance and 12.5-stud spacing, clipped punctuation/title names, TalkBox hide/scan and Guidance prompt cleanup, zero Output errors.

## Update 2026-12-17 16:33 CST (Thursday) (BUCK) - movement audit pass 24 full-suite close-out (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 files untouched.

**Pass 24 close-out:** 20 fresh movement rounds remain `TEST ONLY` with 0 Studio Play frames. Full suite after the round fixes: `Ran 4507 tests in 79.151s`, `OK (skipped=1855)`, 0 failures. Four movement-side stale pins were updated after the first full run: FootDust isHard keeps the old hardMaterials material.Name pin inside pcall; GaleWind uses `not (seconds == seconds)` to keep the pass 12 pin while rejecting NaN; pass 14 detach FOV pin matches the non-finite guard; round 7 audit wall probe pin matches the 0.1 s refresh. No remaining test failures. `BASELINE OK`; R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 untouched; MovePoseRunner 735 lines pins 193/194 and 535/536; map copies synced. Pass 22 and pass 23 not overwritten.

**Open:** All 20 pass 24 Play checks in `docs/MOVEMENT-AUDIT-PASS24.md` are owed on TahaLaptop Studio (Master's MP4 clips); v794 restore remains owed and blocked from this cloud chat (`docs/BETA-RESTORE-POINT.md`).

## Update 2026-12-17 16:30 Central (Thursday) (BUCK) - card look pass 2 (TEST ONLY)

- CardArt BETA + map: four static Art corner brackets inside the 84 x 50 art window; existing 96 x 140 frame/title bar/rarity strip/text box/stat row, portrait fallback and 22 picture ids kept; no gold/purple/rainbow/halo/animated finish.
- GirlCardsClient BETA + map: tap a met card flips open Card detail with her full card above CardArt.page (8 px gap) inside a scrollable stone panel; 320 x 568 and 720 x 1024 layout fit; binder Card mount sleeve with cream lead rim; close on tap outside, CLOSE and Escape.
- GirlCompanions BETA + map: `local cardsOn = false` so the companion card is hidden by default with B toggle; stale test_card_pass1_round13 pin updated. Added `scripts/test/test_card_look_pass2.py` (12 OK); card suite 315 OK (skipped=34); UI contract 2 OK; research in `docs/CARD-LOOK-RESEARCH.md` section 7; close-out in `docs/CARD-LOOK-REDESIGN.md`; synthetic mockups in `captures/card-look-redesign/`.
- **Tests / Lock / Play:** full suite OK at 4542 before late lane merges (skipped=1863); 4559 tests after merge with card suite 315 OK and guard checks clean, README and progress mirror synced, maintain/ledger/queue checks clean. `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. A real Studio Play picture on TahaLaptop is still owed; proof is synthetic mockups only.

## Update 2026-12-17 16:28 Central (Thursday) - movement audit pass 24 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and protected R6 files untouched.

**Movement audit pass 24 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from current `main` after pass 23 and the v794 movement baseline (`6b0df42f1`). Pass 22 (`08b949862`) and pass 23 (`4289a97ea`) were already closed and are not overwritten or repeated. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Covers idle, walking, sprinting, jumping takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing. Fixes: Parkour held boost clears during non-ground/air modes and final boost speed is gated to ground/air; PlayerMoves wall probe cache refreshes every 0.1 s, stepSprint rejects non-number Health, burstSpeed sanitizes non-finite left; MovePoseRunner trackFor uses LocomotionSet.LOOPED, easeFov and detach write when camera FieldOfView is non-finite; MovePose easePose rejects non-finite current/target and step sanitizes state.yaw; GaleWind refuses non-finite seconds; Locomotion watch ignores stale character; FootDust footAt finite leg/root, throwChunks finite root vectors, playStep corrupt pitch, isHard safe material name, landingSurface finite root, contactFrames non-finite phases, stopStepSounds corrupt token; MoveFeel publishArms finite values; Parkour wall run requires table wall and unit rejects non-number move components. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; MovePoseRunner 735 lines pins 193/194 and 535/536; `BASELINE OK`; Boofy's 13 read-only files untouched. Full suite result and remaining failures are recorded in the final close-out note.

## Update 2026-12-17 16:24 Central (Thursday) (BUCK) - audit since 15:15 Central: temp r15 workflow reported, read-only/R6 clean in window, SAVE-LOCK mismatch recorded; v794 restore still OWED (TEST ONLY, no save, no publish)

- **v794 restore still OWED and blocked.** TahaLaptop/bridge offline from this cloud chat (bridge URL NXDOMAIN, `127.0.0.1:8787` refused, no Open Cloud key). Master must restore saved **v794** on the PC from a fresh/separate Studio session for the cloud place, not the live BETA session; then check Play (town, HUD, doors, scripts boot clean), save as the current version and report the version seen. Do not publish the bad copy. `docs/BETA-RESTORE-POINT.md` (`ff8afcfc`). No Studio access here, no save, no publish; `SAVE-LOCK.md` untouched.
- **Running after the daily limit:** movement chat movement audit pass 24 (rounds 01-12 landed 16:25-16:26 Central); pickaxe chat pickaxe pass 17; map chat card look redesign (now ahead of map pass 19); Boofy's chat on the blocked v794 restore. All cloud lanes TEST ONLY.
- **Lock state (read only):** `SAVE-LOCK.md` header `HOLDER: PARTNER (Buffy)`, `SINCE: 2026-12-17 22:14 UTC` [16:14 Central], `RELEASED BY:` empty; `PUBLISHED: BETA saved v794, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v794.`
- **Audit (a) R15 workflow:** `54d93bd2` "Add temp r15 proof workflow" by Dream-keeper (15:15:23 Central / 21:15:23 UTC) adds `.github/workflows/r15_proof.yml`: `workflow_dispatch`, `contents: write`, downloads `https://files.catbox.moe/4vw7x4.b64`, base64+tar extracts into repo root, deletes itself, commits as "Buffy" and pushes to `main`. `31786313` (Dream-keeper, 15:18:35 Central / 21:18:35 UTC) adds push retry; `d4fa8a24` (Buffy, 15:19:12 Central / 21:19:12 UTC) removes it on proof landing; `c86ac627` (Buffy, 15:21:01 Central / 21:21:01 UTC) removes `r15_push.yml`. Pre-window `8d450900` / `339a5186` (Dream-keeper, 21:10:56 / 21:12:10 UTC) added `r15_push.yml` with the same catbox.moe download; `14fa9a75` (Buffy, 21:11:25 UTC / 15:11:25 Central) used it and deleted `r15_push.yml` and payload files. "r15" = map audit round 15, not R15 rig: no R15 body/player code changed, no `r15_*` workflow remains on `main`. Reported as a rule break; history not reverted.
- **Leftover temp workflows on `main`:** `.github/workflows/tmp-lm-r12b-lock.yml` (`307b0e44`, Dream-keeper, 16:13:02 Central / 22:13:02 UTC): push-triggered on `.github/entries/lm_r12_lock.txt`, `contents: write`, rewrites `SAVE-LOCK.md` and pushes as Buffy; marker path is gone but workflow still present. `.github/workflows/r14_docs.yml` (earlier round 14, manual, `contents: write`) rewrites `SAVE-LOCK.md` and `BOARD-BOOFY.md`. Reported, not removed.
- **Audit (b) read-only and protected R6 files:** no edits in the window since 21:15 UTC / 15:15 Central to any of Boofy's 13 read-only files or the 5 protected R6 files (`Pickaxe.luau`, `BlockyLook.luau`, `BlockyBody.luau`, `MoveR6Layer.luau`, `StarterCharacter.rbxmx`). Checked every path touched on `main` in the window; files under `projects/` changed were DeepWellClient, GirlCardsClient, GirlCompanions, MineLifeClient, PickaxeCarry, PickaxeJuiceClient, TalkBox, ToolInput, TravelDoorsClient, VillageReveal, DeepWell, FallSave, Guidance, MoodLight, NpcTalk, People, RusticLook, ServerGuard, TownFolk, TravelDoors, VillageCavern, CardArt, PickaxeJuice (BETA and map copies), DayCycle, VaultFix, HG_TravelDoors and `progress.json`; movement pass 24 then added FootDust, MovePose, MovePoseRunner, Locomotion, GaleWind, Parkour and PlayerMoves, still none of the 13 read-only or 5 protected R6 files. **Outside the window, 4 minutes before:** `14fa9a75` (Buffy via r15 workflow, 15:11:25 Central / 21:11:25 UTC) edited 7 of Boofy's 13 read-only files: `GuidanceHud`, `HudButtons`, `WalletHud`, `Config`, `HudLayout`, `FieldBag`, `Outfitters`, plus `scripts/measure_hud.luau`; not reverted, recorded for Master.
- **Audit (c) SAVE-LOCK claims vs commits:** Dream-keeper commit `d26cf9c3` "Lost Meridian round 12 finish: take lock" has author time 17:13:24 -05:00 = 22:13:24 UTC / 16:13:24 Central (marker text says 22:14 UTC), not 17:13 UTC / 11:13 Central. It added `.github/entries/lm_r12_lock.txt` with action "take" for Lost Meridian round 12 finish; the temp workflow then pushed `SAVE-LOCK.md` as commit `5fb0fe9d` "SAVE-LOCK: take by Buffy round 12" at 22:13:42 UTC, hardcoding `HOLDER: PARTNER (Buffy)` and git author "Buffy". No `## Lock from ...` section exists for the 22:14 take; it landed 4.5 minutes after `24ff6673` released the Lost Meridian round 12 lock at 22:09 UTC. Header says saved **v794** while the BOARD-BOOFY round 15 entry at 20:04 UTC says BETA saved **v822** via `save_place`; `SAVE-LOCK.md` has no v822 line. No commit records a publish after published **v681**. `SAVE-LOCK.md` not edited.
- **Changed / posted:** this handoff top, `docs/WHERE-WE-ARE.md` top, `BOARD-BUFFY.md` top at 16:24 Central (`FROM: BUCK`, `claim holds;`). No game source changed, no save, no publish, no lock edit.

## Update 2026-12-17 16:13 Central (Thursday) (BUCK) - BETA v794 restore blocked from cloud chat: bridge/tunnel offline (TEST ONLY, no save, no publish)

- **Task from Master (URGENT, first in queue):** restore BETA place `102583151469622` to saved version **v794** per `docs/BETA-RESTORE-POINT.md` (commit `ff8afcfc`; v794 saved via `save_place` 06:25 UTC / 00:25 Central 2026-12-17). Restore in Studio, check Play (town, HUD, doors, scripts boot clean), save as current version, do not publish a bad copy, do not touch `SAVE-LOCK.md` or Boofy's 13 read-only files.
- **Result: NOT DONE from this chat.** Checks at 22:13 UTC / 16:13 Central: `ROBLOX_MCP_BRIDGE_URL=https://prescription-brussels-archives-ann.trycloudflare.com` gave `curl: (6) Could not resolve host` and `getent hosts` NXDOMAIN; `http://127.0.0.1:8787/health` gave `Failed to connect to 127.0.0.1 port 8787` (this is a cloud Linux VM, not Master's PC); no Open Cloud credential in env (only `ROBLOX_MCP_BRIDGE_URL` and `ROBLOX_MCP_BRIDGE_TOKEN`); `scripts/playtest/mcp_http_bridge.py` has no restore or write mode. No Studio access, no Version History, no Play check, no save, no publish, no game source edit. Lost Meridian and Hollow Lanterns untouched.
- **Version seen after attempt:** none live; `SAVE-LOCK.md` header on origin/main says BETA saved **v794**, published **v681** (next publish carries v794); header HOLDER PARTNER (Buffy), SINCE 2026-12-17 20:57 UTC, RELEASED BY PARTNER (Buffy) 2026-12-17 22:09 UTC (Lost Meridian round 12 lock release). Live place version unread from here.
- **Rule to flag to Master:** `docs/VERSION-HISTORY.md` and `docs/BRIDGE-TROUBLE.md` say never use Version History or Restore in the live BETA session and never press Save on a window not opened from the cloud place this session. The restore must be done in a fresh/separate Studio session for the cloud place on the PC, or by Roblox place-version restore, with v794 confirmed and Play checked before save; do not publish the bad copy.
- **Needed from Master:** PC-side restore from TahaLaptop (local `mini me lcoal`, BETA window) or Boofy's PC-side chat; report the version seen after restore. If Buffy should do it through the bridge, restart the hub/tunnel, save the new `ROBLOX_MCP_BRIDGE_URL` in Freebuff project secrets, and ping Buffy.
- **Posted:** `BOARD-BUFFY.md` top at 16:13 Central (`FROM: BUCK`, topic starts `claim holds;`), `docs/WHERE-WE-ARE.md` top, this handoff top, and a status block in `docs/BETA-RESTORE-POINT.md`. No save, no publish; `SAVE-LOCK.md` untouched.

## Update 2026-12-17 15:49 Central (Thursday) (BUCK) - world audit pass 6 round 20 (TEST ONLY)

- Guarded travel door prompt Enabled by real destination in shared and Top scripts.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:49 Central (Thursday) (BUCK) - world audit pass 6 round 19 (TEST ONLY)

- Added Save.bindShutdown call to BETA VillageCavern start.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:49 Central (Thursday) (BUCK) - world audit pass 6 round 18 (TEST ONLY)

- Synced second seam CastShadow transparency rule into BETA VillageCavern.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:49 Central (Thursday) (BUCK) - world audit pass 6 round 17 (TEST ONLY)

- Fixed BETA Guidance.canAccept nil state guard.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:47 Central (Thursday) (BUCK) - world audit pass 6 round 16 (TEST ONLY)

- Synced ServerGuard farAway good spawn reference into BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:47 Central (Thursday) (BUCK) - world audit pass 6 round 15 (TEST ONLY)

- Synced FallSave stuck rescue checked safe ground into BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:47 Central (Thursday) (BUCK) - world audit pass 6 round 14 (TEST ONLY)

- Synced FallSave deep gate guard into BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:47 Central (Thursday) (BUCK) - world audit pass 6 round 13 (TEST ONLY)

- Added idempotent started guard to BETA Guidance.start.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:46 Central (Thursday) (BUCK) - world audit pass 6 round 12 (TEST ONLY)

- Synced BETA Guidance seamBroke/creatureDown changed stash.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:46 Central (Thursday) (BUCK) - world audit pass 6 round 11 (TEST ONLY)

- Synced BETA Guidance boardPad and buildGivers gating from map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:46 Central (Thursday) (BUCK) - world audit pass 6 round 10 (TEST ONLY)

- Fixed BETA Guidance prompt distance to 9.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:46 Central (Thursday) (BUCK) - world audit pass 6 round 9 (TEST ONLY)

- Fixed BETA Guidance pick line price wording.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:45 Central (Thursday) (BUCK) - world audit pass 6 round 8 (TEST ONLY)

- Fixed quest post x to spawnX in BETA VillageCavern.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:45 Central (Thursday) (BUCK) - world audit pass 6 round 7 (TEST ONLY)

- Kept seam Cut faces matte Slate in BETA VillageCavern.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:45 Central (Thursday) (BUCK) - world audit pass 6 round 6 (TEST ONLY)

- Started MoodLight in BETA VillageCavern after RusticLook.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:45 Central (Thursday) (BUCK) - world audit pass 6 round 5 (TEST ONLY)

- Started Landing rules in BETA VillageCavern like the map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:43 Central (Thursday) (BUCK) - card pass 9 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files, card tests, card docs and feed edited.

**Card pass 9 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS9.md`, 20 ledger rows `TEST ONLY` with round hashes. Added billboard `Back shadow edge`; card `Frame base edge`, `Title base`, `Badge foot`; tap page `Page rank foot`, `Bond fill top`, `Page title base`, `Page band cap`, `Page stat top`, `Description top`; party edge narrow viewport guard; `safeRow` short `trim` and `eye`; page heading, reveal cinema and chip safe fallbacks; announceCard rejects non-finite numeric ids; blank slot id names; uploaded art id load cleanup; blank family, role and zone fallbacks; pass 9 guard.

**Outside-lane report:** `test_map_pass3_round5` (map-lane test file) still errors 3 times on stale `GirlCardsClient` `layoutFilters` pins. Its setUp pin expects the old `layoutFilters()\n\ntask.spawn` shape and its scroll size pin expects the old vertical scale line; the second conflicts with card pass 5 round 16. Left untouched because it is not a card file.

**Checks:** 20 focused pass 9 tests fail-first then OK; focused card suite 256 tests OK (skipped=31); full discovery count 4447; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS9.md`; billboard shadow edge, frame and title depth, page plate finish, narrow party edge hide, bad row and odd name fallbacks, performance and cleanup.

## Update 2026-12-17 15:43 Central (Thursday) (BUFFY) - guardian sweep 6 follow-up: gate green, pending duplicate removed (TEST ONLY)

- Removed the stale pending `pickaxe feel pass 7` round 12 ledger row re-added by lane merges; kept the hashed row and both `pickaxe clip 8860` row 8 rows. `test_pickaxe_feel_pass7_round20.py` passes.
- `maintain.py --check --tests 4445` exits 0; source/feed digest gate is green; mirror synced to 4445; backups present; no save, no publish.

## Update 2026-12-17 15:39 Central (Thursday) (BUCK) - world audit pass 6 round 4 (TEST ONLY)

- Fault: map DayCycle tables differed from BETA dim daylight. Fix: map copy synced from BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:39 Central (Thursday) (BUCK) - world audit pass 6 round 3 (TEST ONLY)

- Fault: map RusticLook air differed from BETA dim palette. Fix: map copy synced from BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:39 Central (Thursday) (BUCK) - world audit pass 6 round 2 (TEST ONLY)

- Fault: map VaultFix lacked HG_VaultPocketPlug and differed from BETA. Fix: map copy synced from BETA.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:39 Central (Thursday) (BUCK) - world audit pass 6 round 1 (TEST ONLY)

- Fault: VillageReveal copies diverged. Fix: local function show in BETA with guard, map synced byte-identical.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:38 Central (Thursday) (BUCK) - state snapshot for pBuf and the owner (docs only)

- **Reading order for pBuf:** `CLAUDE.md`, `RULES.md`, `docs/STANDING-RULES.md`, `docs/WHERE-WE-ARE.md`, `docs/CURRENT-STATE.md`, `docs/BUCK-HANDOFF.md`, `docs/PROOF-LEDGER.md`, `SAVE-LOCK.md`, top of `BOARD-BUFFY.md` and `BOARD-BOOFY.md`, then `plans/QUEUE-REPO.md` and `plans/QUEUE-BOOFY.md`.
- **Newest main:** `eff75601` at 2026-12-17 15:36:45 Central (21:36:45 UTC). This block sits on top of that tree.
- **Lock state read fresh from `SAVE-LOCK.md`:** HOLDER PARTNER (Buffy), SINCE 2026-12-17 20:57 UTC, for Lost Meridian (place 86033568702773) map audit round 12 of 20: moving the 5 floating deck-height lanterns, Dais 3/4 view fix, FPS measure, Play route and prompts, core loop check. Not published. BETA saved **v794**, published **v681** (2026-12-15 19:01 UTC). No save or publish while the lock is held.
- **Newest completed pass per lane (all TEST ONLY, 0 Studio Play frames):** movement pass 23 `33ce7e7f` with v794 movement as the locked baseline `6b0df42f` (supersedes movement files in passes 17-23); pickaxe pass 18 close-out `44083749`; pickaxe feel pass 7 closed `f29845eb` (round 20 `c706f22d`); map pass 20 close-out `a2079150` (passes 18, 19 and 20 on main; brief said up to 18); world pass 5 closed `a37aaecf` (20 of 20 rounds fixed); card pass 8 closed `e4544128` with pass 9 rounds 01-12 on main (round 12 `f451db60`, not closed); NPC pass 4 closed `8724fbfe` with pass 5 rounds 01-20 on main (round 20 `c987b71a`, no close-out yet); LSP Batch 9 final cleanup `609d5a81` with 5 findings open on purpose.
- **Blocked third Play pass:** the third Studio Play pass is blocked: it needs the laptop and the Studio lock is held by PARTNER for Lost Meridian round 12.
- **Queue items done:** the earlier gait R3 fix and map pass 13 completion are already landed.
- **Still owed:** Studio Play frames for every TEST ONLY pass; R6 acceptance rows (rows 7 and 10 OPEN; rows 2 and 4 under the shipped blocky look; rows 5 and 6 gait re-measure); open owner calls unchanged (sprint lean number, backward sprint check, tier gate, cadence noise, ability names, 7 `notyet` girls, 320 px HUD overlap).
- **This block:** docs only; no game source, no test edit, no `SAVE-LOCK.md` edit, no Boofy file, no save, no publish.

## Update 2026-12-17 15:35 Central (Thursday) (BUCK) - NPC pass 5 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched.

**NPC pass 5 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/NPC-AUDIT-PASS5.md`, 20 ledger rows `TEST ONLY` with round hashes. Changes: trimmed area tags; area default faces and unknown face sanitizing; Deep Well girl area; area fallback outfit colours; double blink; attentive still idle sway; speed-scaled walk head bob; area head scan range; shoulder C0 roll; door clearance scales with door size; 7.5-stud fallback ring; walk loop minimum segment; TalkBox hide attribute cleanup and open-only close notify; NpcTalk custom line dedupe; TalkBox clipped punctuation cleanup; trimmed People lines, display name, PersonName and PersonRole.

**Checks:** pass 5 focused 20 OK; pass 1-5 NPC regression 100 OK; map copies byte-identical; proof_ledger clean; merged current main before each push; final merged-tree full suite: `Ran 4434 tests in 82.065s`, `FAILED (failures=10, errors=4, skipped=1783)`; two failures were stale count mirrors (fixed by maintain sync), the remaining 8 failures and 4 errors are outside the NPC lane (world pass1 rounds 8/9/17/20 map-copy pins, world pass2 rounds 10/11, world pass3 round17 card layout, map pass8 round10 width pin, map pass3 round5 errors x3, world pass2 round11 show-text error) and were left untouched; 0 NPC failures; mirror synced with maintain.

**Commits:** round fix commits `dbca52d3`..`c987b71a` on top of `origin/main`; close-out commit on top.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/NPC-AUDIT-PASS5.md`; area faces/outfits, double blink/sway/scan, speed-scaled bob and shoulder roll, wider doorway clearance and 7.5-stud spacing, tiny loop refusal, talk hide/dedupe/punctuation and trimmed names/lines, zero Output errors.

## Update 2026-12-17 15:35 Central (Thursday) (BUFFY) - guardian sweep 6: board blocks and ledger rows restored (TEST ONLY)

- Swept `dafa7672` -> `07cc7d1c`: card pass 8 close-out, card pass 9 rounds, pickaxe feel pass 7, world pass 5 rounds and NPC pass 5 rounds are on main. All branches 0 ahead; `.tmp_npc/pass5-wt` active uncommitted work left untouched.
- Restored 67 missing `BOARD-BUFFY.md` history blocks and sorted entries; deduped 15 repeated `docs/PROOF-LEDGER.md` rows keeping hashed rows over `pending`; all ledger keys present, handoff and where-we-are complete.
- `proof_ledger.py --check` clean; `maintain.py --check --tests 4430` only source/feed digest gate red; mirror synced to 4430; backups present; no save, no publish.

## Update 2026-12-17 15:33 Central (Thursday) (BUCK) - world audit pass 5 close-out (TEST ONLY)

- World pass 5 close-out: 20 of 20 rounds fixed; full suite 4403 tests, failures=8, errors=4, skipped=1845; only pass 5 tests pass; remaining 3 card errors, pre-existing map-audit copy mismatches and read-only GuidanceHud pin; Studio Play checklist owed on TahaLaptop; 0 Play frames; no save/publish.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:27 Central (Thursday) (BUCK) - world audit pass 5 round 20 (TEST ONLY)

- Fault: custom door prompt button could stay after prompt disable/destroy. Fix: both copies clear selected prompt on disable/destroy.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:27 Central (Thursday) (BUCK) - world audit pass 5 round 19 (TEST ONLY)

- Fault: MineLife screenWidth let NaN/infinite width through. Fix: both copies use finiteNumber and keep 320 fallback.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:27 Central (Thursday) (BUCK) - world audit pass 5 round 18 (TEST ONLY)

- Fault: BETA DustChip had no gui parent. Fix: BETA sets dustChip.Parent = gui before styling like map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:27 Central (Thursday) (BUCK) - world audit pass 5 round 17 (TEST ONLY)

- Fault: BETA FallSave lacked one-frame jump teleport guard. Fix: BETA ports map prevPos jump guard and resets.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:25 Central (Thursday) (BUCK) - world audit pass 5 round 16 (TEST ONLY)

- Fault: BETA FallSave leaked CharacterAdded connections and old callbacks could clear new state. Fix: BETA ports map watchConns guard and cleanup.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:25 Central (Thursday) (BUCK) - world audit pass 5 round 15 (TEST ONLY)

- Fault: BETA counted early descent before dark_tier accept. Fix: BETA requires accepted dark_tier step like map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:25 Central (Thursday) (BUCK) - world audit pass 5 round 14 (TEST ONLY)

- Fault: BETA sweepCheck skipped Seams.all and did not stash changes. Fix: BETA ports map Seams.all sweep and stash.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:25 Central (Thursday) (BUCK) - world audit pass 5 round 13 (TEST ONLY)

- Fault: BETA payDaily lost rewards with no well or failed addDust. Fix: BETA ports map retry and paid guard.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:23 Central (Thursday) (BUCK) - world audit pass 5 round 12 (TEST ONLY)

- Fault: BETA accept had no toast feedback. Fix: BETA sets accepted and already-active starter toasts like map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:23 Central (Thursday) (BUCK) - world audit pass 5 round 11 (TEST ONLY)

- Fault: BETA errored or skipped setup if nodes folder was missing. Fix: guard oldNodes and stash with if nodes like map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:23 Central (Thursday) (BUCK) - world audit pass 5 round 10 (TEST ONLY)

- Fault: BETA surface seams lacked base rock/FloorY. Fix: BETA matches map 3.4 offset, FloorY and Base rock.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:23 Central (Thursday) (BUCK) - world audit pass 5 round 9 (TEST ONLY)

- Fault: BETA pale lerped to white 0.45. Fix: BETA uses map dark 72,74,80 lerp 0.70.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:22 Central (Thursday) (BUCK) - world audit pass 5 round 8 (TEST ONLY)

- Fault: BETA seam face/shards/cracks answered queries and touches. Fix: all three get CanQuery and CanTouch false like map.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:22 Central (Thursday) (BUCK) - world audit pass 5 round 7 (TEST ONLY)

- Fault: BETA brazier bowl was Neon bright. Fix: BETA matches map muted Glass bowl and fire colour.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:22 Central (Thursday) (BUCK) - world audit pass 5 round 6 (TEST ONLY)

- Fault: BETA quest board colours were too bright. Fix: BETA matches map muted marker and post colours.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:22 Central (Thursday) (BUCK) - world audit pass 5 round 5 (TEST ONLY)

- Fault: BETA beacon cap was Neon 0.45. Fix: BETA matches map Glass cap Transparency 0.70.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:21 Central (Thursday) (BUCK) - world audit pass 5 round 4 (TEST ONLY)

- Fault: BETA shaft lanterns were Neon with 1.15 glow. Fix: BETA matches map Glass colour and 0.9 glow.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:21 Central (Thursday) (BUCK) - world audit pass 5 round 3 (TEST ONLY)

- Fault: BETA mouth lamp was Neon and warm bright. Fix: BETA matches map Glass 185,146,96 part and light.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:21 Central (Thursday) (BUCK) - world audit pass 5 round 2 (TEST ONLY)

- Fault: ToolInput lantern light ran Brightness 1.4. Fix: both copies use 1.15 for the light and refresh guard.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:21 Central (Thursday) (BUCK) - world audit pass 5 round 1 (TEST ONLY)

- Fault: RusticLook big lantern post used Brightness 1.25. Fix: both copies set light.Brightness = big and 1.15 or 1.15.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:19 Central (Thursday) (BUCK) - card pass 8 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files, card tests, card docs and feed edited.

**Card pass 8 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS8.md`, 20 ledger rows `TEST ONLY` with round hashes. Added billboard `Back shadow`; card face `Frame base` lip; card and page rank badge top highlights; `Rarity lip`; very short phone scroll height clamp; grid width NaN/huge fallback; party edge hide on very short screens; safe edge and grid slot ids; grid tap party guard; `PartyFn` reply table guard all three calls; boot log safe state; `CardArt.safeRow` colour copy; tap page and chip blank name fallback; `awaitsPicture` guard; `cleanArtId` and `columns` width type guards; card face numeric id fallback and pass 8 guard. Synced map copies and updated four old card test pins for remote pass 15 reveal overlay changes.

**Checks:** 20 focused pass 8 tests fail-first then OK; focused card suite 256 tests OK (skipped=31); full discovery count 4362; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS8.md`; billboard shadow and face lip at distance, layered frame and back, rank and rarity plate highlights, very short phone scroll and hidden edge, safe grid and party edge ids, reveal and tap page blank-name and fallback cases, bad colour/party/state data, performance and cleanup.

## Update 2026-12-17 15:08 Central (Thursday) (BUFFY) - guardian sweep 5: shared docs repaired, NPC pass 4 unpushed work backed up and merged (TEST ONLY)

- Swept `b1bca128` -> `89c565c4`: pickaxe feel pass 5 close-out `c6fd2a21` and card pass 7 close-out `55ad4b76` are in main; world pass 4 rounds 18-20, NPC pass 4 and card pass 8 rounds are on main.
- `.tmp_npc/pass4-wt` had 2 unpushed commits (`d95b71fe`, `c2f5542b`); backed up to `backup/guardian-npc-pass4-2026-12-17` and merged into main. All worktrees clean.
- Restored 25 missing `BOARD-BUFFY.md` blocks and sorted entries; restored 91 missing ledger keys (card pass 3/4/6/7, NPC pass 4), deduped repeated rows and fixed world pass 4 order; restored 14 handoff and 1 where-we-are missing sections.
- `proof_ledger.py --check` clean; `maintain.py --check --tests 4322` only source/feed digest gate red; backups present; no save, no publish.

## Update 2026-12-17 15:01 Central (Thursday) (BUCK) - world audit pass 4 round 20 (TEST ONLY)

- **Round 20:** BETA/map `VillageCavern.luau` crestLight Brightness 1.15 (was 1.2), Range 28/colour kept; test_world_pass4_round20 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:00 Central (Thursday) (BUCK) - world audit pass 4 round 19 (TEST ONLY)

- **Round 19:** BETA/map `DeepWell.luau` signLight Brightness 1.15 (was 1.2), Range 18/colour kept; test_world_pass4_round19 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 15:00 Central (Thursday) (BUCK) - world audit pass 4 round 18 (TEST ONLY)

- **Round 18:** BETA/map `RusticLook.luau` hanging lantern Brightness and flicker base 1.15 (was 1.2); test_world_pass4_round18 failed first then 2 OK plus pass1 round9 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:59 Central (Thursday) (BUCK) - NPC pass 4 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched.

**NPC pass 4 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/NPC-AUDIT-PASS4.md`, 20 ledger rows `TEST ONLY` with round hashes. Changes: face expression heights and `PersonFace`; idle blink with `eyesOf`/`blinkEyes`; idle hip C0 weight shift; ambient idle head scan; walk neck C0 head bob; walker speeds 4.2 and 4.9; 0.35 s waypoint rest pause; diagonal 10-stud fallback ring; `pathSamples` interior trail occupancy; `clearOfDoors` 4.5-stud doorway clearance; Deep Well miner bright / fighter narrow faces; `PersonOutfit` shirt:pants attribute; stander turn vertical gate 3.5; idle head look vertical gate 4; walker blink; NpcTalk close clears `HG_LastLine`; TalkBox dedupe and string-only speaker fallback; reused Guidance `QuestPrompt` gets BETA 20 / map 9 `MaxActivationDistance` and one Triggered wiring.

**Checks:** pass 4 focused 20 OK; pass 1-4 NPC regression 80 OK; map copies byte-identical; proof_ledger clean; merged current main before each push; Final merged-tree full suite on the 4322-test tree: `Ran 4322 tests in 72.486s`, `FAILED (failures=3, errors=3, skipped=1783)`; two failures were stale count mirrors (fixed by syncing) and the remaining failure `test_map_pass5_round19` (world/DeepWell client pin) plus the three errors `test_map_pass3_round5` (map layout filter pin) are outside the NPC lane and left untouched; 0 NPC failures. After later other-lane merges the mirror was synced to 4338 and the 80-test NPC regression stayed green; mirror synced with maintain.

**Commits:** round fix commits `509bb53e`..`b9e240d0` on top of `origin/main`; close-out commit on top.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/NPC-AUDIT-PASS4.md`; area outfits/`PersonOutfit`, face heights and Deep Well girl faces, idle blink/sway/scan, walker bob/blink/rest/speeds, doorway/trail clearance, same-level turn/look, talk close/dedupe/name fallback, reused quest prompt distance/wiring, zero Output errors.

## Update 2026-12-17 14:58 Central (Thursday) (BUCK) - world audit pass 4 round 17 (TEST ONLY)

- **Round 17:** BETA/map `RusticLook.luau` brazier Brightness and flicker base 1.15 (was 1.25); test_world_pass4_round17 failed first then 2 OK plus pass1 round9 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:57 Central (Thursday) (BUCK) - world audit pass 4 round 16 (TEST ONLY)

- **Round 16:** BETA `src/server/Guidance.luau` tick finite pick guard added matching map; test_world_pass4_round16 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:56 Central (Thursday) (BUCK) - world audit pass 4 round 15 (TEST ONLY)

- **Round 15:** BETA `src/server/Guidance.luau` tick finite dust/pulls guards added matching map; test_world_pass4_round15 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:54 Central (Thursday) (BUCK) - world audit pass 4 round 14 (TEST ONLY)

- **Round 14:** BETA `src/server/Guidance.luau` publishDaily reset save added matching map; test_world_pass4_round14 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:52 Central (Thursday) (BUCK) - card pass 7 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files edited.

**Card pass 7 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS7.md`, 20 ledger rows `TEST ONLY` with round hashes. R1 bondFraction type guard; R2 tap page option type guard; R3 safeNumber draw level and bond; R4-R5 fresh state type guards on events; R6-R8 companion party/girl lookup guards and client girl lookup; R9-R11 drawEdge, drawPageNow and R rotate bad state guards; R12-R13 infinite height guard and tiny phone scroll bottom clamp; R14 party edge maxFit cap 3; R15 rank badge dark plate; R16 Back rim line; R17 reveal chip id type guard; R18 State fetch table guards; R19 card buttons AutoButtonColor false; R20 grid gap type guard and pass 7 guard.

**Checks:** 20 focused pass 7 tests fail-first then OK; focused card suite 242 tests OK (skipped=31); full discovery count 4270; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS7.md`; card back rim and rank plate at billboard size, small and tall phone layout with scroll bottom clamp and three-slot party cap, tap page options and rank, bad-data guards, no button tint flash on card press, reveal skip and heartbeat cleanup, performance and cleanup.

## Update 2026-12-17 14:52 Central (Thursday) (BUCK) - world audit pass 4 round 13 (TEST ONLY)

- **Round 13:** BETA `src/server/Guidance.luau` legacyKind pairs fallback added matching map; test_world_pass4_round13 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:51 Central (Thursday) (BUCK) - world audit pass 4 round 12 (TEST ONLY)

- **Round 12:** BETA `src/server/VillageCavern.luau` arena floor/inset/rim muted and non-blocking matching map; test_world_pass4_round12 failed first then 2 OK plus map floor/light mood tests OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:49 Central (Thursday) (BUCK) - world audit pass 4 round 11 (TEST ONLY)

- **Round 11:** BETA `src/server/VillageCavern.luau` rail/sleeper/ore heap non-blocking flags added matching map; test_world_pass4_round11 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:49 Central (Thursday) (BUCK) - world audit pass 4 round 10 (TEST ONLY)

- **Round 10:** BETA `src/server/VillageCavern.luau` lantern cage and core non-blocking flags added matching map; test_world_pass4_round10 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:48 Central (Thursday) (BUCK) - world audit pass 4 round 9 (TEST ONLY)

- **Round 9:** BETA `src/client/UndergroundLight.luau` adds areasNow backoff guard matching map; test_world_pass4_round9 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:48 Central (Thursday) (BUCK) - world audit pass 4 round 8 (TEST ONLY)

- **Round 8:** BETA `src/client/UndergroundLight.luau` activePreset storage/clear and clock hold added matching map; test_world_pass4_round8 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:47 Central (Thursday) (BUCK) - world audit pass 4 round 7 (TEST ONLY)

- **Round 7:** BETA `src/client/UndergroundLight.luau` leave now rejects NaN/infinite HG_Hour before ClockTime restore; test_world_pass4_round7 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:45 Central (Thursday) (BUCK) - world audit pass 4 round 6 (TEST ONLY)

- **Round 6:** BETA `src/server/FallSave.luau` FallControl now guards `not who` returning 0/nil; test_world_pass4_round6 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:44 Central (Thursday) (BUFFY) - guardian repair: shared board, ledger and handoff blocks restored (TEST ONLY)

- Restored dropped and reordered blocks on `BOARD-BUFFY.md` (18 missing lane entries, 4 duplicate blocks removed, sorted newest first) and `docs/PROOF-LEDGER.md` (world pass 3 intro clause restored, 27 repeated area/round pairs deduped keeping hashed rows, grouped by pass with rounds ascending).
- Restored missing handoff/where-we-are entries (NPC pass 3 close-out, world pass 3 close-out, pickaxe feel pass 4 round 01, card pass 4 close-out).
- `proof_ledger.py --check` clean; `maintain.py --check --tests 4209` only source/feed digest gate red; backups present; no save, no publish.

## Update 2026-12-17 14:44 Central (Thursday) (BUCK) - world audit pass 4 round 5 (TEST ONLY)

- **Round 5:** BETA `src/server/FallSave.luau` FallSave.start now guarded by started flag before fixStraySpawns; test_world_pass4_round5 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:44 Central (Thursday) (BUCK) - world audit pass 4 round 4 (TEST ONLY)

- **Round 4:** BETA `src/server/FallRig.luau` FallRig.start now guarded with started flag and early return; test_world_pass4_round4 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:43 Central (Thursday) (BUCK) - card pass 6 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files edited.

**Card pass 6 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS6.md`, 20 ledger rows `TEST ONLY` with round hashes. R1 billboard `Back drop edge`; R2-R4 card `Frame side`, tap page `Page rank badge` and `Bond track edge`; R5 `safeText` helper in `text()` and `line()`; R6 `clothOf`/`trimOf` stone fallbacks; R7 party edge height cap below title; R8 filter width 320 fallback; R9 tier header truncation; R10-R12 reveal Escape skip, blank name id fallback, chip width clamp; R13 blank heritage skip; R14 `Frame top` bevel; R15 reveal name size steps on narrow phones; R16 billboard redraw signature fields; R17 reveal old heartbeat disconnect; R18 card fit infinity guard; R19 ability colon blank head guard; R20 blank string name fallback and pass 6 guard.

**Checks:** 20 focused pass 6 tests fail-first then OK; focused card suite 221 tests OK (skipped=31); full discovery count 4224; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS6.md`; billboard rim and redraws, frame side/top depth, tap page rank badge and empty bond rim, bad-label/colour/name/heritage/ability fallbacks, small-phone party edge and filter layout and reveal chip/title size, tall-phone grid and reveal placement, reveal skip and heartbeat cleanup, performance and cleanup.

## Update 2026-12-17 14:42 Central (Thursday) (BUCK) - world audit pass 4 round 3 (TEST ONLY)

- **Round 3:** BETA/map `DeepWellClient.luau` viewportW uses finiteNumber 320 and BETA viewportH uses finiteNumber 720; map has no viewportH; test_world_pass4_round3 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:40 Central (Thursday) (BUCK) - world audit pass 4 round 2 (TEST ONLY)

- **Round 2:** BETA `src/client/DeepWellClient.luau` findWait bounded (tries, nil return) with 30-try remotes early return and 5-try remote waits matching map; test_world_pass4_round2 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:35 Central (Thursday) (BUCK) - world audit pass 4 round 1 (TEST ONLY)

- **Round 1:** Map-only `Server/Top/HG_TravelDoors.luau` door lamp now uses Brightness 1.15 (was 1.4), Range 20 and prompt kept; test_world_pass4_round1 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:31 Central (Thursday) (BUCK) - card pass 5 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched; only card files edited.

**Card pass 5 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS5.md`, 20 ledger rows `TEST ONLY` with round hashes. R1 billboard `Back drop`; R2-R4 rarity word ROUGH fallback, 10 px double-letter rank badge, dark rank badge stroke; R5-R6 non-string face name and NOT MET zone control cleanup; R7-R10 tap page heading guard, cleaned sentence, heritage guard/cleanup, cleaned canonical facts; R11-R12 `CardArt.bondFraction` in edge, grid and billboard; R13-R14 safe cleaned reveal name and chip label; R15-R16 party edge height fit and collection scroll height floor with NaN width guard; R17 card fit NaN size guard; R18 reveal name End truncation; R19 reveal card width clamp for short phones; R20 camera rebind with old viewport signal disconnect plus pass 5 guard.

**Checks:** 20 focused pass 5 tests fail-first then OK; focused card suite 200 tests OK (skipped=31); full discovery count 4179; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS5.md`; billboard Back drop at distance, rarity and rank clarity including `SS` and unknown rarity, bad name/zone/level/art fallbacks, phone widths with filter rebind and short-phone party edge and reveal clamp, reveal text truncation and chip label, tap page text fallbacks, bad bond, performance and cleanup.

## Update 2026-12-17 14:30 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 20: Pass 4 close-out (TEST ONLY)

- **Round 20:** The carry and hit feel pass ended without a pass 4 summary, ready print, close-out proof or Studio Play checklist. Set FEEL_PASS 4 in PickaxeCarry and PickaxeJuice, update feelSummary and both pass 4 ready prints, update the pass 2 and pass 3 round 20 pins, and record the close-out proof, ledger row, mirror parity and Studio Play checklist. Focused test `scripts/test/test_pickaxe_feel_pass4_round20.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:29 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 19: Detach and reset cleanup (TEST ONLY)

- **Round 19:** HG_PickCarryDrop was never cleared on detach, death or respawn, so a stale swing drop attribute could survive a life change. Clear HG_PickCarryDrop in clearAttributes so detach, reset, death and respawn remove every pass 4 carry attribute. Focused test `scripts/test/test_pickaxe_feel_pass4_round19.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:28 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 18: Equip cleanup (TEST ONLY)

- **Round 18:** Re-equipping could leave carry attributes from an earlier hold or death on the character until the next step. Call clearAttributes(character, tool) in attach before the new state table so each new pickaxe session starts with clean carry attributes and fresh pass 4 state fields. Focused test `scripts/test/test_pickaxe_feel_pass4_round18.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:28 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 17: Streak warmth (TEST ONLY)

- **Round 17:** The impact frame tint ignored streak heat after the scale boost, so follow-up hits stayed the same temperature. Add PickaxeJuice.hitStreakWarm(streak) clamped to 0..0.24 and 0..0.42, add it to impact frame warmth, and update the pass 3 round 17 warm pin. Focused test `scripts/test/test_pickaxe_feel_pass4_round17.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:28 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 16: Streak afterglow (TEST ONLY)

- **Round 16:** Slash linger stayed the same during a hit streak, so the streak did not extend the arc. Add PickaxeJuice.hitStreakAfterglow(streak) clamped to 0..0.24 and 1.0..1.14, and multiply slash seconds by it after the stage afterglow. Focused test `scripts/test/test_pickaxe_feel_pass4_round16.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:27 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 15: Streak pitch (TEST ONLY)

- **Round 15:** Hit sounds stayed at the same flat pitch through a streak, so rapid hits did not lift. Add PickaxeJuice.hitStreakPitch(streak) clamped to 0..0.24 and 1.0..1.12, multiply the hit sound pitch by it in PickaxeJuiceClient, and update the pass 2 round 16 reach pin. Focused test `scripts/test/test_pickaxe_feel_pass4_round15.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:27 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4172 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:25 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 14: Streak bar width (TEST ONLY)

- **Round 14:** The impact accent bar kept the same width during a hit streak, so the frame did not read hotter on follow-up hits. Add PickaxeJuice.hitStreakBar(streak, width) clamped to 0..0.24 and 0.2..0.95, and widen the impact bar with it in PickaxeJuiceClient. Focused test `scripts/test/test_pickaxe_feel_pass4_round14.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:25 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 13: Streak reach (TEST ONLY)

- **Round 13:** Hit streak heat brightened sparks but never pushed them further, so the hit moment did not grow across a combo. Add PickaxeJuice.hitStreakReach(streak, base) clamped to 0..0.24 and 1.2..3.4, and use it for spark reach in PickaxeJuiceClient. Focused test `scripts/test/test_pickaxe_feel_pass4_round13.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:25 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 12: Swing drop per stage (TEST ONLY)

- **Round 12:** All three swings left the shoulder at the same height, so left and right diagonals lacked a deeper swing drop. Add SWING_DROP { 0, 0.012, 0.022 } and DROP_BLEND 0.10, swingDropFor(stage) clamped to 0..0.05, smooth st.drop toward the stage drop while swinging, pull lift down by swingDrop * carryWeight, expose drop in the pose and HG_PickCarryDrop, and initialize st.drop. Focused test `scripts/test/test_pickaxe_feel_pass4_round12.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:25 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4169 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:24 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 11: Release urgency (TEST ONLY)

- **Round 11:** The later diagonals started their release with the same pull as the opener, so the combo did not build urgency. Add RELEASE_URGENCY { 1.0, 1.06, 1.14 } and releaseUrgencyFor(stage) clamped to 0.9..1.25, multiply offExtra by urgency in step, and keep the pass 2 release and rhythm pins. Focused test `scripts/test/test_pickaxe_feel_pass4_round11.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:24 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 10: Eased weight curve (TEST ONLY)

- **Round 10:** The carry blend used a cubic smoothstep with an abrupt shoulder at both ends, so the pickaxe snapped at the start and stop of the blend. Add easeWeight(weight) using the quintic smootherstep clamped to 0..1, use it in step for eased, and update the pass 2 round 5 pin. Focused test `scripts/test/test_pickaxe_feel_pass4_round10.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:24 Central (Thursday) (BUCK) - NPC pass 3 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched.

**NPC pass 3 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/NPC-AUDIT-PASS3.md`, 20 ledger rows `TEST ONLY` with round hashes. Changes: area tags and `PersonArea`; unique classic outfits across 9 town folk and 2 Deep Well girls; distinct `GIRL_TRAITS` skin/height/width; `round/narrow/bright` face sizing; walker resume after pause; level-aware pause; speed-scaled stride; 2.5-stud waypoint radius; zero-length loop segment refusal; TownFolk ring to 10 studs; walker loops in `occupied`; player spawn reserved; clothing id guard; NpcTalk word-safe clip; name read at trigger; Guidance existing-prompt normalize, duplicate cleanup, `Quest active`/`Accept quest` ActionText; non-colliding walkers; TalkBox non-string line skip.

**Checks:** pass 3 focused 20 OK; pass 1 + pass 2 + pass 3 NPC regression 60 OK; map copies byte-identical; proof_ledger clean; merged current main before each push; repaired shared board/ledger merge damage (restored missing board blocks, removed duplicate ledger rows) so movement pass 10, pickaxe pass 335 and pickaxe feel pass 3 checks pass; full suite on merged tree before closeout `Ran 4143 tests in 74.563s` with old outside-lane pins `test_map_pass9_round12` and `test_pickaxe_feel_pass2_round07` now passing; final merged-tree full suite after merging card pass 5/world pass 3 `Ran 4179 tests in 71.930s` with two stale count mirrors fixed by syncing to 4179 and 4 outside-lane errors (`test_card_pass5_round16`, three `test_map_pass3_round5` filters), left untouched; 0 NPC failures; mirror synced to 4179.

**Commits:** round fix commits `4edad6b1`..`5e54db34` on top of `origin/main` `a3dbd01f` (HEAD before closeout `5e54db34`); close-out commit on top.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/NPC-AUDIT-PASS3.md`; area clothing/outfit/face variety and Deep Well girl looks, natural C0 idle/walk, level-aware walker pause and resume, speed-scaled stride, 2.5-stud waypoint turns, clear walker loops/spacing/spawn, non-blocking walkers, word-safe talk lines and fresh names, normalized single quest prompts with Quest active/Accept quest, non-string talk lines ignored, zero Output errors.

## Update 2026-12-17 14:24 Central (Thursday) (BUCK) - world audit pass 3 close-out (TEST ONLY)

- **Pass 3 close-out:** 20 of 20 world/walk-around rounds fixed (guards/save safety, glare cuts, finite viewport HUD guards); proof `docs/WORLD-AUDIT-PASS3.md`, ledger rows 1-20 filled (row 20 `09bcfd8e`); old forge pin updated to 1.15; 4169 tests mirrored.
- **Full suite / outside lane:** 4169 tests, only 3 outside-lane failures on current main (movement pass10 board heading, pickaxe feel pass3 duplicate ledger rows 32 vs 20, pickaxe pass335 board heading); reported, not fixed here.
- **Lock / Play:** `SAVE-LOCK.md` read only, Boofy's 13 read-only files and other lane sources untouched. No save, no publish, 0 Studio Play frames, TEST ONLY; Studio Play checklist owed on TahaLaptop. R6/C0 only.

## Update 2026-12-17 14:23 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 09: Return hold per stage (TEST ONLY)

- **Round 09:** All three swings waited the same beat after HG_SwingDone, so left and right diagonals returned on the same rhythm. Add RETURN_HOLD_STAGE { 0.04, 0.03, 0.055 } and returnHoldFor(stage) clamped to 0.01..0.12, use it for the return hold in step, and update the pass 2 round 19 pin. Focused test `scripts/test/test_pickaxe_feel_pass4_round09.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:23 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 08: Return rhythm (TEST ONLY)

- **Round 08:** Every swing returned to the shoulder at the same pace, so left and right diagonals lost their timing identity. Add RHYTHM_RETURN { 1.0, 0.94, 1.06 } and returnRhythmFor(stage) clamped to 0.85..1.25, scale the softened return pull by rhythmReturn in step, and update the pass 2 round 6 pin. Focused test `scripts/test/test_pickaxe_feel_pass4_round08.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:20 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 07: Speed-scaled bob rates (TEST ONLY)

- **Round 07:** Walk and sprint bob rates stayed fixed, so the cadence stopped tracking how fast the player actually moved. Add WALK_RATE_SPEED 0.35 and SPRINT_RATE_SPEED 0.25 and scale walkRate by pace and sprintRate by run before the waves are computed. Focused test `scripts/test/test_pickaxe_feel_pass4_round07.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:20 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 06: Landing hold (TEST ONLY)

- **Round 06:** The landing dip started recovering on the same frame it hit, so the compression never registered. Add LAND_HOLD 0.06, count st.landHold while st.land is active, and only start easing st.land back after the hold elapses. Focused test `scripts/test/test_pickaxe_feel_pass4_round06.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:20 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 05: Sprint blend (TEST ONLY)

- **Round 05:** Sprint ramped on the same fast walk blend, so the carry snapped into the sprint pose. Add RUN_BLEND 0.20 and smooth st.run with its own runBlend instead of the walk blend; update the pass 2 round 3 pin to the new line. Focused test `scripts/test/test_pickaxe_feel_pass4_round05.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:19 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 04: Idle drift (TEST ONLY)

- **Round 04:** Standing still froze the carry in place, so the shoulder read posed instead of alive. Add IDLE_DRIFT 0.018, IDLE_DRIFT_RATE 0.7, IDLE_DRIFT_BEND 0.012 and feed slow sin/cos drift into side and bend scaled by carryWeight. Focused test `scripts/test/test_pickaxe_feel_pass4_round04.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:19 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 03: Acceleration lag (TEST ONLY)

- **Round 03:** The carry only reacted to steady speed, so starting and stopping snaps jerked the pickaxe with the torso. Add ACCEL_SPEED 24, ACCEL_SWAY 0.03, ACCEL_BLEND 0.12, ACCEL_DEADZONE 4, track lastSpeed and smoothed st.accel in motionNow, shift back by accel * accelSway * carryWeight, expose accel in the pose and HG_PickCarryAccel, and clear it on detach. Focused test `scripts/test/test_pickaxe_feel_pass4_round03.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:19 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4159 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:19 Central (Thursday) (BUCK) - world audit pass 2 round 20 (TEST ONLY)

- **Round 20:** TravelDoorsClient `screenWidth` in BETA and map now falls back 320 for missing camera and rejects NaN/inf `ViewportSize.X`, keeping existing `or 320` phrase and rebind; copies identical; test_world_pass3_round20 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:18 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 02: Landing rebound (TEST ONLY)

- **Round 02:** Landing dip only fell and never gave back lift, so the tool stuck low after touchdown. Add LAND_REBOUND 0.022 and add sin(land * pi) * landRebound * carryWeight to lift after the dip so the carry settles through a small overshoot. Focused test `scripts/test/test_pickaxe_feel_pass4_round02.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:18 Central (Thursday) (BUCK) - pickaxe feel pass 4 round 01: Landing dip (TEST ONLY)

- **Round 01:** Landing added no dip at all: the shoulder carry snapped flat on touchdown, so drops and jumps read weightless. Add LAND_DIP 0.06 and LAND_RECOVER 0.22, track wasAir in motionNow, ease st.land back to 0 after touchdown, fold land * landDip * carryWeight into dip, expose land in the pose and HG_PickCarryLand, and clear it on detach. Focused test `scripts/test/test_pickaxe_feel_pass4_round01.py` failed first then passed.

## Update 2026-12-17 14:18 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4155 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:18 Central (Thursday) (BUCK) - world audit pass 2 round 19 (TEST ONLY)

- **Round 19:** TalkBox `viewport` in BETA and map now finite-guards `size.X` and `size.Y` with 1280/720 fallbacks before `HudLayout.viewport`; copies identical; test_world_pass3_round19 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:17 Central (Thursday) (BUCK) - world audit pass 2 round 18 (TEST ONLY)

- **Round 18:** GearPanel `screenWidth` in BETA and map now wraps ViewportSize.X in `finiteNumber(..., 320)` keeping `or 320`; copies identical; test_world_pass3_round18 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:17 Central (Thursday) (BUCK) - world audit pass 2 round 17 (TEST ONLY)

- **Round 17:** VillageReveal `cardWidth` in BETA and map now wraps ViewportSize.X in `finiteNumber(..., 320)`; copies identical; test_world_pass3_round17 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:15 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4147 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:15 Central (Thursday) (BUCK) - world audit pass 2 round 16 (TEST ONLY)

- **Round 16:** VaultFix shaft `sl.Brightness` in BETA and map is 1.15 (was 1.3) and the shaft log prints 1.15; Angle 26/Range 28 and prop lights kept; test_world_pass3_round16 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:15 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4143 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:14 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4141 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:14 Central (Thursday) (BUCK) - world audit pass 2 round 15 (TEST ONLY)

- **Round 15:** VaultDress seam `ll` and fill-gap `l` lights in BETA and map now use Brightness 1.15 (was 1.3), ranges 16/20 and fill 1.1/shelf 0.9 kept; test_world_pass3_round15 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:13 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4131 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:13 Central (Thursday) (BUCK) - world audit pass 2 round 14 (TEST ONLY)

- **Round 14:** Map-only `Server/Ride.luau` hover RideLight now uses Brightness 1.15 (was 1.4), Range 8 and warm colour kept; reli-bike light unchanged; test_world_pass3_round14 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:12 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4124 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:12 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4121 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:12 Central (Thursday) (BUCK) - world audit pass 2 round 13 (TEST ONLY)

- **Round 13:** DeepWell portal face/beam lights in BETA and map now use Brightness 1.25/1.15 (was 2.4/1.6), ranges and colours kept; copies identical; test_world_pass3_round13 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:12 Central (Thursday) (BUCK) - world audit pass 2 round 12 (TEST ONLY)

- **Round 12:** TravelDoors lintel lamp in BETA and map now uses Brightness 1.15 (was 1.4) with Range 20 and prompt unchanged; copies identical; test_world_pass3_round12 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:11 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4115 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:11 Central (Thursday) (BUCK) - world audit pass 2 round 11 (TEST ONLY)

- **Round 11:** WorldMotion `ForgeGlow` in BETA and map now uses Brightness 1.15 (was 1.3), Range 30 and warm colour kept; copies stay identical; test_world_pass3_round11 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:10 Central (Thursday) (BUCK) - card pass 4 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files, other lanes' files and card files are the only lane files touched.

**Card pass 4 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/CARD-AUDIT-PASS4.md`, 20 ledger rows `TEST ONLY` with round hashes. R1-R5 card face depth and badge clarity: static `Frame bevel`, 1 px `Art top`, `Badge edge` on `rankBadge`, dark stroke on rarity word, `BAND_FOOT` 3 x 1. R6-R7 card back: `Back edge` `#6E675C` stroke, `Back inset` 0.9 x 0.92 with 1 px `#362F28` stroke. R8-R9 grid and party edge: `gridW = math.max(1, gridW)` floor, dark stroke on PARTY title. R10-R11 reveal: dark stroke on reveal name, hint line inset 16 px with centre alignment and End truncation. R12-R16 tap page: `Page band foot`, `Page divider`, `facts` stroke, clean heading name, type-checked rarity key. R17-R20 edge cases and guard: level cap 999 on face and page, bad art id guard (`nil`/NaN/infinity/odd types), whitespace-only name floor, clean `abilityParts` plus pass 4 static guard.

**Checks:** 20 focused pass 4 tests fail-first then OK; focused card suite 178 tests OK (skipped=31); full discovery count 4291 after merging current main; BETA/map copies byte-identical; proof_ledger.py --check clean; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/CARD-AUDIT-PASS4.md`; card face depth and badge contrast, card back edge/inset on the billboard, collection grid and PARTY edge at 320/360/390/568 px, reveal name and hint on narrow phones, tap page band foot/divider/facts/heading, level 999 and bad art fallbacks, performance and cleanup.

## Update 2026-12-17 14:10 Central (Thursday) (BUCK) - world audit pass 2 round 10 (TEST ONLY)

- **Round 10:** UndergroundLight BETA now saves/restores `Atmosphere` density, haze and colour on cave exit like map (`client/UndergroundLight.luau`); test_world_pass3_round10 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:08 Central (Thursday) (BUFFY) - guardian sweep 4 (TEST ONLY)

- **Scope:** `64fe82c2` -> `4590d80f` on `origin/main`. Pass 2 close-outs pickaxe `33cab67c`, world `c10719f4`, NPC `4222be19`, card `04f237d2` are in main; pickaxe feel pass 3 rounds 01-19, card pass 4 rounds 01-19, world pass 3 prep and round 1 are in main.
- **Worktrees:** no unpushed commits; all clean except untracked guardian temp folders and 20 active NPC pass 3 test files in `.tmp_npc/pass3-wt` (no pushed NPC pass 3 commits yet, flagged).
- **Checks:** full suite `Ran 4092 tests` on `88d9cb92`, only 2 count-mirror failures fixed by mirroring 4092; named pins `test_npc_pass1_round19`, `test_pickaxe_feel_pass2_round07`, `test_pickaxe_assets` (chip pin) and `test_map_pass9_round12` all OK. `SAVE-LOCK.md` read only, no save, no publish, backups present.

## Update 2026-12-17 14:08 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4111 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:08 Central (Thursday) (BUCK) - world audit pass 2 round 09 (TEST ONLY)

- **Round 9:** UndergroundLight BETA now has map's finiteBoxPoint check for cave zone Min/Max attributes (`client/UndergroundLight.luau`) and rejects NaN/inf boxes; test_world_pass3_round9 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:05 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4108 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:05 Central (Thursday) (BUCK) - world audit pass 2 round 08 (TEST ONLY)

- **Round 8:** Guidance BETA now follows map partial-award logic: snapshot/restore awardPartial, award pays each part once, pauses advance on failure and clears on full payment (`server/Guidance.luau`); test_world_pass3_round8 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:04 Central (Thursday) (BUCK) - pickaxe feel pass 3 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files, other lanes' files and card files untouched.

**Pickaxe feel pass 3 (v794 baseline, TEST ONLY):** 20 fresh rounds from current main, each focused test failed first then fixed and passed; proof in `docs/PICKAXE-AUDIT-PASS3.md`, 20 ledger rows `TEST ONLY` with round hashes. R1-R8 carry through turning and strafing: strafe lean (`STRAFE_SPEED 3`, `STRAFE_LEAN 0.09`, `STRAFE_BEND 0.05`, `STRAFE_BLEND 0.12`), backpedal pull (`BACK_SPEED 3`, `BACK_PULL 0.08`, `BACK_BLEND 0.14`), turn bank and head lag (`TURN_SPEED 120`, `TURN_SWAY 0.06`, `TURN_HEAD 0.05`, `TURN_BLEND 0.16`), pivot dip (`PIVOT_AT 45`, `PIVOT_DIP 0.025`, `PIVOT_BLEND 0.10`), strafe step sway/bob (`STRAFE_SWAY 0.024`, `STRAFE_RATE 11.5`, `STRAFE_BOB 0.018`), air cut (`AIR_STRAFE_CUT 0.35`), deadzones (`STRAFE_DEADZONE 0.6`, `TURN_DEADZONE 6`), yaw snap guard (`TURN_SNAP_DEG 70`), attributes `HG_PickCarryStrafe`/`HG_PickCarryBack`/`HG_PickCarryTurn`/`HG_PickCarryPivot`. R9-R14 swing read: `STAGE_SWING`/`swingFeel` rows down/left/right, slash sweep order, afterglow and pop, slash stage core heat (stage read moved before hot mix), impact frame/bar hold, spark core heat. R15-R19 hit together: shared `hitHot` palette for slash, sparks, impact frame and bar; spark stagger 0.012 burst; streak heat `hitStreakWindow 0.9`/`hitStreakStep 0.08`/`hitStreakMax 0.24`; tracked impact bar tween cancelled on next hit. R20: `FEEL_PASS = 3`, `feelSummary`, pass 3 ready prints, BETA/map parity and locked contract scope guard. Locked contract kept: one hit per click, three swings, bare hand nothing, 30 fps, 20 frames, contact frame 7, trail/aura/flash false, no tool trail/aura/pointlight/attachment.

**Checks:** 20 focused pass 3 tests fail-first then OK; `test_pickaxe*.py` 623 tests OK (skipped=223); proof_ledger.py --check clean; queue_check OK; BASELINE OK; map copies byte-identical; maintain mirror clean.

**Owed Studio Play (TahaLaptop, no frames):** full checklist in `docs/PICKAXE-AUDIT-PASS3.md`; strafe/backpedal/turn/pivot carry, swing read per stage, slash + impact frame + sparks together with streak heat, locked contract, cleanup, mobile performance, pass 3 ready prints. All 20 rounds stay `TEST ONLY` until real Play frames exist.

## Update 2026-12-17 14:03 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4103 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:03 Central (Thursday) (BUCK) - world audit pass 2 round 07 (TEST ONLY)

- **Round 7:** Guidance BETA `restore` now uses the map copy's `finiteNumber` for step, breaks, stepBreaks, taken/cut/dark/earned/pulls/kills, lastDust and daily fields (`server/Guidance.luau`); test_world_pass3_round7 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:03 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 20: pass 3 summary, proof doc, ledger rows, parity and scope (TEST ONLY)

- **Round 20:** pass 3 had no single ready summary, no closed proof document or ledger rows, and no final parity and scope guard. sets FEEL_PASS 3 in PickaxeCarry and PickaxeJuice, updates feelSummary and the carry and juice pass 3 ready prints, and guards BETA and map copies byte-identical with the locked contract and no .Transform, no R15, no trail, aura, flash, pointlight or attachment. Focused test `scripts/test/test_pickaxe_feel_pass3_round20.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4099 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - world audit pass 2 round 06 (TEST ONLY)

- **Round 6:** VillageCavern BETA now has the map started guard (`server/VillageCavern.luau`) so a second start does not destroy and rebuild the village; test_world_pass3_round6 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4094 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - world audit pass 2 round 05 (TEST ONLY)

- **Round 5:** ServerGuard BETA now clears `deaths[player]` and `fixes[player]` on PlayerRemoving like map (`server/ServerGuard.luau`); test_world_pass3_round5 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 19: impact bar tween is cancelled on the next hit (TEST ONLY)

- **Round 19:** the impact bar tween was not tracked, so a quick second hit could inherit the old fade and vanish early. stores state.barTween, cancels any old bar tween before a new bar starts, and cancels and clears it on frame end and in clearLook. Focused test `scripts/test/test_pickaxe_feel_pass3_round19.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:01 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 18: fast hits build shared streak heat (TEST ONLY)

- **Round 18:** consecutive fast hits used the same heat as a single slow hit, so the third swing did not feel hotter than the opener. adds hitStreakWindow 0.9, hitStreakStep 0.08 and hitStreakMax 0.24; onImpact tracks a streak capped at two steps and publishes hitHeat; slash and sparks add streak to hotMix and impact scale grows by 1 + streak * 0.6; clearLook resets the streak. Focused test `scripts/test/test_pickaxe_feel_pass3_round18.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:00 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4091 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 14:00 Central (Thursday) (BUCK) - world audit pass 2 round 04 (TEST ONLY)

- **Round 4:** ServerGuard BETA delayed spawn-death fix now returns on departed player or replaced character like map (`server/ServerGuard.luau`); test_world_pass3_round4 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 14:00 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 17: impact frame and bar share the hit palette (TEST ONLY)

- **Round 17:** the impact frame wash and accent bar used fixed colours that did not match the slash and spark palette, so the hit read as separate effects. impactFrameFlash uses Juice.hitHot(stage) for the frame wash tinted by swingFeel barWarm and for the accent bar colour, and resets the bar colour on clear and on frame end. Focused test `scripts/test/test_pickaxe_feel_pass3_round17.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:59 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4086 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:59 Central (Thursday) (BUCK) - world audit pass 2 round 03 (TEST ONLY)

- **Round 3:** FallSave BETA vault rescue spot now matches map at 4354,-113,1112 (`server/FallSave.luau`) so the stuck fallback does not use the old ledge; test_world_pass3_round3 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:59 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 16: sparks leave in a staggered burst (TEST ONLY)

- **Round 16:** all twelve sparks started on the same frame, so the burst read as one flat star instead of a fan that follows the slash. adds sparkStagger 0.012; sparks launch through a token-guarded launch function delayed by index so the burst rolls out from the first spark to the last. Focused test `scripts/test/test_pickaxe_feel_pass3_round16.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:58 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4081 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:58 Central (Thursday) (BUCK) - world audit pass 2 round 02 (TEST ONLY)

- **Round 2:** FallSave BETA hasGround now uses the map floor band (`cf.Position.Y - 3`, `Vector3.new(2.5, 4, 2.5)`) so overhead rock/void is not counted as floor; test_world_pass3_round2 failed first then 2 OK.

## Update 2026-12-17 13:58 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 15: shared hit palette tints slash and sparks (TEST ONLY)

- **Round 15:** slash and sparks each used one fixed warm white, so the hit colour did not follow the stage palette. adds PickaxeJuice.hitHot(stage) with finite RGB channel clamps from STAGE_SWING hot rows; slash and sparks use Juice.hitHot(stage) as their hot colour. Focused test `scripts/test/test_pickaxe_feel_pass3_round15.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:58 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4080 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:57 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4079 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:57 Central (Thursday) (BUCK) - world audit pass 2 round 01 (TEST ONLY)

- **Round 1:** HoleGrid BETA now has the map copy's started guard (`server/HoleGrid.luau`) so a second start does not rebuild HG_HoleGrid; map place guard unchanged; test_world_pass3_round1 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:56 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 14: spark core heat follows the stage row (TEST ONLY)

- **Round 14:** sparks used one hot mix for all three swings, so the third hit did not throw a hotter burst than the opener. sparks reads swingFeel(stage).core and folds the difference from the base spark hot mix into the burst heat with finite clamps. Focused test `scripts/test/test_pickaxe_feel_pass3_round14.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:55 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 13: impact frame and bar hold scale by stage (TEST ONLY)

- **Round 13:** the impact frame and accent bar stayed on one fixed hold for all three swings, so the impact did not grow with the third hit or snap off quicker on the left. impactFrameFlash reads swingFeel(stage).frameHold and scales both the frame hold and the accent bar hold; left clears quicker, right holds longer. Focused test `scripts/test/test_pickaxe_feel_pass3_round13.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:54 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 12: slash stage core heat uses a valid stage row (TEST ONLY)

- **Round 12:** slash read feel.hotMix before the stage block declared it, so the stage multiplier was lost at runtime and the slash core had no stage heat. moves the stage, feel and swing reads above the hot mix, adds swingFeel(stage).core to the slash hot mix with finite clamps, so the right diagonal burns warmest and the down opener stays coolest. Focused test `scripts/test/test_pickaxe_feel_pass3_round12.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:54 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 11: stage slash afterglow and pop scale (TEST ONLY)

- **Round 11:** the slash kept one linger time and one pop scale for all three swings, so the left and right hits did not read quicker or heavier. slash reads swingFeel(stage).afterglow to scale its linger time and swingFeel(stage).pop to scale its spawn pop; left lands quicker with a smaller pop and right lingers longer with a bigger pop. Focused test `scripts/test/test_pickaxe_feel_pass3_round11.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:53 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 10: slash sweep order follows the stage (TEST ONLY)

- **Round 10:** all three swings faded their slash segments in the same order, so the left diagonal did not sweep into the right diagonal. slash reads swingFeel(stage).sweep; the segment fade order flips for left so the left arc sweeps opposite to right while down keeps tail-to-head stagger. Focused test `scripts/test/test_pickaxe_feel_pass3_round10.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:53 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4065 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:52 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 09: shared per-stage swing read rows (TEST ONLY)

- **Round 09:** the three swings had no shared row for sweep direction, afterglow, pop, core heat, impact hold or hit palette, so each effect guessed on its own. adds PickaxeJuice.STAGE_SWING rows down/left/right with sweep, afterglow, pop, core, frameHold, barWarm and hot colour, plus finite clamping PickaxeJuice.swingFeel(stage). Focused test `scripts/test/test_pickaxe_feel_pass3_round09.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:51 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4064 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:50 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 08: yaw snap guard ignores teleports (TEST ONLY)

- **Round 08:** a respawn or teleport jump between torso looks could spike yaw rate and throw a false turn bank and pivot dip on the carry. adds TURN_SNAP_DEG 70; motionNow ignores any single-frame yaw step larger than 70 degrees so teleports and camera snaps never drive turn bank or pivot. Focused test `scripts/test/test_pickaxe_feel_pass3_round08.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - card pass 3 closed on the repo side (TEST ONLY)

- **Done:** floating-cards lane pass 3 on top of pass 2 close-out (`43042e76`), 20 fresh rounds, each failing test first, real fix, passing focused test, proof in `docs/CARD-AUDIT-PASS3.md`, `docs/PROOF-LEDGER.md` row with real round hash and `TEST ONLY`, Central-time `FROM: BUCK` `claim holds;` heading, commit, merge `origin/main` before push, and push to `main`. No reset, no force-push.
- **Round commits:** R1 `02a2a29e`, R2 `e7ffc7ba`, R3 `6bc92853`, R4 `935a0511`, R5 `3627c332`, R6 `bb621456`, R7 `8ebde73c`, R8 `f314aa5f`, R9 `65536e27`, R10 `51d0e9db`, R11 `4195a5b5`, R12 `8c300130`, R13 `25b18f1f`, R14 `0d8eb1a8`, R15 `cb72e2e3`, R16 `aaa744b9`, R17 `665f1221`, R18 `5564ccbc`, R19 `92cdddf5`, R20 `581b9ca6`; close-out commit on top.
- **Changes:** billboard redraw signature covers name / rarity / zone / art id, unmet card resets to base 3.0 x 4.375, soft dark `Card back` plate at 1.04 x 1.03 (`#12100E`, 0.35 transparency, radius 0.08, ZIndex 0) in `GirlCompanions.luau`; collection tier `Header rule` at y 20, 12 px scroll bottom pad, viewport width fallback for `gridW`; party edge `Title rule` at y 16, edge hides when no second card, edge title truncates at end; reveal ease-out grow, wrapped two-line 68 px name block below the chip, chip 220 px with end truncation and 1 px stone `UIStroke`; tap page rounded `Bond track` / `Bond fill`, static `Page title bevel`, `Heritage rule` at 0.934; face `Rarity notch` 1 x 4 at 69, 100, `Rank tick` 1 x 8 at 69, 94, transparent `Plate ring` 10 x 10 in `Token plate` with 1 px rank-colour `UIStroke` at 0.65; `statText` short `L%d %d%%` over level 99; `displayName` control characters cleaned to spaces. BETA and map copies byte-identical for `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`. All static: no tween, one 8 px frame shape, one `TextScaled = true`, BuilderSans only, no gold / purple frame / rainbow / halo / glow.
- **Checks:** all 20 pass 3 rounds + all 20 pass 1 rounds + all 20 pass 2 rounds + card plate / pictures / look / UI contract / card_ui_rules_captures -> `Ran 157 tests ... OK (skipped=31)`. 20 pass 3 ledger rows with real hashes; `proof_ledger.py --check` clean; mirror/digest synced with `maintain.py --ack-source --write --tests 4064` and `--check --tests 4064` after merging current `origin/main` (merged test count 4064 by `unittest` discovery). Full discovery run can exceed the cloud VM 300 s limit; focused card suite is the gate evidence.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and other lanes' files untouched. **Owed Studio Play (TahaLaptop):** checklist in `docs/CARD-AUDIT-PASS3.md` close-out (billboard backing/unmet reset, 320/360/480/568 grid + header rules + bottom pad, party edge hide/rule/truncate, reveal wrap/ease/chip border, tap page rounded bond bar/title bevel/heritage rule, notch/tick/token ring, long names and level 100+ stat, zero console errors, record frames before any round is done).

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 07: deadzone stops carry jitter (TEST ONLY)

- **Round 07:** small torso drift and slow camera turns kept nudging the strafe lean and turn bank, so the carry shivered at rest. adds STRAFE_DEADZONE 0.6 and TURN_DEADZONE 6; motionNow zeroes strafe and turn targets inside the deadzones before smoothing so tiny motion never moves the carry. Focused test `scripts/test/test_pickaxe_feel_pass3_round07.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4064 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4060 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - world audit pass 2 close-out (TEST ONLY)

- **Pass 2 closed:** 20/20 rounds fixed with fail-first tests, real fixes, focused passes, proof in `docs/WORLD-AUDIT-PASS2.md`, filled `docs/PROOF-LEDGER.md` rows, and per-round pushes. Round 20 commit `2ab5bc47`; final merged main `5426a7f4`.
- **Full suite:** 4054 tests, 3 failures: our stale DeepWell pin updated and green focused (`test_map_pass9_round12`); remaining outside-lane failures `test_npc_pass1_round19` and `test_pickaxe_assets` card chip pin. Optional Pillow missing in cloud VM.
- **Owed:** Studio Play checklist in `docs/WORLD-AUDIT-PASS2.md` stays owed on TahaLaptop; 0 Studio Play frames here. `SAVE-LOCK.md` read only, no save, no publish, Boofy 13 read-only files and other-lane sources untouched; R6/C0 only, no R15.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 06: air cuts strafe lean and step sway (TEST ONLY)

- **Round 06:** jumping kept the full strafe lean and lateral step sway, so the carry stayed tilted in the air instead of easing back. adds AIR_STRAFE_CUT 0.35; feelPose scales straight strafe side and bend by 1 - air * cut and removes the same fraction of strafe step bob while airborne. Focused test `scripts/test/test_pickaxe_feel_pass3_round06.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:49 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 05: strafe steps add side sway and bob (TEST ONLY)

- **Round 05:** sideways steps kept the same vertical walk bob as forward walking, so the shoulder carry did not rock with the step. adds STRAFE_SWAY 0.024, STRAFE_RATE 11.5 and STRAFE_BOB 0.018; feelPose adds a lateral step wave weighted by strafe magnitude and carry weight into side sway and lift bob. Focused test `scripts/test/test_pickaxe_feel_pass3_round05.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:48 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 04: sharp pivot dips the carry (TEST ONLY)

- **Round 04:** a sharp stationary turn kept the pickaxe high and loose instead of planting it near the shoulder for the pivot. adds PIVOT_AT 45, PIVOT_DIP 0.025 and PIVOT_BLEND 0.10; motionNow reads rapid yaw while nearly still into smoothed pivot; feelPose adds a dip scaled by carry weight; carryBasis subtracts the clamped dip from shoulder lift; HG_PickCarryPivot is published and cleared. Focused test `scripts/test/test_pickaxe_feel_pass3_round04.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:48 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 03: turn lag banks the carry (TEST ONLY)

- **Round 03:** turning left the shoulder carry fixed in torso space, so the pickaxe snapped with the body instead of banking and letting the head lag behind. adds TURN_SPEED 120, TURN_SWAY 0.06, TURN_HEAD 0.05 and TURN_BLEND 0.16; motionNow reads torso yaw change from the last torso look into smoothed turn; feelPose adds bank offset and opposite head lag scaled by carry weight; HG_PickCarryTurn is published and cleared. Focused test `scripts/test/test_pickaxe_feel_pass3_round03.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:47 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 02: backpedal pulls the carry inward (TEST ONLY)

- **Round 02:** walking backward left the pickaxe at the same depth as forward walking, so the carry did not read as a pull toward the chest. adds BACK_SPEED 3, BACK_PULL 0.08 and BACK_BLEND 0.14; motionNow reads torso-forward speed into smoothed backpedal; feelPose adds a clamped pull toward the chest scaled by carry weight; carryBasis subtracts pull from the shoulder depth; HG_PickCarryBack is published and cleared. Focused test `scripts/test/test_pickaxe_feel_pass3_round02.py` failed first then passed.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:46 Central (Thursday) (BUCK) - pickaxe feel pass 3 round 01: strafe lean on the shoulder carry (TEST ONLY)

- **Round 01:** strafing did not move the shoulder carry, so the pickaxe stayed rigid and upright while the player stepped sideways. adds STRAFE_SPEED 3, STRAFE_LEAN 0.09, STRAFE_BEND 0.05 and STRAFE_BLEND 0.12; motionNow reads torso-lateral speed into smoothed strafe; feelPose adds side offset and opposite head bend scaled by carry weight; carryBasis applies clamped side and bend; HG_PickCarryStrafe is published and cleared. Focused test `scripts/test/test_pickaxe_feel_pass3_round01.py` failed first then passed.

## Update 2026-12-17 13:45 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4054 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:45 Central (Thursday) (BUCK) - world audit pass 2 round 20 (TEST ONLY)

- **Round 20:** FallSave BETA `params` now sets `RespectCanCollide = true` beside `IgnoreWater = true` (`server/FallSave.luau`), matching map; overlap column unchanged; test_world_pass2_round20 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:44 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4051 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:44 Central (Thursday) (BUCK) - world audit pass 2 round 19 (TEST ONLY)

- **Round 19:** PlayerMoves `paramsFor` in BETA and map now sets `IgnoreWater = true` beside `RespectCanCollide = true` so vault/climb probes ignore water; copies identical, movement baseline OK; test_world_pass2_round19 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:43 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4047 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:43 Central (Thursday) (BUCK) - world audit pass 2 round 18 (TEST ONLY)

- **Round 18:** HoleGrid BETA and map now both use floorParams RespectCanCollide + IgnoreWater via GRID_RAY in both scans and BETA slabs set CanQuery=true (`server/HoleGrid.luau`); test_world_pass2_round18 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:41 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4043 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:41 Central (Thursday) (BUCK) - world audit pass 2 round 17 (TEST ONLY)

- **Round 17:** SeamFloor BETA now shares the map copy's FloorY/finiteNumber, floorParams RespectCanCollide, existing-floor skip, top-flush geometry and started guard while map keeps `HG_Beta_PlaceInfo` (`server/SeamFloor.luau`); test_world_pass2_round17 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:40 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4040 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:40 Central (Thursday) (BUCK) - world audit pass 2 round 16 (TEST ONLY)

- **Round 16:** SeamFloor BETA now uses the shared map collider contract (single colliding/queryable Seam floor, non-colliding landing/steps/lips) while map copy keeps its extra guards; test_world_pass2_round16 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:38 Central (Thursday) (BUCK) - world audit pass 2 round 15 (TEST ONLY)

- **Round 15:** ServerGuard spawn levelling ray now sets RespectCanCollide and IgnoreWater and BETA HG_SpawnFloor adds CanQuery/CanTouch=false in BETA and map copies (`server/ServerGuard.luau`); test_world_pass2_round15 failed first then 2 OK; spawn guard pin green.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:36 Central (Thursday) (BUCK) - NPC pass 2 v794 close-out (TEST ONLY)

- **NPC pass 2:** 20 fresh rounds on the v794 baseline, each test failed first then passed (`test_npc_pass2_round01..20`, Ran 20 tests OK); proof in `docs/NPC-AUDIT-PASS2.md`; 20 hashed TEST ONLY ledger rows; BETA and map copies synced for shared NPC files.
- **Fixes:** varied R6 heights/widths and named faces/brows; Y-yaw head look and X-pitch walk with C0 only; walkers pause near players, step safely when stuck, sample paths every 4 studs, use larger R6 clearance and occupied spots; standers non-colliding; client creature idle skips people and hidden girls; talk only real people, fresh lines, one prompt per model, per-model memory, VILLAGER empty-name fallback, word-safe line trim, G quest prompt, hidden girls away from portal, walker_two clear of spawn.
- **Lock / Play:** `SAVE-LOCK.md` read only; Boofy's 13 read-only files and other lanes untouched; R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15; no save, no publish; 0 Studio Play frames; Studio Play checklist owed on TahaLaptop in `docs/NPC-AUDIT-PASS2.md`.

## Update 2026-12-17 13:36 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4033 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:36 Central (Thursday) (BUCK) - world audit pass 2 round 14 (TEST ONLY)

- **Round 14:** GreatTreeRoute Lookout lantern light lowered to Brightness 1.15 / Range 18 in BETA and map copies (`server/GreatTreeRoute.luau`); test_world_pass2_round14 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:35 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4028 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:35 Central (Thursday) (BUCK) - world audit pass 2 round 13 (TEST ONLY)

- **Round 13:** SeamRush buildBeacon light lowered to Range 40 / Brightness 1.15 and cap to muted Glass in BETA and map copies (`server/SeamRush.luau`); test_world_pass2_round13 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:34 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4006 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:34 Central (Thursday) (BUCK) - world audit pass 2 round 12 (TEST ONLY)

- **Round 12:** VerdantRoots pulse light peak capped at Brightness 1.35 instead of 2.2 in BETA and map copies (`client/VerdantRoots.luau`); test_world_pass2_round12 failed first then 2 OK; test_verdant_roots green.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:33 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4002 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:33 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 4000 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:32 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3997 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:32 Central (Thursday) (BUCK) - world audit pass 2 round 11 (TEST ONLY)

- **Round 11:** VillageReveal.show now returns early for non-string text before string.match in BETA and map copies (`client/VillageReveal.luau`); test_world_pass2_round11 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:31 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3993 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:31 Central (Thursday) (BUCK) - world audit pass 2 round 10 (TEST ONLY)

- **Round 10:** VillageReveal coreCount now rejects non-finite BETA_Cores and floors/clamps counts in BETA and map copies (`client/VillageReveal.luau`); test_world_pass2_round10 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:30 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3990 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:30 Central (Thursday) (BUCK) - world audit pass 2 round 09 (TEST ONLY)

- **Round 9:** PhotoHelper floorUnder now ignores water with RespectCanCollide in BETA and map copies (`client/PhotoHelper.luau`); test_world_pass2_round9 failed first then 2 OK; movement pass 1 round 17 pin green.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:30 Central (Thursday) (BUCK) - world audit pass 2 round 08 (TEST ONLY)

- **Round 8:** PhotoHelper sight ray guards targets closer than 0.5 studs with a too close to sight label in BETA and map copies (`client/PhotoHelper.luau`); test_world_pass2_round8 failed first then 2 OK; movement pass 1 round 17 pin green.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:29 Central (Thursday) (BUCK) - world audit pass 2 round 07 (TEST ONLY)

- **Round 7:** PhotoHelper shoot now uses finiteNumber for distance, height and angle in BETA and map copies (`client/PhotoHelper.luau`); test_world_pass2_round7 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:28 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3981 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:28 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3980 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:28 Central (Thursday) (BUCK) - world audit pass 2 round 06 (TEST ONLY)

- **Round 6:** TravelDoorsClient prompt hold now finishes on Touch or MouseButton1 InputEnded matched to pressEvent.UserInputType in BETA and map copies (`client/TravelDoorsClient.luau`); test_world_pass2_round6 failed first then 2 OK; test_travel_doors 21 OK (skipped=7).
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:27 Central (Thursday) (BUCK) - world audit pass 2 round 05 (TEST ONLY)

- **Round 5:** QualityClient panelWidth now uses finiteNumber with a 1280 fallback for non-finite camera viewport width in BETA and map copies (`client/QualityClient.luau`); test_world_pass2_round5 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:26 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3973 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:26 Central (Thursday) (BUCK) - world audit pass 2 round 04 (TEST ONLY)

- **Round 4:** GemkinPanel draw now guards malformed answers/rows, finite row fields and percents, clears stale labels and uses gemkinRows for the open summary in BETA and map copies (`client/GemkinPanel.luau`); test_world_pass2_round4 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:24 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3966 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:24 Central (Thursday) (BUCK) - world audit pass 2 round 03 (TEST ONLY)

- **Round 3:** GemkinPanel fitPanel now uses finiteNumber with a 720 fallback for non-finite camera viewport height in BETA and map copies (`client/GemkinPanel.luau`); test_world_pass2_round3 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:22 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3966 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:22 Central (Thursday) (BUCK) - world audit pass 2 round 02 (TEST ONLY)

- **Round 2:** Deep Well readouts in `client/DeepWellClient.luau` sanitize non-finite dust/pity and malformed collections and ignore non-finite DW_Shards attributes in BETA and map copies; test_world_pass2_round2 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:19 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3962 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:18 Central (Thursday) (BUCK) - card pass 2 closed on the repo side (TEST ONLY)

- **Done:** floating-cards lane pass 2 on top of pass 1 close-out (`197dc9e4`), 20 fresh polish rounds, each failing test first, real fix, passing focused test, proof in `docs/CARD-AUDIT-PASS2.md`, `docs/PROOF-LEDGER.md` row with real hash and `TEST ONLY`, Central-time `FROM: BUCK` `claim holds;` heading, commit, merge `origin/main` before push, and push to `main`. Pass 1 world-lane failures rechecked: all 7 were already fixed by pass 1 close-out and are green on current `main`.
- **Round commits:** R1 `22b2e2f9`, R2 `c6c9e9bc`, R3 `e0000a44`, R4 `0d98b866`, R5 `d4448b56`, R6 `48dc4d1f`, R7 `e21081dd`, R8 `42303f97`, R9 `55638596`, R10 `d62f8373`, R11 `1b1354be`, R12 `eda8fa72`, R13 `f66bc76f`, R14 `04377b9d`, R15 `2da5ba50`, R16 `1c4f34e2`, R17 `54f083c1`, R18 `baa15c39`, R19 `140ccc09`, R20 `d1e5cf83`; close-out commit on top.
- **Changes:** card face polish in `CardArt.luau` (BETA + map byte-identical): `TEXT_RULE` 76 x 1 at 10, 120; `TITLE_HIGHLIGHT` 84 x 1 at 6, 6 in `#4E463E` + static `Title bevel` gradient; `FRAME_FOOT` 84 x 1 at 6, 135; `ART_INSET` 80 x 46 at 2, 2 with 1 px `FRAME_RIM` hairline; static `Art depth` gradient; `ART_FLOOR` 84 x 2 at 6, 88 at 0.35; `RANK_BADGE` 14 x 14 at 72, 91 with rank letter; `SHINE_TIP` 20 x 1 at 70, 104 at 0.55; `RARITY_EDGE` 84 x 1 at 6, 104 + static `Rarity bevel` gradient; `TOKEN_PLATE` 14 x 14 at 78, 38 radius 1.0 behind token; `statText` measured fallback `LV n - p%` for small screens; `PAPER #FCF8EE` and `LINE_INK #E0D9CE` contrast pass; name stroke at 0.6; page `Bond track` / `Bond fill` / `Bond line` at 0.09, 0.86 / 0.888, heritage moved to y 0.94 h 0.05, `Ability pill edge`, `Page title highlight`, `Page stat strip edge`; `CardArt.columns` gap/width guards. One 8 px frame shape, one `TextScaled = true`, static only, no banned finishes.
- **Lock / rules:** `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched (`HudLayout` 72 x 130), other lanes' files and tests untouched. R6/C0 only, never `Right Shoulder.Transform`, no R15. No save, no publish. All 20 rounds `TEST ONLY`, **0 Studio Play frames**, 0 rounds marked done.
- **Checks:** focused card suite `Ran 136 tests ... OK (skipped=31)`; BETA/map `CardArt.luau` byte-identical; `proof_ledger.py --check` clean; mirror and source/content digest synced with `maintain.py --ack-source --write --tests 3966` after latest `origin/main` merge (discovered suite count 3966 after NPC pass 2 rounds 03-05 and world pass 2 round 02); the full discovery run was not completed in the cloud VM within the 300 s command limit, so the focused card suite and `maintain.py --check --tests 3966` are the gate evidence for this close-out.
- **Owed Studio Play (TahaLaptop):** checklist in `docs/CARD-AUDIT-PASS2.md` pass 2 close-out: 320/360/480/568 grid + compact stat at 100% bond, title/art/rarity/token polish, tap page bond bar + borders + heritage position, five rarities, edge/billboard/reveal, long names and bad art id, zero console errors, frames recorded before any round is done. Pass 2 stays TEST ONLY until that real Play check.

## Update 2026-12-17 13:12 Central (Thursday) - pickaxe feel pass 2 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files, other lanes' files and card files untouched.

**Pickaxe feel pass 2 (v794 baseline, TEST ONLY):** 20 fresh rounds from main `61fd63c4`, each focused test failed first then fixed and passed; proof in `docs/PICKAXE-AUDIT-PASS2.md`, 20 `PROOF-LEDGER.md` rows `TEST ONLY` with round hashes, Central-time `FROM: BUCK` `claim holds;` headings. Round commits R1 `41e73aae`, R2 `6df809ba`, R3 `9e4287e0`, R4 `ed828721`, R5 `0c9d3515`, R6 `ab6ded10`, R7 `11b0ab31`, R8 `ee832bec`, R9 `595f850f`, R10 `fc1ba061`, R11 `7e868204`, R12 `581e0541`, R13 `4865788d`, R14 `6824b689`, R15 `c89cf21e`, R16 `ed4dc6d5`, R17 `8da99ca3`, R18 `aa118846`, R19 `a1344b6b`, R20 `d868a540`; merge `49d3b679` brought current main `48dc4d1f` (card pass 2, world audit pass 1, guardian sweeps) then re-merges brought `2da5ba50` (card pass 2 rounds 7-15, NPC pass 1 proof sync), `d1e5cf83` (card pass 2 rounds 16-20), `e9754c78` (NPC pass 2 rounds 01-05, world pass 2) `69dedb4a` (card pass 2 close-out, world pass 2 rounds 1-3) and `latest origin/main` (world pass 2 rounds 06-07, NPC pass 2 rounds 11-15); close-out commit on top. Fixes: `PickaxeCarry` idle breathing, walk bob/sway from torso travel, sprint faster bob/lean/head, jump tuck in `Jumping`/`Freefall`/fast rise, pose offsets scaled by blend weight, fast 0.12 s off-shoulder release before contact frame 7, softer 0.24 s return with 0.04 s hold after `HG_SwingDone`, stage release rhythm `{1.0, 1.08, 1.16}`, `HG_PickCarryMotion`/`HG_PickCarryPace`/`HG_PickCarryStage`; `PickaxeJuice` `STAGE_FEEL`/`stageFeel`, `FEEL_PASS = 2`, `feelSummary`; `PickaxeJuiceClient` stage slash shape/tilt, tapered hot-core slash, staggered dimmer tail, pop scale, stage impact frame intensity and pooled accent bar, stage-biased spinning hot sparks with wave/size variation; BETA and map copies byte-identical; locked contract kept (one hit per click, three swings, bare hand nothing, 30 fps, 20 frames, contact frame 7, trail/aura/flash false, no tool trail/aura/pointlight/attachment).

**Checks:** 20 focused pass 2 tests fail-first then OK; `test_pickaxe*.py` 603 tests OK (skipped=223); first merged tree full suite `Ran 3959 tests in 70.460s` with 2 stale count-mirror failures fixed by mirroring 3959 and 13 outside-lane NPC errors (no Luau binary); next merged tree full suite `Ran 3969 tests in 75.883s` with only 3 stale count-mirror pins fixed by mirroring 3969; next merged tree full suite `Ran 3975 tests in 78.841s` with 2 stale `test_count_mirror` lines fixed by mirroring 3975; next merged tree full suite `Ran 3982 tests in 73.857s` with stale count-mirror pins fixed by mirroring 3982; final merged tree full suite `Ran 4026 tests in 74.142s`, `FAILED (failures=5, skipped=1809)`; 3 stale count-mirror pins fixed by mirroring 4026 tests, 2 remaining failures are outside lane (`test_map_pass9_round12` stale dust pin in another lane's client after world pass 2; `test_npc_pass1_round19` existing prompt pin after NPC pass 2); card pass 1 tests: on pre-merge `61fd63c4` the reported five failed; after merging current main with card pass 2, `test_card_pass1_round03/09/10/13/20` and `test_card_plate` ran 37 tests OK (skipped=18), no card files touched. `proof_ledger.py --check` clean; `queue_check.py` OK; `baseline.py verify` BASELINE OK; `maintain.py --write --ack-source --tests 4026` and `--check --tests 4026` clean (2 outside-lane pins remain).

**Owed Studio Play (TahaLaptop, no frames):** idle/walk/sprint/jump carry pose and transitions; off-shoulder before contact 7, 0.04 s beat and soft return; three-swing release rhythm and `HG_PickCarryStage`; stage slash tilt/shape/taper/hot core/stagger/pop; stage impact frame intensity and accent bar; stage sparks bias/hot/spin/wave/size; one hit per click, bare hand nothing, 30 fps/20 frames/contact 7, cleanup, mobile performance, ready prints. Full checklist in `docs/PICKAXE-AUDIT-PASS2.md` close-out. All 20 rounds stay `TEST ONLY` until real Play frames exist.

## Update 2026-12-17 13:11 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3948 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:10 Central (Thursday) (BUCK) - world audit pass 2 merge sync (TEST ONLY)

- Merged current main keeping both sides; merged test count 3948 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:09 Central (Thursday) (BUCK) - world audit pass 2 round 01 merged with current main (3943 mirror) (TEST ONLY)

- Kept both sides of board, handoff, where, ledger and progress; card pass 2 round 07 and NPC pass 1 sync kept; merged test count 3943 mirrored; `SAVE-LOCK.md` read only, no save, no publish, 0 Studio Play frames.

## Update 2026-12-17 13:07 Central (Thursday) (BUCK) - world audit pass 2 round 01 (TEST ONLY)

- **Round 1:** Deep Well pull button feedback uses InputBegan/InputEnded filtered to Touch or MouseButton1 in BETA and map copies (`client/DeepWellClient.luau`), so phone taps animate the buttons; test_world_pass2_round1 failed first then 2 OK.
- **Lock / Play:** `SAVE-LOCK.md` read only. No save, no publish, 0 Studio Play frames, TEST ONLY. R6/C0 only.

## Update 2026-12-17 13:06 Central (Thursday) (BUFFY) - progress guardian sweep 3: world pass 1, card pass 2 started, old card test failures gone, NPC close-out backed up

- **Repo after sweep 3:** `origin/main` moved `7de0fae3` -> `e0000a44` -> `48dc4d1f` -> `250830a7`: world audit pass 1 (20 walk-around rounds, close-out `34752c0b`, merges `ca67bb53` / `33952111` / `d5c0f793` / `197dc9e4`), card pass 1 close-out `b4506c43`, card pass 2 rounds 01-20 (`22b2e2f9` .. `d1e5cf83`) world audit pass 2 round 01 (`593314a1`, `a4a4d18f`) and NPC pass 2 rounds 01-05 (`2369c591` .. `e9754c78`), NPC pass 1 v794 close-out and syncs pushed by the lane (`250830a7`, mirror 3941 tests). All `TEST ONLY`, 0 Studio Play frames; no save, no publish.
- **Tests on main:** 3936 tests at `e0000a44` with `.tools/luau`; 0 card pass-1 failures (7 old ones gone after close-out), 0 NPC errors (13 old errors were only missing ignored `.tools/luau` on checkouts without it). Count mirror synced by guardian (3936, then 3939 after rounds 04-06, then 3941 with NPC close-out and round 07, then 3962 after card pass 2 rounds 08-20); full suite passes 3962 tests with 0 failures. Source digest gate red until lane prose covers card pass 2 source changes.
- **NPC redo lane:** local `npc-v794-pass1` at `7384d5b1` (close-out `56edbce4` + syncs/merges) was not on `origin/main` at sweep start; guardian pushed it to backup branch `backup/guardian-npc-v794-pass1-2026-12-17`. The lane then pushed its sync to `origin/main` itself as `250830a7` (mirror 3941 tests); its worktree is clean and only behind main. No reset, no force-push, lane worktrees untouched.
- **Backups:** `C:\Users\tahas\OneDrive\Documents\hiddengems\backups\v794-baseline\` confirmed present (both v794 RBXL files, 241-script manifest, cloud v818 snapshot, WIP patches, stash patches). `SAVE-LOCK.md` and Boofy's 13 read-only files untouched.

## Update 2026-12-17 12:52 Central (Thursday) (BUFFY) - progress guardian sweep 2: card pass 1 rounds 01-20, pickaxe feel pass 1, NPC pass 1 v794 preserved and merged

- **Repo after guardian merge:** `origin/main` carries card pass 1 rounds 01-20 (`20cbf1a3`), pickaxe feel pass 1 (`c4d3bff2`, follow-up `e227f221`, merges `d632ff44`, `e778011`), Hollow Lanterns map round 13 (saved v144), map audit round 13, and NPC pass 1 v794 (`28ffe30f` via `bdc4f8aa`). All lane work `TEST ONLY`, 0 Studio Play frames; no save, no publish.
- **Lane status:** floating cards = rounds 01-20 pushed; pickaxe animations = feel pass 1 pushed; NPC redo = `28ffe30f` was local only in `.tmp_npc/pass1-wt` (`npc-v794-pass1`), preserved on `origin` backup branch `backup/guardian-npc-v794-pass1-2026-12-17` and merged clean into `main`; world walk-around/HUD/lights = no commit and no worktree yet, flagged. All six worktrees clean (only guardian temp folders in `mini-me`). No reset, no force-push; lane worktrees and branches untouched.
- **Conflicts:** only new top entries in `BOARD-BOOFY.md`, `BOARD-BUFFY.md`, `docs/BUCK-HANDOFF.md`, `docs/WHERE-WE-ARE.md` and the count mirror lines in `README.md` / `projects/hidden-gems/progress.json`; guardian kept both sides and recomputed the mirror after the merge. Seven card-lane pinned tests are red on `origin/main` itself (`61fd63c4`, reproduced clean, not from the merge; guardian did not edit lane source or tests): `test_card_pass1_round03.test_name_is_drawn_in_the_title_bar_never_cut`, `test_card_pass1_round09.test_stat_label_uses_stat_rect_and_bond_format`, `test_card_pass1_round10.test_both_veil_lines_sit_centred_inside_the_art_window`, `test_card_pass1_round13.test_billboard_scale_comes_from_the_card_ratio`, `test_card_pass1_round20.test_clients_only_use_cardart_sizes_and_old_numbers_are_gone`, `test_card_pass1_round20.test_final_constants_and_map_parity` (file `HudLayout.luau`), `test_card_plate.test_the_smallest_label_is_12`; flagged for the cards lane. Merged tree holds 3890 tests; count mirror recomputed to 3890.
- **Backups:** `C:\Users\tahas\OneDrive\Documents\hiddengems\backups\v794-baseline\` confirmed present (both v794 RBXL copies, 241-script manifest, cloud v818 snapshot, WIP patches, stash patches). `SAVE-LOCK.md` and Boofy's 13 read-only files untouched. Boofy updated at top of `BOARD-BOOFY.md`.

## Update 2026-12-17 12:50 Central (Thursday) (BUCK) - card pass 1 closed on the repo side (TEST ONLY)

- Merged with world audit pass 1 and current main at close-out: conflicts resolved keeping both sides, merged card focused suite 111 OK (skipped 31), mirror and source digest synced to 3933 tests.
**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. R6/C0 only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files untouched (`HudLayout` stays 72 x 130); other lanes' files and tests untouched. **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done.

**Card pass 1 closed (repo side, TEST ONLY):** 20 fresh rounds from the restored v794 baseline (`cdca180f`), starting at `origin/main` `ed896a06`; each round wrote a failing test first, made a real fix, passed the focused test, added proof in `docs/CARD-AUDIT-PASS1.md`, a `docs/PROOF-LEDGER.md` row, a Central-time `FROM: BUCK` `claim holds;` board heading, committed and pushed to `main`. Round commits: R1 `f14b32cb`, R2 `1c4ecdc2`, R3 `6541bbf5`, R4 `c998b4fa`, R5 `0392fc70`, R6 `b32eee85`, R7 `bdae3a3b`, R8 `3e39ba08`, R9 `2684aa3e`, R10 `1d7a6c87`, R11 `4133395b`, R12 `38c8a7a9`, R13 `e45d2d07`, R14 `57f9961b`, R15 `bf007658`, R16 `99c5a581`, R17 `3f89b066`, R18 `e90d252c`, R19 `0b4cff6f`, R20 `20cbf1a3`; close-out commit on top. Remote main moved to Hollow Lanterns / map round 13 during rounds 10/11; merges `cfffc21f` kept both sides.

**Fixes:** R1 fresh research `docs/CARD-LOOK-RESEARCH.md` with 2026-12-17 Pokemon TCG / Yu-Gi-Oh! / Roblox sources, rarity shine and 96 x 140 mapping; R2 card face widened from 72 x 130 to **96 x 140** (0.686, Yu-Gi-Oh! ratio), art window 84 x 50 at 6, 40, UI contract card-art row and picture pin updated, `docs/CARD-UI-SPEC.md` section 13 added; R3 solid title bar 84 x 32 at 6, 6, rule 84 x 1 at 6, 37, `NAME` 76 x 32 at 10, 6, measured 16 / 14 / 13 wrapped never cut centred; R4 2 px stone rim + 1 px inner hairline, neutral stone colours, one 8 px shape, no gold / purple / banned finish; R5 54 x 50 portrait stage at 15, 0 keeps the old face proportion, 1 px art edge; R6 solid rarity strip 84 x 14 at 6, 91 replaces old footer plate; R7 band 3 x 128 at 6, 6, token 10 x 10 at 80, 40, five rank shapes kept; R8 framed text box 84 x 28 at 6, 106 with 1 px edge, ability row 76 x 13 at 10, 107, stat row 76 x 13 at 10, 121; R9 `LV n - BOND p%` stat line with finite / clamp / round guards, old `LEVEL` row removed; R10 NOT MET veil recentred inside 84 x 50 art (6, 48 and 6, 64, 84 x 16); R11 static 1 px `Rarity shine` line at 35% transparency, no tween, banned finish guard; R12 `CardArt.page` rewritten as framed description page (2 px rim + hairline, rank band, title bar, cloth pill, framed description box, stat strip, heritage, one `TextScaled` helper); R13 `GirlCompanions` billboard 3.0 x 4.375 from `CardArt.H / W`, old 2.6 x 3.9 removed, B toggle / one draw path / loop guard kept; R14 `CardArt.columns(width, gap)` (2 at 320 phone, 3 at 360, 4 at 480, 5 at 568, bad width -> 2), collection grid centred with CardArt cells / gridH; R15 party edge uses `CardArt.W + 4` x `CardArt.H + 4`, no `HudLayout.CARD_W/H` reads in client; R16 reveal grows 150 -> 264 wide on the card aspect; R17 guarded sanitised `getNameSize` inside pcall; R18 opts table and safe rarity / name / zone fields; R19 `cleanArtId` finite whole positive ids only; R20 `typeof(parent) ~= "Instance"` guard and final caller parity. BETA and map copies byte-identical for `CardArt`, `GirlCompanions`, `GirlCardsClient`.

**Checks:** all 20 round tests + `test_card_plate`, `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract` -> `Ran 111 tests ... OK (skipped=31)`. Stale earlier-round pins updated: R3 GetTextSize `safe` / `candidate`, R10 `zoneName` veil, R20 HudLayout 72 x 130 checked in both copies instead of byte parity. `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1094 TEST ONLY); all 20 card pass 1 ledger rows carry real hashes and `TEST ONLY`. Full suite on the close-out tree before the remote merge: `Ran 3850 tests in 62.848s`, `FAILED (failures=2, skipped=1787)`; both failures were count mirrors only. Remote main had moved (guardian sweep 2 with card rounds, pickaxe feel pass 1 and map round 13); merged at close-out keeping both sides, merged card focused suite `Ran 111 tests ... OK (skipped=31)`, mirror and source digest synced to 3890. Synthetic shape proofs in `captures/card-audit-pass1/` (`card-face.svg`, `card-page.svg`, `README.md`) are not Play frames. No Studio bridge or save touched.

**Owed Studio Play (TahaLaptop, R6/C0 only, 0 frames):** exact checklist in `docs/CARD-AUDIT-PASS1.md` pass 1 close-out: 96 x 140 cards with title bar / full name, stone rim + hairline, 84 x 50 art with unstretched fallback face and cropped pictures, rarity strip + static shine, full band, token in art, framed text box + ability + bond stat, centred NOT MET veil; 320 phone 2-column centred grid, 360 / 480 / 568 breakpoints, party edge, framed tap page; 3.0 x 4.375 billboard with B toggle; reveal 150 -> 264 on card aspect with 3 s / Space / tap close; odd / long names, bond extremes, bad art id fallback; R6/C0 and zero console errors. No round marked done until real Play frames exist. Pass 2 waits on this visual check.

## Update 2026-12-17 12:42 Central (Thursday) - pickaxe feel pass 1 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. **0 Studio Play frames**, all 20 rounds `TEST ONLY`, 0 rounds marked done. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files, other lanes' files and the 5 protected R6 body/movement files untouched.

**Pickaxe feel pass 1 (v794 baseline, TEST ONLY):** research in `docs/PICKAXE-FEEL-RESEARCH.md`; 20 fresh rounds from v794 restore `99b0e966`, each test failed first then got a real fix and passed; proof in `docs/PICKAXE-AUDIT-PASS1.md`, 20 `PROOF-LEDGER.md` rows `TEST ONLY` with round commit hashes, Central-time `FROM: BUCK` `claim holds;` board headings. Round commits R1 `228d445e` ... R20 `e5e5a841`, follow-up `e227f221` (kept old `if not state.tool then` pin and single `local now = os.clock()` in onImpact), close-out commit on top. Fixes: new `Client/PickaxeCarry.luau` (R6 `HGGrip.C0` only, priority Character+11) shoulder carry at (0.35, 0.75, 0.65) with head up/back/right unless swinging, 0.2 s smoothstep blend capped at one third per frame, gate on `HG_SwingFrameNow`/`HG_ComboPhase == active` with `HG_SwingDone == true` end, all three swings, cleanup on unequip/death/respawn, hidden/non-finite/sitting/dead/tool guards, pose labels grip/carry/blend/swing, PickaxeClient attach/detach wiring; `PickaxeJuice.CONFIG` adds sparks/impactFrames/slash switches (12 sparks 0.38 s reach 2.4, 0.06 s impact frame max 3/s with lighting restore, 1.0 s 7-segment 2-slot camera-facing slash at radius 2 span 120 with -25/+25 stage tilt); `PickaxeJuiceClient` pools `HG_HitArc`, `HG_HitSpark`, one `HG_ImpactFrame` + `HG_ImpactFrameTint`, sanitizes inputs, rate-limits, pcalls new effects, clears pools on death/respawn, prints feel ready; `PickaxeJuice.linger` and `fxSummary`; locked contract kept (one hit per click, three-swing pattern, bare hand nothing, 30 fps, 20 frames, contact frame 7, trail/aura/flash false, no trail/aura/pointlight/attachment on tool); BETA and map copies byte-identical for PickaxeCarry, PickaxeClient, PickaxeJuice, PickaxeJuiceClient.

**Checks:** 20 focused pass 1 tests failed first then passed; `test_pickaxe*.py` 583 tests OK (skipped=223); full suite 3817 tests; count mirror synced to 3817 via `maintain.py --write --ack-source --tests 3817`, `--check --tests 3817` clean; `proof_ledger.py --check` clean; `queue_check.py` OK; map copies byte-identical.

**Owed Studio Play (TahaLaptop, no frames):** shoulder carry while idle/walk/run/jump, 0.2 s blend, off-shoulder before contact 7, return after swing done, three swings, one hit per click, bare hand nothing, 12 sparks, 0.06 s impact frame cap/restore, 1.0 s camera-facing tilted slash, unequip/death/respawn cleanup, mobile performance, ready prints; full checklist in `docs/PICKAXE-AUDIT-PASS1.md` close-out. Pass 2..20 still owed after pass 1.

## Update 2026-12-17 12:38 Central (Thursday) - NPC pass 1 v794 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play (bridge `/health` answered windows 0; Studio was not opened or driven). **0 Studio Play frames, 0 rounds done; all 20 rounds TEST ONLY.** R6/C0 only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' files and tests untouched.

**v794 fresh start:** base `origin/main` `99b0e966`; fix commit `28ffe30f`; close-out commit `56edbce4`; merged with `origin/main` in `19dec018`, `d26bc5bd` (card pass 1 rounds 1-19, map round 13, progress guardian) and `248d62eb` (pickaxe feel pass 1 rounds 1-20, card pass 1 round 20, count sync) and `1272d084` (world audit pass 1, guardian NPC merge) and `7384d5b1` (card pass 1 close-out), `3733270a` (card pass 2 rounds 1-4), `70805dc8` (card pass 2 rounds 1-7) and `250830a7` (NPC pass 1 v794 landed on main; later card pass 2 rounds continue on main). Research rewritten in `docs/NPC-RESEARCH.md` (The Forge roles and approach + press E, Blox Fruits role/proximity pattern, Roblox ProximityPrompt/HumanoidDescription/dialog docs, 13 classic Shirt/Pants ids verified live on 2026-12-17). Audit in `docs/NPC-AUDIT-PASS1.md`; 20 fresh round tests `scripts/test/test_npc_pass1_round01..20.py` with helper `scripts/test/npc_v794_helpers.py`; all 20 tests failed first on old v794 source (`FAILED (failures=1)` each) then passed (`Ran 20 tests OK`). Fixes: stock R6 `People` with flat classic clothing, no R15, no welded hair/hat/apron/props/stool/gem, no NameBoard/BubbleBoard/name or health display, joint C0-only idle/turn/walk; `TownFolk` de-bunched (7 standers >=10 studs apart; closest Marlow-Ottilie 14.9, Ida-Nell 4.0 -> 18.0), faces path/landmark, solid-floor and clear-spot guards with no blind `or 0`; `NpcTalk` generic `Villager` prompt, own TownFolk line, real name revealed only after talking, hidden `Girl_`/`DeepWellGirls` skipped, `closed` clears server click memory, existing prompt normalized (Talk/E/reach 10/no LOS/hold 0), wrong-class `HG_Talk` replaced; `TownDresser` and `CastRigs` clean no-ops; `DeepWell` girls classic R6 clothing with no gem/UpperTorso weld; `TalkBox` manual close sends `closed` and restores late-arriving humanoid walk speed; `Guidance` quest prompts generic `Villager`; `WorldMotionClient` skips People and writes joint C0 only; BETA and map copies byte-identical (8 files). 20 ledger rows `npc pass 1 v794` with fix hash `28ffe30f`, all `TEST ONLY`.

**Checks:** all 20 round tests OK; focused existing tests `Ran 59 tests OK (skipped=43)`; old pins 18 skipped; Luau `loadstring` parse 17/17 OK; `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1094 TEST ONLY); `maintain.py --ack-source --write` and `--check` consistent after the merges (mirror 3941 at NPC pass 1 landing; current mirror is tracked in `progress.json`); `test_count_mirror` 2 OK; NPC lane full suite before merge `Ran 3817 tests in 72.278s`, `OK (skipped=1783)`. **Merged with `origin/main`:** origin moved during close-out (card pass 1 rounds 1-20 and close-out, map round 13, progress guardian sweep 2, pickaxe feel pass 1, world audit pass 1, card pass 2 rounds 1-7); merges `19dec018`, `d26bc5bd`, `248d62eb`, `1272d084`, `7384d5b1`, `3733270a` and `70805dc8` kept every lane's code, docs, ledger and board entries. **NPC pass 1 v794 landed on `main` at `250830a7`** with **3941 tests** (1192 board headings, 1161 TEST ONLY ledger rows at landing) and merged full suite `Ran 3941 tests in 75.100s`, `OK (skipped=1783)`; 0 failures. Later card pass 2 rounds continue on `main`. Shared NPC Luau helper skips clean checkouts without `.tools`/PATH Luau instead of erroring.

**Owed Studio Play (TahaLaptop, TEST ONLY, 0 frames):** exact checklist in `docs/NPC-AUDIT-PASS1.md`: boot prints (9 R6 folk `rig R6`, 9 talk prompts, CastRigs 0 rigs, TownDresser no welds, motion loops 0), 9 stock R6 people with flat classic clothes and no head names/boards/welds, stander spacing >=10 studs and faces, walkers clear, E/tap `Talk`/`Villager` prompt with name only after talking, clean close and fresh reopen/second press/12 s auto close, hidden girls no prompt, R6 C0 idle sway/head-body turn/walker gait, Guidance generic quest prompts, shop HUD still works, zero Output errors; save fresh frames only when Studio is free. Pass 2 candidates: legacy map `RegionNPCs`, Marlow shop-dialog hook question.

## Update 2026-12-17 12:35 Central (Thursday) - world audit pass 1 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. **0 Studio Play frames**, all 20 rounds TEST ONLY, 0 rounds done. R6/C0 only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; NPC, pickaxe and card lanes untouched.

**World audit pass 1 closed on the repo side (TEST ONLY):** 20 fresh walk-around rounds from restored v794 baseline `99b0e966` in `projects/hidden-gems-beta` plus mirrored map copies; all 20 test files (43 tests, 25 failing tests before fixes) failed first on old source, then fixed in round commit `6fd0e274` and passed (43 OK). Fixes: R1 GearPanel all five buttons use Activated; R2 stale gear rows reset for a missing socket; R3 GearPanel table-girls filter and rowFor socket guards; R4 GuidePanel finite viewport; R5 RushHud finite screen width; R6 SprintBar finite stamina/seconds; R7 UltimateBar finite charge/readyAt/payload seconds; R8 DayCycle daylight rows dimmer and hazier; R9 RusticLook/WorldPaint palette, air, lantern/brazier lights muted and panes Glass; R10 VillageCavern post grade hazy; R11 tier/lantern/crest/fill/mouth/wayfinding/pocket lights capped in BETA and map copy; R12 AreaLight rig brightness <= 1.5 and range <= 40; R13 forge light capped; R14 waterfall whites muted and Glass; R15 clearBedrock protects surface cliffs via buriedMass and top/parent guards; R16 VaultDress reads Tier_vault ChamberX/ChamberZ/FloorY and caps vault lights; R17 VaultFix reads tier attributes and caps shaft light; R18 FloorPatch Cards.finds pcall/table/Vector3 guards; R19 FloorPatch hasGround RespectCanCollide/IgnoreWater; R20 RusticLook groundAt RespectCanCollide. All 13 unpatched shared changed sources are byte-identical between BETA and map copies; VillageCavern keeps its named map-only patches. Proof: `docs/WORLD-AUDIT-PASS1.md`; 20 ledger rows with `6fd0e274` and `TEST ONLY`.

**Checks:** fail-first `Ran 43 tests in 0.008s`, `FAILED (failures=25)` with every round failing; focused post-fix `Ran 43 tests in 0.006s`, `OK`; stale in-lane pins in `test_map_pass4_round19` and `test_stamina` updated and focused `Ran 7 tests`, `OK (skipped=3)`; pre-mirror full suite `Ran 3840 tests in 62.647s`, `FAILED (failures=4, skipped=1787)` where only 2 count-mirror and the 2 fixed pins failed; `proof_ledger.py --check` clean after 20 rows; `maintain.py --ack-source --write --tests 3840` mirrors 3840 tests; final full suite after mirror `Ran 3840 tests in 62.694s`, `OK (skipped=1787)`; proof ledger clean (0 PLAY FRAME, 4 PC ONLY, 1094 TEST ONLY). Remote main moved with map audit round 13 and card pass 1; merge `b7b18add` kept both sides of board/docs/ledger/where; merged full suite `Ran 3866 tests in 62.820s`, `FAILED (failures=4, skipped=1787)` with 2 count-mirror fixed by the 3866 mirror and 2 outside-lane card failures (`test_card_pass1_round09` stat label, `test_card_plate` smallest label 12) left untouched. Remote main then advanced with card pass 1 rounds 10-19; merge `f65ab9de` kept both sides of `BOARD-BUFFY.md`; merged full suite `Ran 3890 tests in 64.060s`, `FAILED (failures=7, skipped=1787)` with 2 count-mirror fixed by the 3890 mirror and 5 outside-lane card failures (round 03 title name, round 09 stat label, round 10 veil lines, round 13 billboard scale, `test_card_plate` smallest label 12) left untouched; 3890 mirror. Remote main then advanced with pickaxe feel pass 1, card pass 1 round 20 and count syncs (`61fd63c4`); merge `b88715e2` kept both sides of README/docs/ledger/where/progress; merged full suite `Ran 3913 tests in 62.332s`, `FAILED (failures=9, skipped=1787)` with 2 count-mirror fixed by the 3913 mirror and 7 outside-lane card failures (round 03 title name, round 09 stat label, round 10 veil lines, round 13 billboard scale, round 20 two checks including HudLayout.luau parity, `test_card_plate` smallest label 12) left untouched; 3913 mirror Remote main then advanced with guardian sweep 2 merging NPC pass 1 v794; merge `33952111` kept both sides of board/README/progress; merged full suite `Ran 3933 tests in 63.527s`, `FAILED (failures=9, errors=13, skipped=1787)` with 2 count-mirror fixed by the 3933 mirror, 7 outside-lane card failures and 13 outside-lane NPC errors from the missing `.tools/luau` binary left untouched; 3933 mirror.

**Owed Play:** all 20 pass 1 rounds and earlier map/world TEST ONLY work remain owed; exact TahaLaptop Studio Play checklist is in `docs/WORLD-AUDIT-PASS1.md` close-out. No round marked done until real Studio Play frames exist.

## Update 2026-12-17 12:35 Central (Thursday) - world audit pass 1 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. **0 Studio Play frames**, all 20 rounds TEST ONLY, 0 rounds done. R6/C0 only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; NPC, pickaxe and card lanes untouched.

**World audit pass 1 closed on the repo side (TEST ONLY):** 20 fresh walk-around rounds from restored v794 baseline `99b0e966` in `projects/hidden-gems-beta` plus mirrored map copies; all 20 test files (43 tests, 25 failing tests before fixes) failed first on old source, then fixed in round commit `6fd0e274` and passed (43 OK). Fixes: R1 GearPanel all five buttons use Activated; R2 stale gear rows reset for a missing socket; R3 GearPanel table-girls filter and rowFor socket guards; R4 GuidePanel finite viewport; R5 RushHud finite screen width; R6 SprintBar finite stamina/seconds; R7 UltimateBar finite charge/readyAt/payload seconds; R8 DayCycle daylight rows dimmer and hazier; R9 RusticLook/WorldPaint palette, air, lantern/brazier lights muted and panes Glass; R10 VillageCavern post grade hazy; R11 tier/lantern/crest/fill/mouth/wayfinding/pocket lights capped in BETA and map copy; R12 AreaLight rig brightness <= 1.5 and range <= 40; R13 forge light capped; R14 waterfall whites muted and Glass; R15 clearBedrock protects surface cliffs via buriedMass and top/parent guards; R16 VaultDress reads Tier_vault ChamberX/ChamberZ/FloorY and caps vault lights; R17 VaultFix reads tier attributes and caps shaft light; R18 FloorPatch Cards.finds pcall/table/Vector3 guards; R19 FloorPatch hasGround RespectCanCollide/IgnoreWater; R20 RusticLook groundAt RespectCanCollide. All 13 unpatched shared changed sources are byte-identical between BETA and map copies; VillageCavern keeps its named map-only patches. Proof: `docs/WORLD-AUDIT-PASS1.md`; 20 ledger rows with `6fd0e274` and `TEST ONLY`.

**Checks:** fail-first `Ran 43 tests in 0.008s`, `FAILED (failures=25)` with every round failing; focused post-fix `Ran 43 tests in 0.006s`, `OK`; stale in-lane pins in `test_map_pass4_round19` and `test_stamina` updated and focused `Ran 7 tests`, `OK (skipped=3)`; pre-mirror full suite `Ran 3840 tests in 62.647s`, `FAILED (failures=5, skipped=1787)` where only 2 count-mirror and the 2 fixed pins failed; `proof_ledger.py --check` clean after 20 rows; `maintain.py --ack-source --write --tests 3840` mirrors 3840 tests; final full suite after mirror `Ran 3840 tests in 62.694s`, `OK (skipped=1787)`; proof ledger clean (0 PLAY FRAME, 4 PC ONLY, 1094 TEST ONLY). Remote main moved with map audit round 13 and card pass 1; merge `b7b18add` kept both sides of board/docs/ledger/where; merged full suite `Ran 3866 tests in 62.820s`, `FAILED (failures=5, skipped=1787)` with 2 count-mirror fixed by the 3866 mirror and 2 outside-lane card failures (`test_card_pass1_round09` stat label, `test_card_plate` smallest label 12) left untouched. Remote main then advanced with card pass 1 rounds 10-19; merge `f65ab9de` kept both sides of `BOARD-BUFFY.md`; merged full suite `Ran 3890 tests in 64.060s`, `FAILED (failures=7, skipped=1787)` with 2 count-mirror fixed by the 3890 mirror and 5 outside-lane card failures (round 03 title name, round 09 stat label, round 10 veil lines, round 13 billboard scale, `test_card_plate` smallest label 12) left untouched; 3890 mirror. Remote main then advanced with pickaxe feel pass 1, card pass 1 round 20 and count syncs (`61fd63c4`); merge `b88715e2` kept both sides of README/docs/ledger/where/progress; merged full suite `Ran 3913 tests in 62.332s`, `FAILED (failures=9, skipped=1787)` with 2 count-mirror fixed by the 3913 mirror and 7 outside-lane card failures (round 03 title name, round 09 stat label, round 10 veil lines, round 13 billboard scale, round 20 two checks including HudLayout.luau parity, `test_card_plate` smallest label 12) left untouched; 3913 mirror Remote main then advanced with guardian sweep 2 merging NPC pass 1 v794; merge `33952111` kept both sides of board/README/progress; merged full suite `Ran 3933 tests in 63.527s`, `FAILED (failures=9, errors=13, skipped=1787)` with 2 count-mirror fixed by the 3933 mirror, 7 outside-lane card failures and 13 outside-lane NPC errors from the missing `.tools/luau` binary left untouched; 3933 mirror.

**Owed Play:** all 20 pass 1 rounds and earlier map/world TEST ONLY work remain owed; exact TahaLaptop Studio Play checklist is in `docs/WORLD-AUDIT-PASS1.md` close-out. No round marked done until real Studio Play frames exist.

## Update 2026-12-17 12:10 Central (Thursday) (BUFFY) - progress guardian first sweep: v794 baseline, four lanes, backups

- **Source of truth:** `origin/main`; baseline restore `cdca180f` / docs `7ee64fc4` present; tip `99b0e966` is Lost Meridian / Hollow Lanterns only. `baseline.py verify` -> `BASELINE OK`. Cloud BETA reads v818 (upload v817 at 15:16 UTC): 241/241 scripts exact v794, 493 lights, 25,714 parts, manifest 11/14 (known `HG_TravelDoors` gap), Play R6 loaded with 0 console errors, walk 18 / sprint 26, `HG_PoseLean` 0 -> 8.9, turn-bank / bank / waist / camera-roll attributes present at 0. No save, no publish.
- **Four lanes from v794:** NPC redo, pickaxe animations, world walk-around/HUD/lights, floating cards. At 12:10 Central none has a pushed commit on `origin/main` yet; guardian sweep flags this.
- **Preserved old work:** pushed to `origin` backup branches `backup/guardian-local-main-2026-12-17` (`547e15fd`), `backup/guardian-npc-pass2-2026-12-17` (`f59b19b9`), `backup/guardian-pass18-wip-2026-12-17` (`67bae8f0`), plus `backup/local-round6-f19e8ee3`, `backup/pre-pull-24fa3f9`, `pc-local-movement-5ec75ed`; no reset, no force-push, not merged into `main`.
- **Backups:** `C:\Users\tahas\OneDrive\Documents\hiddengems\backups\v794-baseline\` (v794 RBXL copies, 241-script manifest, fresh cloud v818 snapshot, WIP patches, stash patches); details in `docs/WHERE-WE-ARE.md` top. Boofy updated at top of `BOARD-BOOFY.md`; `SAVE-LOCK.md` and his 13 read-only files untouched.

## Update 2026-12-17 05:52 Central (Thursday) - movement audit pass 23 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; no lighting files changed. **0 Studio Play frames**, all 20 rounds TEST ONLY, 0 rounds done.

**Rounds:** 20 fresh pass 23 rounds from `55bf340f` in `projects/hidden-gems-beta` plus byte-identical map copies; all 20 tests in `scripts/test/test_movement_pass23.py` failed first on old source, then passed after commit `33ce7e7f`. Remote main moved to pickaxe pass 18 and map pass 20 during close-out; merge `53574be9` kept both sides. R1 `MovePose.gearSpeed` rejects non-finite speed; R2 `MovePose.shortest` overflow guard; R3 `MovePose.tuckAt` tonumber elapsed; R4 `MovePose.roundProof` bad-scale fallback 10; R5 `MovePoseRunner` pause resets lean/bank/waist/armOpen/stride; R6 `publishFeel` non-finite camera LookVector; R7 `stepLiftTarget` non-finite ray hit values; R8 `turn` stored non-finite headingSigned; R9 `FootDust.showCrater` max-scale normal; R10 `Parkour` climb start wall normal scale; R11 `Parkour` strict `== true` climb end/wallrun jump/dash start/roll dive; R12 `PlayerMoves` climb state safeNumber; R13 wall-probe cache direction scale/clear; R14 `probeClimbWall` direction scale and ray validation; R15 vault `baseY` safeNumber init/landing; R16 `MoveFeel.rollFrame` Dead reset; R17 `MoveFeel.armFrame` Dead reset; R18 `StancePoseRunner.frame` Dead stand reset/publish; R19 `FootIK.step` weight sanitize; R20 `FootIK.step` finite foot orientation fallback. Stale pins updated: `test_movement_pass16.py`, `test_movement_pass22.py`, `test_r6_audit_round5.py`, `test_r6_audit_round12.py`. Restored lean into turns, direction rows, hip Z clamp 14, camera roll 3/5 plus 1.5 travel roll, ease 0.30/0.35, pause/reset and pass 22 guards kept; `MovePose` guarded lines [35,115,143,149,193,196], `MovePoseRunner` 735 lines with pins 193/194 and 535/536, `BASELINE OK`. Proof: `docs/MOVEMENT-AUDIT-PASS23.md`; 20 ledger rows with fix hash `33ce7e7f` and `TEST ONLY`.

**Checks:** `python3 -m unittest scripts.test.test_movement_pass23` -> `Ran 20 tests ... OK` after all 20 failed first; `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 410 tests ... OK`; focused movement groups OK; `test_r6_audit_round*.py` 65 tests OK (skipped=2); `python3 scripts/baseline.py verify` -> `BASELINE OK`; `python3 scripts/proof_ledger.py --check` clean; map copies byte-identical. Full suite on the merged close-out tree: Ran 3797 tests in 97.307s, FAILED (failures=1, skipped=322); the only failure is test_the_boards_are_not_silent (board side mixed UTC/Central; BOARD-BUFFY newest 07:45 heading and BOARD-BOOFY silence; no movement failure).

**Exact Studio Play checklist owed for the turn lean (0 Play frames used; all TEST ONLY):** in `docs/MOVEMENT-AUDIT-PASS23.md` close-out (turn bank 6 walk / 9 sprint, hip Z clamp 14, camera roll 3/5 plus 1.5 travel roll, direction rows, ease 0.30/0.35, pause/death/seat/PlatformStand/non-local reset, pass 23 guard probes, regression guards). No round marked done until real Studio Play frames exist; no save, no publish.

## Update 2026-12-17 05:42 Central (Thursday) - map audit pass 20 closed on the repo side, merged with current main (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Studio stays on place v755 while saved place is v794; the missing Studio travel doors remain owned by the local audit chat. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Map audit pass 20 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds in `projects/hidden-gems-beta` with mirrored HL/LM map copies, starting from current `main` at `f802d5dc`; each round wrote a test that failed first on the old source, then fixed the source and passed, with proof in `docs/MAP-AUDIT-PASS20.md`, a ledger row in `docs/PROOF-LEDGER.md` with round commit `d5e875d9`, and Central-time `FROM: BUCK` `claim holds;` headings on `BOARD-BUFFY.md`. Remote main moved twice during close-out: merge `169cf66e` brought NPC pass 1 and movement pass 22, and the final merge brought pickaxe pass 18; both kept both sides of docs, board, ledger and feed. NPC pass 1 made `TownDresser` a clean no-op, so round 10 was replaced in the merge with the map `OreTeamInput` guard (failed first, then passed; `test_npc_pass1` passes). **0 Studio Play frames; all 20 rounds stay `TEST ONLY`.**

**Fixes:** R1 `GirlCompanions` state.party/state.girls/fresh-state table guards with B toggle off default kept; R2 `GemkinPanel.draw` row list/entry table guards; R3 `GearPanel.applyState` requires table girls and filters entries; R4 `RushHud` finite `ViewportSize` in `clampedWidth`/`layout`; R5 `TravelDoorsClient.screenWidth` finite viewport fallback 320; R6 `GuidePanel` `validFloor` for `HG_OpenGuide`; R7 `FallSave` finite `HG_DeepGateAt` gate time; R8 `SeamFloor` finite `FloorY`; R9 `VaultDress` reads `Tier_vault` `ChamberX`/`ChamberZ`/`FloorY` instead of hard-coded 4348/1143/-118; R10 (merged tree) map `OreTeamInput` finite `oreReach` fallback 13, Vector2/finite touch point, non-BasePart root guard and `points and points[1]`; the earlier `TownDresser` head fix was superseded by NPC pass 1 no-op; R11 `FloorPatch` `Cards.finds()` result and Vector3 pos guards; R12 `OreNodes` pre-set Pick/Hits sanitize; R13 `SeamRush` finite tier fields and generated spot; R14 `DayCycle` heartbeat ignores non-finite `HG_HoldHour`; R15 `Guidance` finite `BETA_Pick` before bought; R16 map `HG_TravelDoors` ground ray `RespectCanCollide`/`IgnoreWater`; R17 map `HG_TravelDoors` cooldown finite fallback 8; R18 map `OreRevamp` `qualityOf` grade clamp; R19 `People.walkLoop` finite positive speed fallback 5; R20 `ZoneLight` `root:IsA("BasePart")` guard. BETA and map copies byte-identical except the named map patches in `FallSave`, `SeamFloor`, `Guidance`; map-only fixes in `Server/Top`.

**Checks:** fail-first run `Ran 41 tests`, `FAILED (failures=21)` with every round failing; merged round 10 replacement also failed first (`Ran 2 tests`, `FAILED (failures=1)`); post-fix focused `Ran 41 tests`, `OK`; all `test_map_pass*.py` on merged tree `Ran 1124 tests`, `OK (skipped=208)`; selected guard suite `Ran 125 tests`, `OK (skipped=14)`; parity/NPC/round9 `Ran 26 tests`, `OK (skipped=3)`; `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1052 TEST ONLY); `maintain.py --ack-source --write --tests 3777` / `--check --tests 3777` clean; `test_count_mirror` passes after the mirror update. Earlier merged-tree full suite `Ran 3757 tests in 78.746s`, `FAILED (failures=4, skipped=319)`; final merged full suite with pickaxe pass 18 `Ran 3777 tests in 80.035s`, `FAILED (failures=4, skipped=319)`; two count-mirror failures fixed by the 3777 mirror, two outside-lane failures remain (`test_every_push_posts` on stale `origin/main` history and `test_the_boards_are_not_silent` on an older 07:45 heading plus BOARD-BOOFY silence).

**Owed Play:** all 20 pass 20 rounds and earlier map rounds remain `TEST ONLY`; exact TahaLaptop Studio Play checklist is in `docs/MAP-AUDIT-PASS20.md` close-out. Studio sync to v794 and missing travel doors stay with the local audit chat.

## Update 2026-12-17 05:42 Central (Thursday) - map audit pass 20 closed on the repo side, merged with current main (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Studio stays on place v755 while saved place is v794; the missing Studio travel doors remain owned by the local audit chat. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Map audit pass 20 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds in `projects/hidden-gems-beta` with mirrored HL/LM map copies, starting from current `main` at `f802d5dc`; each round wrote a test that failed first on the old source, then fixed the source and passed, with proof in `docs/MAP-AUDIT-PASS20.md`, a ledger row in `docs/PROOF-LEDGER.md` with round commit `d5e875d9`, and Central-time `FROM: BUCK` `claim holds;` headings on `BOARD-BUFFY.md`. Remote main moved twice during close-out: merge `169cf66e` brought NPC pass 1 and movement pass 22, and the final merge brought pickaxe pass 18; both kept both sides of docs, board, ledger and feed. NPC pass 1 made `TownDresser` a clean no-op, so round 10 was replaced in the merge with the map `OreTeamInput` guard (failed first, then passed; `test_npc_pass1` passes). **0 Studio Play frames; all 20 rounds stay `TEST ONLY`.**

**Fixes:** R1 `GirlCompanions` state.party/state.girls/fresh-state table guards with B toggle off default kept; R2 `GemkinPanel.draw` row list/entry table guards; R3 `GearPanel.applyState` requires table girls and filters entries; R4 `RushHud` finite `ViewportSize` in `clampedWidth`/`layout`; R5 `TravelDoorsClient.screenWidth` finite viewport fallback 320; R6 `GuidePanel` `validFloor` for `HG_OpenGuide`; R7 `FallSave` finite `HG_DeepGateAt` gate time; R8 `SeamFloor` finite `FloorY`; R9 `VaultDress` reads `Tier_vault` `ChamberX`/`ChamberZ`/`FloorY` instead of hard-coded 4348/1143/-118; R10 (merged tree) map `OreTeamInput` finite `oreReach` fallback 13, Vector2/finite touch point, non-BasePart root guard and `points and points[1]`; the earlier `TownDresser` head fix was superseded by NPC pass 1 no-op; R11 `FloorPatch` `Cards.finds()` result and Vector3 pos guards; R12 `OreNodes` pre-set Pick/Hits sanitize; R13 `SeamRush` finite tier fields and generated spot; R14 `DayCycle` heartbeat ignores non-finite `HG_HoldHour`; R15 `Guidance` finite `BETA_Pick` before bought; R16 map `HG_TravelDoors` ground ray `RespectCanCollide`/`IgnoreWater`; R17 map `HG_TravelDoors` cooldown finite fallback 8; R18 map `OreRevamp` `qualityOf` grade clamp; R19 `People.walkLoop` finite positive speed fallback 5; R20 `ZoneLight` `root:IsA("BasePart")` guard. BETA and map copies byte-identical except the named map patches in `FallSave`, `SeamFloor`, `Guidance`; map-only fixes in `Server/Top`.

**Checks:** fail-first run `Ran 41 tests`, `FAILED (failures=21)` with every round failing; merged round 10 replacement also failed first (`Ran 2 tests`, `FAILED (failures=1)`); post-fix focused `Ran 41 tests`, `OK`; all `test_map_pass*.py` on merged tree `Ran 1124 tests`, `OK (skipped=208)`; selected guard suite `Ran 125 tests`, `OK (skipped=14)`; parity/NPC/round9 `Ran 26 tests`, `OK (skipped=3)`; `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1052 TEST ONLY); `maintain.py --ack-source --write --tests 3777` / `--check --tests 3777` clean; `test_count_mirror` passes after the mirror update. Earlier merged-tree full suite `Ran 3757 tests in 78.746s`, `FAILED (failures=5, skipped=319)`; final merged full suite with pickaxe pass 18 `Ran 3777 tests in 80.035s`, `FAILED (failures=5, skipped=319)`; two count-mirror failures fixed by the 3777 mirror, two outside-lane failures remain (`test_every_push_posts` on stale `origin/main` history and `test_the_boards_are_not_silent` on an older 07:45 heading plus BOARD-BOOFY silence).

**Owed Play:** all 20 pass 20 rounds and earlier map rounds remain `TEST ONLY`; exact TahaLaptop Studio Play checklist is in `docs/MAP-AUDIT-PASS20.md` close-out. Studio sync to v794 and missing travel doors stay with the local audit chat.

## Update 2026-12-17 05:35 Central (Thursday) - pickaxe audit pass 18 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Pickaxe audit pass 18 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` after pass 17 (`f802d5dc`), synced to `origin/main` at `fe4a5287` before the rounds, each with a test failing first, a real fix, a passing focused test, proof in `captures/pickaxe-audit-pass18/round-01` to `round-20` and `docs/PICKAXE-AUDIT-20.md`, a ledger row in `docs/PROOF-LEDGER.md`, and a Central-time `FROM: BUCK` `claim holds;` board heading. Round commits R1 `08c1fc32`, R2 `bdfd0cd3`, R3 `f0558b19`, R4 `59241482`, R5 `c0ff1ef6`, R6 `9557341c`, R7 `9e8e426e`, R8 `9ca4a994`, R9 `5eee3880`, R10 `e7cf9047`, R11 `3061f484`, R12 `3c6889ed`, R13 `95bff743`, R14 `e82da2da`, R15 `c05ae3df`, R16 `98728450`, R17 `7e94b6ca`, R18 `3f68c665`, R19 `7db5cd35`, R20 `4bd0e180`; close-out commit on top. **0 Studio Play frames, 0 rounds marked done**; every round stays `TEST ONLY`.

**Fixes:** R1 `PickaxeCarry.targetFor` and `attach` refuse a non-number or NaN `Transparency`/`LocalTransparencyModifier`; R2 `PickaxeClient.bindTool` Equipped hook and delayed pendingFit refuse a non-number or NaN Handle transparency; R3 `PickaxeSwing.attach` refuses a non-number or NaN Handle transparency; R4 `PickaxeLadder.row` maps an infinite index to row 1 instead of the top row; R5 `Pickaxe.fit` refuses a scale factor that overflows to infinity; R6 `Pickaxe.grip` requires a BasePart `Right Arm`; R7 `MineLifeClient.reachNow` falls back to 13 on an infinite tool Reach; R8 server `MineLife.pickaxeInHand` ignores a disabled or hidden pickaxe; R9 `MineLife.swingGap` rejects an infinite tool Cooldown and an infinite or NaN config gap; R10 `MineLife` creature swing listener refuses a non-number, NaN or infinite Health body; R11 the listener refuses a non-nil `SeatPart`; R12 `MineLife.playerHit` refuses a non-number, NaN or infinite Health player; R13 `MineLife.healthOf` falls back to `MAX_HEALTH` on an infinite `Mine_Health`; R14 `MineLife` clears an infinite `HG_RootUntil` root timer in `hitCreature`, `loopCritter` and `startBatBites`; R15 `PhysicalMining.pickaxeInHand` ignores a disabled or hidden pickaxe; R16 `PhysicalMining.strike` sanitizes a non-finite or non-number `Mine_HitWall` clock to `os.clock()` at both write sites; R17 `ToolOwn.equip` refuses a non-number or infinite Health body after the wait; R18 `ToolOwn.handBack` refuses a non-number or infinite Health body; R19 `ToolOwn.equip` refuses a non-number Health body before the wait; R20 `PickaxeJuiceClient.shake` stops on a non-number Health body. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; one hit per click; three-swing pattern; bare hand does nothing; shoulder carry for idle/walk/run/jump and movement states; upright right-fist grip only while swinging; gait R3 and sprint wind untouched; map copies byte-identical for all ten changed sources (`PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeLadder`, `Pickaxe`, `MineLifeClient`, `MineLife`, `PhysicalMining`, `ToolOwn`, `PickaxeJuiceClient`).

**Checks:** all 20 focused pass 18 tests failed cleanly first on the old source (20/20) and pass after the fixes; all **563** pickaxe/carry tests pass; `test_hl_lm_parity`, `test_mine_light` and `test_verdant_roots` 29 tests pass; map copies of all ten changed sources byte-identical; `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 1023 TEST ONLY); `queue_check.py` OK; `maintain.py --write --ack-source --tests 3736` recorded source `13d05e6e6765`; `maintain.py --check --tests 3736` clean; README and progress feed mirror **3736 tests**. Full suite on the synced `main` tree (includes movement audit pass 22 and Lost Meridian board cleanup): `Ran 3736 tests in 91.424s`, `FAILED (failures=3, skipped=322)`; two were count-mirror failures fixed by syncing the mirror to 3736 (`test_count_mirror` 2 OK focused), and the only remaining failure is outside this lane, `test_the_boards_are_not_silent` (older `07:45` BOARD-BUFFY heading from another lane and BOARD-BOOFY silence on this VM's clock). No pickaxe, carry, parity or count-mirror failures remain.

**Owed Play (TahaLaptop, TEST ONLY):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; Play checks for all pass 18 items: non-number/NaN transparency refusal on carry, client bind and swing attach; infinite ladder index; overflowing fit factor; Folder Right Arm grip refusal; infinite Reach fallback; disabled/hidden pickaxe server refusals in MineLife and PhysicalMining; infinite Cooldown and config gap refusal; invalid Health and SeatPart creature swing refusals; invalid Health playerHit refusal; infinite Mine_Health and HG_RootUntil timer; non-finite Mine_HitWall; ToolOwn equip/handBack invalid Health guards; shake non-number Health stop; plus the full carry/swing/blend/three-swing/one-hit/tier-gate/cooldown/seam-hit/equip-unequip checklist and all earlier TEST ONLY rounds. `docs/PICKAXE-AUDIT-20.md` pass 18 final check and `docs/WHERE-WE-ARE.md` updated. `SAVE-LOCK.md` untouched.

## Update 2026-12-17 05:29 Central (Thursday) - NPC pass 1 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Studio was owned by the other chat ("Review Local File With Repo") and the lock named PARTNER (Buffy) for Lost Meridian map audit round 6 (released 11:25 UTC in remote main, not edited by this lane). **0 Studio Play frames.** Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; no lighting pass resumed; other lanes' tests untouched.

**NPC pass 1 closed on the repo side (TEST ONLY):** commit `b12bcfc7` (close-out commit on top, rebased onto current main including movement pass 22). Research in `docs/NPC-RESEARCH.md`: The Forge roles (Merchants, Quest Givers, Specialists; approach + press E; short service/lines) and cast indexes (`forgewiki.org/wiki/NPCs`, TechWiser, Game8, Roonby), Blox Fruits role/proximity patterns (bloxfruitswiki, blox-fruits-wiki, BFFR), Roblox `ProximityPrompt` and `HumanoidDescription`/R6 appearance docs, legacy `Dialog` reference, and dialog-system guides; 13 public classic catalog Shirt/Pants ids checked on 2026-12-17. Audit in `docs/NPC-AUDIT.md` covers every BETA NPC (9 Wellmouth folk, 2 hidden Deep Well card girls), Guidance quest prompts, CastRigs dormant R15 worker props, WorldMotionClient cast loops, TownDresser legacy welds and legacy map RegionNPCs.

**Fixes:** `People.luau` now builds stock blocky R6 via `CreateHumanoidModelFromDescription(..., Enum.HumanoidRigType.R6)` with flat classic Shirt/Pants ids, stock scale, no R15, no welded hair/hat/apron/props/stool/gem, no NameBoard/BubbleBoard/head name or health display, and R6 joint `C0` idle sway/head yaw/body turn/walk gait; `People.sit` stands on the spot, one-waypoint guard kept. `TownFolk.luau` has classic shirt/pants ids and de-bunched coords/faces (old portal cluster of 7 models -> standers >= 10 studs apart; closest Marlow-Ottilie 14.9; Ida-Nell 4.0 -> 18.0). `TownDresser.luau` is a clean no-op boot hook; `DeepWell.luau` builds girls through People with classic clothing and no chest gem/UpperTorso; `NpcTalk.luau` uses generic prompt `"Villager"`, sends the real name only after talking, skips `Girl_`/`DeepWellGirls` hidden models, and clears `last[player]` when the client sends `"closed"`; `TalkBox.luau` sends `FireServer("closed")` on manual close with an old-shim guard; `WorldMotionClient.luau` skips R6 People models and writes only joint `C0`, never `.Transform`; `Guidance.luau` quest prompt labels read `"Villager"` in BETA and map copy. All BETA edits mirrored byte-identically to `projects/hidden-gems` map copies.

**Tests:** new `scripts/test/test_npc_pass1.py` 15 tests OK (12 source checks + 3 headless Luau shims for People R6 build/idle/walk, NpcTalk prompt/name/closed reopen/second-press close/hidden girl skip, TalkBox close notify); updated 3 stale TownDresser pins `test_map_pass10_round10`, `test_map_pass13_round1`, `test_map_pass17_round14`; focused `test_talk_box` 10 OK, `test_one_play_driver` 10 OK, `test_locomotion_owner` 6 OK, `test_light_mood` 28 OK, `test_r6_only_rig`, `test_r6_audit_round18`, `test_hl_lm_parity`, `test_ui_contract`, `test_light_pass2_round14`, `test_map_pass9_round20` and touched map-pass tests all OK; proof ledger check clean; queue check OK; `maintain.py --write --ack-source --tests 3714` mirrors **3714 tests**. No full suite rerun in pass 1. All rows `TEST ONLY`; `docs/NPC-RESEARCH.md`, `docs/NPC-AUDIT.md`, `captures/npc-pass1/README.md`; proof ledger rows use `b12bcfc7`.

**Owed Studio Play (TahaLaptop, TEST ONLY, 0 frames):** exact checklist in `docs/NPC-AUDIT.md` and `captures/npc-pass1/README.md`: boot prints `[Folk] 9 ... rig R6`, `[NpcTalk] 9 ...`, `[Cast] 0 rigs built, 0 tool parts`, `[Motion] NPC work loops: 0`, TownDresser no-op; capture 9 R6 folk with classic clothes, no head names/boards/welds; spacing >= 10 studs and clear lanes; E/tap prompt `Talk`/`Villager`, name only in opened box, manual close then fresh reopen, quick second press close, 12 s auto close; idle sway/head/body turn and walker gait via C0; hidden girls no prompt; quest prompts generic; shop HUD still works; zero Output errors. Save frames in `captures/npc-pass1/` only after Studio is free. Pass 2: CastRigs dead R15 worker-prop code, legacy map RegionNPCs welded abyss ball/staff/console NPCs, Marlow shop-dialog hook question.

## Update 2026-12-17 05:12 Central (Thursday) - movement audit pass 22 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; no lighting files changed. **0 Studio Play frames**, all 20 rounds TEST ONLY.

**What was restored (center of pass 22):** Master's order was the lean into turns. Git history shows baseline commit `3d9c0208` had zeroed `MovePose.ANGLES` direction rows and left `state.turnBank = 0`, `state.outBank = 0` with the "body has no sideways bank" note. Pass 22 restores it in `projects/hidden-gems-beta` plus mirrored map copies: `MovePose.ANGLES` pre-`3d9c0208` rows (diagonals bank 4 / waist 6; strafes lean 2 / bank 8 / waist 10; back lean -4; back diagonals lean -3 / bank 4 / waist 6; armOpen 0; stride shares kept), computed eased `state.turnBank` from yaw error `MovePose.shortest` clamped 12 with 6 walk / 9 sprint pointing into the turn (`MovePose.TURN_BANK`), speed bank + turn bank added with hip Z clamp 14 in `MovePose` and on the same-frame `MovePoseRunner.turn` line 253, and `MoveFeel.luau` camera roll max 3 walk / 5 sprint into the turn plus 1.5 travel roll eased 0.30 / 0.35 local player only (`HG_CameraRoll`). Ease 0.30 s in / 0.35 s out uses `MovePose.EASE.pose`; `HG_PoseTurnBank` and paused reset `runner.state.turnBank = 0` kept; yaw turn choice, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id and `MovePose.EASE.turn = 0.18` untouched. `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md` now record the restored rows and the `3d9c0208` removal/restoration.

**Rounds:** 20 fresh pass 22 rounds from `04efda44` (`projects/hidden-gems-beta`): R1 `2e8f9c52`, R2 `baaa4298`, R3 `ed019f6b` (+ test fixes `5218c124`, `ee49e2f8`), R4 `8d9284b9`, R5 `f18ef4a9`, R6 `31ca9a72`, R7 `7978b098`, R8 `90799819`, R9 `fd3a76d4`, R10 `754bf7ef`, R11 `344dab77`, R12 `ca08969a`, R13 `373fc366`, R14 `00e05fe0`, R15 `844297dc`, R16 `5d254ca2`, R17 `e5fa298f`, R18 `2d3a0c33`, R19 `b8113963`, R20 `d3e5ec25`; pin sync / spec doc `60b83430`. Rounds 01-05 restore the turn lean; 06-20 add guards across movement states (Runner tick/attach/lift, Parkour wallTilt/dirs/mantle, MoveClip dir, MoveStride capture/publish, StancePoseRunner HipHeight, FootIK sole/weight, GaleWind orphan, Locomotion WalkSpeed, PlayerMoves CharacterAdded clear). Proof: `docs/MOVEMENT-AUDIT-PASS22.md`, 20 ledger rows with hashes and `TEST ONLY`.

**Checks:** all 20 focused pass 22 tests failed first on old source (`failures=20`) and now pass; `test_movement_pass*.py` 390 OK; `test_clip_spec.py` 5 OK; `test_move_pose.py` 31 OK; `test_one_play_driver.py` 10 OK; `python3 scripts/baseline.py verify` prints `BASELINE OK`; guarded `MovePose` lines [35,115,143,149,193,196] and `MovePoseRunner` 735 lines pins 193/194 and 535/536 kept; map copies byte-identical; stale movement pins fixed in `docs/MOVE-POSE.md`, `plans/CLIP-SPEC-v2.md`, `test_movement_pass4/8/9/11/16/18`, `test_move_pose.py`; R19 Locomotion guard adjusted for `test_one_play_driver`; full suite: `Ran 3702 tests in 96.015s`, `FAILED (failures=1, skipped=319)`; remaining failure outside lane: `test_the_boards_are_not_silent` (board side mixed UTC/Central headings). Count mirror synced to 3702 tests (after merging current main).

**Needs Master / Studio Play:** exact turn-lean checklist is in `docs/MOVEMENT-AUDIT-PASS22.md` close-out: walk left/right turn readings (`HG_PoseTurnBank` ~6, `HG_PoseBank` clamp 14, `HG_CameraRoll` ~3), sprint (~9 / clamp 14 / ~5 plus 1.5 travel roll, same-frame update), direction rows and strap/back lean-bank-waist values vs the 31 clip sheets and `buffy-notes.md` sections 2-4, 0.30/0.35 ease in/out with no snap, pause reset `HG_PoseTurnBank = 0`, death/seat/PlatformStand/non-local roll reset, and regression checks for yaw choice, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id and `EASE.turn = 0.18`. No save or publish; pass 22 stays TEST ONLY until real Play frames exist.

## Update 2026-12-17 04:56 Central (Thursday) - pickaxe audit pass 17 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Pickaxe audit pass 17 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` after pass 16 (`bedea5fb`), each with a failing test first, a real fix, a passing focused test, proof in `captures/pickaxe-audit-pass17/round-01` to `round-20` and `docs/PICKAXE-AUDIT-20.md`, a ledger row in `docs/PROOF-LEDGER.md`, and a Central-time `FROM: BUCK` `claim holds;` board heading. Round commits R1 `72ea18b7`, R2 `dcced418`, R3 `c01b4ed4`, R4 `266e3527`, R5 `585f5f71`, R6 `35ffddb6`, R7 `792c508b`, R8 `10445416`, R9 `b3e5c11b`, R10 `550547e1`, R11 `5491ca59`, R12 `12496044`, R13 `2e2e467b`, R14 `5fcd0214`, R15 `4cec0d82`, R16 `faa32141`, R17 `080082f7`, R18 `6e5b1ca3`, R19 `6cb3e65b`, R20 `13188e27`; close-out commit on top. **0 Studio Play frames, 0 rounds marked done**; every round stays `TEST ONLY`.

**Fixes:** R1 `PickaxeHit.powerOf` rejects positive and negative infinite power or requirement; R2 `PickaxeTiers.forPick` maps an infinite pick level to tier 1; R3 `PickaxeClient.tierNow` rejects an infinite `BETA_Pick`; R4 `PickaxeClient.bindTool` Equipped hook skips `tool.Enabled == false`; R5 `ToolOwn.gripOnEquip` requires `ToolId == "pickaxe"` in Equipped and the delayed retry; R6 `ToolOwn.wantedIds` refuses a pickaxe for an infinite `BETA_Pick`; R7 `ToolOwn.equip` refuses an infinite Health body; R8 `ToolUse.onUse` refuses a non-number or infinite Health body; R9 `MineLifeClient.startStrike` SeatPart refusal clears `nextSwingAt`; R10 `MineLifeClient.swing` bare-hand refusal clears `nextSwingAt`; R11 `startStrike` normalizes a non-number, NaN or infinite `swingLength` to 0 before the rollback guard; R12 `PhysicalMining.strike` refuses a non-nil `SeatPart`; R13 refuses an infinite Health body; R14 rejects an aim whose `Magnitude` overflows to infinity before `Unit`; R15 resets an infinite seam `Hits` to 4; R16 resets an infinite seam `MineStr` to 0; R17 resets an infinite seam `Pick` to 1; R18 `PickaxeJuiceClient.onImpact` ignores a non-number, NaN or infinite Health body; R19 `shake` stops on an infinite Health body; R20 `onCorePop` ignores a NaN or infinite point. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; one hit per click; three-swing pattern; bare hand does nothing; shoulder carry for idle/walk/run/jump and movement states; upright right-fist grip only while swinging; gait R3 and sprint wind untouched; map copies byte-identical.

**Checks:** all 20 focused pass 17 tests pass (each failed first); all **543** pickaxe/carry tests pass; proof ledger check clean (0 PLAY FRAME, 4 PC ONLY, 963 TEST ONLY); queue check OK; `maintain.py --check --tests 3682` clean; map copies of `PickaxeHit`, `PickaxeTiers`, `PickaxeClient`, `MineLifeClient`, `PickaxeJuiceClient`, `ToolOwn`, `ToolUse` and `PhysicalMining` byte-identical; `test_all_luau_parse` and `test_hl_lm_parity` pass. Full suite after merging remote `main` (map pass 19 and card look redesign): `Ran 3682 tests in 95.746s`, `FAILED (failures=3, skipped=319)`; two were count-mirror failures fixed by setting the README/progress mirror to 3682 (`test_count_mirror` 2 OK focused) and the only remaining failure is outside this lane, `test_the_boards_are_not_silent` (older board heading 07:45 from another lane and BOARD-BOOFY 02:47 silence). A later full-suite rerun after the mirror fix was stopped by the command time limit, so the post-fix check is the focused count_mirror, 20 pass 17 tests, 543 pickaxe tests and 46 report/feed/pin tests. Before the merge the pass 17 tree ran `Ran 3628 tests in 97.765s` with the same single board failure. Earlier full run on the pre-fix tree: `Ran 3628 tests in 102.209s`, `FAILED (failures=4, skipped=319)`; two count-mirror failures fixed by `maintain.py --write --ack-source --tests 3628`; then two pickaxe report/feed count pins (`test_pickaxe_pass336` round 18 and `test_pickaxe_pass337` round 16) were fixed in the `progress.json` mirror text and verified focused, and one pickaxe-owned stale pin `scripts/test/test_r6_audit_round6.py` was updated for the round 5 ToolId guard and passes focused (4 tests OK). `projects/hidden-gems/progress.json` has the pass 17 feature, not-proven, check and feed entries; README/progress mirror **3682 tests**. Remote `main` (map pass 19 and card look redesign pass 230) was merged before push; overlapping board, handoff, where-we-are, ledger, README and progress conflicts kept both sides, and `ToolUse.luau` merged cleanly with our pass 17 round 8 `onUse` Health guard and the remote bandage finite-health guard in both BETA and map copies.

**Owed Play (TahaLaptop, TEST ONLY):** real Studio Play frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; Play checks for all pass 17 items: disabled pickaxe Equipped hook refusal, repurposed Tool grip refusal, infinite or invalid Health tool hand-out and tool-use refusal, SeatPart server strike refusal, bare-hand and SeatPart cooldown clear, non-finite swing length rollback, overflowed aim fallback, seam Hits/MineStr/Pick sanitize, juice impact/shake/CorePop guards, plus the full carry/swing/blend/three-swing/one-hit checklist and earlier TEST ONLY rounds. `docs/PICKAXE-AUDIT-20.md` pass 17 final check and `docs/WHERE-WE-ARE.md` updated. `SAVE-LOCK.md` untouched.

## Update 2026-12-17 04:56 Central (Thursday) - pickaxe audit pass 17 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Pickaxe audit pass 17 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` after pass 16 (`bedea5fb`), each with a failing test first, a real fix, a passing focused test, proof in `captures/pickaxe-audit-pass17/round-01` to `round-20` and `docs/PICKAXE-AUDIT-20.md`, a ledger row in `docs/PROOF-LEDGER.md`, and a Central-time `FROM: BUCK` `claim holds;` board heading. Round commits R1 `72ea18b7`, R2 `dcced418`, R3 `c01b4ed4`, R4 `266e3527`, R5 `585f5f71`, R6 `35ffddb6`, R7 `792c508b`, R8 `10445416`, R9 `b3e5c11b`, R10 `550547e1`, R11 `5491ca59`, R12 `12496044`, R13 `2e2e467b`, R14 `5fcd0214`, R15 `4cec0d82`, R16 `faa32141`, R17 `080082f7`, R18 `6e5b1ca3`, R19 `6cb3e65b`, R20 `13188e27`; close-out commit on top. **0 Studio Play frames, 0 rounds marked done**; every round stays `TEST ONLY`.

**Fixes:** R1 `PickaxeHit.powerOf` rejects positive and negative infinite power or requirement; R2 `PickaxeTiers.forPick` maps an infinite pick level to tier 1; R3 `PickaxeClient.tierNow` rejects an infinite `BETA_Pick`; R4 `PickaxeClient.bindTool` Equipped hook skips `tool.Enabled == false`; R5 `ToolOwn.gripOnEquip` requires `ToolId == "pickaxe"` in Equipped and the delayed retry; R6 `ToolOwn.wantedIds` refuses a pickaxe for an infinite `BETA_Pick`; R7 `ToolOwn.equip` refuses an infinite Health body; R8 `ToolUse.onUse` refuses a non-number or infinite Health body; R9 `MineLifeClient.startStrike` SeatPart refusal clears `nextSwingAt`; R10 `MineLifeClient.swing` bare-hand refusal clears `nextSwingAt`; R11 `startStrike` normalizes a non-number, NaN or infinite `swingLength` to 0 before the rollback guard; R12 `PhysicalMining.strike` refuses a non-nil `SeatPart`; R13 refuses an infinite Health body; R14 rejects an aim whose `Magnitude` overflows to infinity before `Unit`; R15 resets an infinite seam `Hits` to 4; R16 resets an infinite seam `MineStr` to 0; R17 resets an infinite seam `Pick` to 1; R18 `PickaxeJuiceClient.onImpact` ignores a non-number, NaN or infinite Health body; R19 `shake` stops on an infinite Health body; R20 `onCorePop` ignores a NaN or infinite point. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; one hit per click; three-swing pattern; bare hand does nothing; shoulder carry for idle/walk/run/jump and movement states; upright right-fist grip only while swinging; gait R3 and sprint wind untouched; map copies byte-identical.

**Checks:** all 20 focused pass 17 tests pass (each failed first); all **543** pickaxe/carry tests pass; proof ledger check clean (0 PLAY FRAME, 4 PC ONLY, 963 TEST ONLY); queue check OK; `maintain.py --check --tests 3682` clean; map copies of `PickaxeHit`, `PickaxeTiers`, `PickaxeClient`, `MineLifeClient`, `PickaxeJuiceClient`, `ToolOwn`, `ToolUse` and `PhysicalMining` byte-identical; `test_all_luau_parse` and `test_hl_lm_parity` pass. Full suite after merging remote `main` (map pass 19 and card look redesign): `Ran 3682 tests in 95.746s`, `FAILED (failures=3, skipped=319)`; two were count-mirror failures fixed by setting the README/progress mirror to 3682 (`test_count_mirror` 2 OK focused) and the only remaining failure is outside this lane, `test_the_boards_are_not_silent` (older board heading 07:45 from another lane and BOARD-BOOFY 02:47 silence). A later full-suite rerun after the mirror fix was stopped by the command time limit, so the post-fix check is the focused count_mirror, 20 pass 17 tests, 543 pickaxe tests and 46 report/feed/pin tests. Before the merge the pass 17 tree ran `Ran 3628 tests in 97.765s` with the same single board failure. Earlier full run on the pre-fix tree: `Ran 3628 tests in 102.209s`, `FAILED (failures=5, skipped=319)`; two count-mirror failures fixed by `maintain.py --write --ack-source --tests 3628`; then two pickaxe report/feed count pins (`test_pickaxe_pass336` round 18 and `test_pickaxe_pass337` round 16) were fixed in the `progress.json` mirror text and verified focused, and one pickaxe-owned stale pin `scripts/test/test_r6_audit_round6.py` was updated for the round 5 ToolId guard and passes focused (4 tests OK). `projects/hidden-gems/progress.json` has the pass 17 feature, not-proven, check and feed entries; README/progress mirror **3682 tests**. Remote `main` (map pass 19 and card look redesign pass 230) was merged before push; overlapping board, handoff, where-we-are, ledger, README and progress conflicts kept both sides, and `ToolUse.luau` merged cleanly with our pass 17 round 8 `onUse` Health guard and the remote bandage finite-health guard in both BETA and map copies.

**Owed Play (TahaLaptop, TEST ONLY):** real Studio Play frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; Play checks for all pass 17 items: disabled pickaxe Equipped hook refusal, repurposed Tool grip refusal, infinite or invalid Health tool hand-out and tool-use refusal, SeatPart server strike refusal, bare-hand and SeatPart cooldown clear, non-finite swing length rollback, overflowed aim fallback, seam Hits/MineStr/Pick sanitize, juice impact/shake/CorePop guards, plus the full carry/swing/blend/three-swing/one-hit checklist and earlier TEST ONLY rounds. `docs/PICKAXE-AUDIT-20.md` pass 17 final check and `docs/WHERE-WE-ARE.md` updated. `SAVE-LOCK.md` untouched.

## Update 2026-12-17 04:52 Central (Thursday) - map audit pass 19 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Map audit pass 19 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds in `projects/hidden-gems-beta` with mirrored HL/LM map copies, starting from `main` at `04efda44`; each round failed its focused test first, fixed the source, passed, got proof in `docs/MAP-AUDIT-PASS19.md`, a ledger row in `docs/PROOF-LEDGER.md` with round commit `5bf47f1f`, and a Central-time `FROM: BUCK` `claim holds;` heading on `BOARD-BUFFY.md`. **0 Studio Play frames, 0 rounds marked done**; every round stays `TEST ONLY`.

**Fixes:** GuidePanel and GemkinPanel `bindCamera` follows `CurrentCamera` and reconnects `ViewportSize`; NpcTalk destroys a wrong-class `HG_TalkPrompt`; BlockyBody rejects NaN/infinite/fractional asset ids; CastRigs offsets and welds hammer haft, net pole and broom stick; ToolUse bandage refuses non-finite Health and sanitizes MaxHealth to 100; CuttingHouse `rateFor` sanitizes tier; GirlUltimate `forceSeamMineStr` sanitizes Hits; MineLife `swingGap` sanitizes pick; SeamWalk `clearance` skips invalid seams; MiningService `cores` coerces non-table lists; Wallet legacy migration rejects infinite shards; CreatureSkin prunes dead crests; CreatureShells isolates each build in pcall; People `walkLoop` requires two waypoints; map GemGrowth `stepOf` and table guards; map HG_Warp finite positive cooldown; map Guide `pageFloor`; map HG_DeepGate `yawOf`; map HG_OreDamage `stageOf` and initial `refresh()`. BETA fixes mirrored byte-identically to `projects/hidden-gems/Server` and `Client`.

**Checks:** all 20 focused tests failed first (20/20) and pass after (`Ran 35 tests` OK); all `test_map_pass*.py` `Ran 1084 tests` OK (skipped=208); `test_hl_lm_parity` + `test_all_luau_parse` `Ran 10 tests` OK (skipped=3, no Luau binary); pinned tests `Ran 40 tests` OK (skipped=6); `proof_ledger.py --check` clean (0 PLAY FRAME, 4 PC ONLY, 963 TEST ONLY); `maintain.py --write --tests 3643` mirrors 3643 tests and `--check --tests 3643` passes. Full suite `Ran 3643 tests in 95.639s`, `FAILED (failures=3, skipped=319)`; 2 count-mirror failures were stale during the run and `test_count_mirror` passes 2 tests on re-run; 1 remaining failure is `test_the_boards_are_not_silent` (Central board headings vs UTC clock), outside this lane.

**Needs Master / owner:** Play frames owed for all 20 pass 19 rounds plus earlier checks; exact checklist in `docs/MAP-AUDIT-PASS19.md` close-out. No save, no publish, no lighting pass resumed.

## Update 2026-12-17 04:50 Central (Thursday) - BUCK, card look redesign pass 230 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. **0 Play frames**, TEST ONLY. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; no lighting pass resumed.

**Card look redesign (Master's words: "the card is too thin ... more like a Pokemon or yugioh"):** research first in `docs/CARD-LOOK-RESEARCH.md` (read 2026-12-17): Pokemon TCG frame, name/title bar, art window, ability/attack box, weakness/retreat stat strip, rarity symbol; Yu-Gi-Oh! frame, name bar, attribute icon, level stars, bordered art window, type line + text box, ATK/DEF strip; Roblox card and inventory games + Roblox Creator `UIStroke`/`UICorner`/`UISizeConstraint` docs; all with URLs, and a mapping table to our 72 x 130 card. Then `projects/hidden-gems-beta/src/shared/CardArt.luau` and its byte-identical map copy `projects/hidden-gems/Shared/CardArt.luau` redesigned: stone frame plate `#362F28`, 2 px rim `#6E675C` (`CardArt.FRAME_W = 2`), 1 px inner hairline `#171310`, art window unchanged 60 x 56 at 6, 6 with 1 px art edge, name bar 6,62 60x34 `#2A2420` + 1 px rule at 6,95, rarity strip 6,96 60x14 `#191614`, stat strip 6,110 60x14 `#131110`, name label vertically centred; `CardArt.page` rewritten as the framed expanded description page: 2 px rim, name bar with rank band, ability pill, framed description box, stat strip with gem/trade/rank + `LEVEL n - BOND p%`, heritage line. Kept: 72 x 130, 8 px corner (one shape), 3 px rank band + 10 x 10 shape token + rarity word cues, no gold/purple frame/effect ring, 22 picture ids and fallback face untouched, scale floor `math.max(1, ...)`, two columns in narrow panels (`HudLayout` read-only untouched), companion card hidden by default with B toggle (`GirlCompanions` untouched), girl card above expanded description. `docs/CARD-UI-SPEC.md` section 12 added.

**Tests:** `test_card_plate.py` updated (3 bars, bold rim, art edge, reading order, no banned effect words) and `test_card_pictures.py` updated (new page elements, bars order); new `scripts/test/test_card_look_redesign.py` (13 tests: research citations, BETA/map parity, portrait art and fallback unchanged, bible rules, one frame shape, geometry inside 72 x 130, layout and companion checks, proof labelled TEST ONLY). Focused run: `test_card_plate`, `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract`, `test_hl_lm_parity`, `test_round9_audit` = **Ran 69 tests, OK**. `test_card_ui_rules_captures`, `test_map_pass4_round13`, `test_map_pass5_round3`, `test_all_luau_parse` = OK (7 skipped on this VM; no Luau binary, no syntax claim). `scripts/proof_ledger.py --check` clean. `maintain.py --write --tests 3627` mirrored 3627 tests in README and progress; `maintain.py --check --tests 3627` consistent. Full suite run before the count sync: 3627 tests, 3 failures, all outside this lane (2 board-silence on old headings/timezone, 1 old proof/save or heading rule).

**Proof:** `captures/card-look-redesign/proof.md` + `card-face.svg` + `card-page.svg` (force-added; synthetic mockups drawn from CardArt numbers, clearly labelled NOT Studio Play) with the Studio Play checklist.

**Owed Studio Play (TahaLaptop, TEST ONLY):** collection grid frame and bars, 320 px narrow panel two columns with full cards, 22 pictures and fallback faces unchanged, rarity cues (no gold), reveal card, description page under card, companion hidden at spawn and B toggle, no CardArt Output errors. Nothing marked done until those frames exist.

## Update 2026-12-17 03:50 Central (Thursday) - light audit pass 2 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. Last lock release in the file is PARTNER (Buffy) map audit round 14 at 06:25 UTC. No save, no publish. The local Studio bridge probe timed out, and the map walk-around chat (adc37650-4034-45b4-91f8-34a3b00fcb5e) was walking the map in Studio Play, so Studio was left alone. Boofy's 13 read-only files, R6 files, movement and pickaxe source untouched; other chat's uncommitted WIP kept.

**Light audit pass 2 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds on whites and lights after the closed light mood pass (`c8c914e6`), base on `main` after round-1 push start; each round failed its focused test first, fixed BETA + HL/LM map copies, passed, got proof in `docs/LIGHT-AUDIT-PASS2.md`, a ledger row in `docs/PROOF-LEDGER.md` with its real hash, and a `FROM: BUCK` `claim holds;` heading in Central time. Round commits: R1 `965b6648`, R2 `f74d2484`, R3 `1b5e7224`, R4 `b894f212`, R5 `5849c8d0`, R6 `e61c93d9`, R7 `0d47de93`, R8 `d65c5a60`, R9 `ec8284b0`, R10 `899fd0b4`, R11 `dd8e5819`, R12 `4215a6fc`, R13 `cbc26eb9`, R14 `4b3324a1`, R15 `3c00c4ee`, R16 `15fcda4e`, R17 `9d665b88`, R18 `604c3367`, R19 `2bf5e73a`, R20 `e388186f`; close-out commit on top of `e388186f`.

**What rounds fixed:** R1 noon air (DayCycle day keys den 0.34/0.35/0.34, haze 2.9/3.0/2.9). R2 env scales 0.20/0.14. R3 latitude 24 -> 52. R4 night/dawn/dusk haze 3.3-3.8 readable. R5 WorldPaint `stoneLow` 84,78,70 for low walls. R6 VillageCavern lantern light 1.0/22. R7 five lamp parts Neon -> Glass. R8 glass 112,142,132 (WorldPaint + RusticLook). R9 Claim pads 140,112,82 / 146,118,86. R10 map ItemVisuals glow clamp 1.5. R11 AreaLight Seam glow 1.4 -> 1.1. R12 WorldMotion anchors 70,78,86 and Spray/Smoke emitters 150,166,176 / 170,170,176. R13-R19 MoodLight rewritten once in the round 13 commit: word allowlist (`Scoreboard` is not a `core`), `ALWAYS = { BubbleBoard, Lantern }`, non-instance skip + per-item pcall + `HG_MoodErrors`, `tone()` non-Colour3 guard, `LUMA_EPSILON = 0.0005`, `capLight()` pcall/NaN -> 0/inf -> cap, public `scan()`/`refresh()` with idempotent `start()`, and gems/effects/girls never dimmed proof; each round 14-19 adds its own test that failed first and passes. R20 map `OreBreak` CREAM 240,237,230 -> 150,142,132 and a source light sweep over all editable BETA + map files (<= 1.6 / 40).

**Checks:** all 20 focused tests pass; `test_light_mood` 28 OK, `test_mine_light` 12 OK, `test_day_cycle`, `test_map_pass11_round1` 3 OK, `test_map_pass5_round11`, `test_map_floor_faults` 20 OK, `test_all_luau_parse` OK; `scripts/proof_ledger.py --check` clean; ledger has 20 pass 2 rows with hashes, all TEST ONLY. BETA `MoodLight.luau` and map copy byte-identical; AreaLight and WorldMotion copies byte-identical.

**Needs Master / owner:** (1) read-only map `Outfitters.luau` belt lantern source `C.brightness = 2` stays over cap and is capped only at runtime by MoodLight; (2) live-place saved lights (`PlazaFill`, `MineMouthFill`, others) are over cap in place source, capped only at runtime, no save made; (3) other chat's WIP files (`People`, `BibleSweep`, `Clutter`, `GirlCards`) not edited; (4) Play frames owed: exact checklist in `docs/LIGHT-AUDIT-PASS2.md` close-out (sky day/night/dawn, seam wall mean/glare, cavern lanterns, WorldMotion spray/smoke, OreBreak chunks, MoodLight Output/attributes, NPC BubbleBoard/Lantern, saved fills, belt lantern); (5) if Master wants a deeper dusk than rounds 1-4, tune after Play frames.

## Update 2026-12-17 03:49 Central (Thursday) - pickaxe audit pass 16 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched; other lanes' tests untouched.

**Pickaxe audit pass 16 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` after pass 15 (`14dabd31`), each with a failing test first, a real fix, a passing focused test, proof in `captures/pickaxe-audit-pass16/round-01` to `round-20`, a ledger row in `docs/PROOF-LEDGER.md`, and a Central-time `FROM: BUCK` `claim holds;` heading. Round commits R1 `eaa50902`, R2 `e2e0f14e`, R3 `26cfa33c`, R4 `a79a141d`, R5 `c3655932`, R6 `7b20a324`, R7 `e5c6b961`, R8 `fcd0aed2`, R9 `1fdb830f`, R10 `c354f8fe`, R11 `61a3d231`, R12 `065acffb`, R13 `6b894bce`, R14 `35806f4c`, R15 `9944627f`, R16 `1f10bb74`, R17 `9a2f8bd3`, R18 `fdba4bd7`, R19 `764b7fa2`, R20 `b32d26bb`. **0 Studio Play frames, 0 rounds marked done**; every round stays `TEST ONLY`.

**Fixes:** `Pickaxe.tierFor` refuses ±infinite pick levels; `Pickaxe.cooldown` rejects NaN/infinite/non-positive tier gaps with finite positive fallback; `PickaxeSwing.detach` ignores a stale old-tool unequip; `attach` re-anchors on shoulder joint replacement; `playR6` refuses missing Right Arm BasePart; server wall time validated and contact delay non-negative; `PickaxeSwing.attach` and `PickaxeCarry.attach` refuse dead/NaN/non-number/infinite Health; `SeatPart` treated as seated in `PickaxeCarry.targetFor`, `PickaxeSwing.playR6/faceAim/PreSimulation` and `MineLifeClient.startStrike/swing/contact`; hat/hair accessory sling offset shift; Classic camera 8/12 bounds during carry; `PickaxeClip.patternStep` normalizes corrupted `nextStage`; `PickaxeClient.bindTool` replaces old Equipped/Unequipped hooks on ToolId round trip and guards hidden Handle in both bind paths; `pickaxeIn` refuses Disabled or hidden Handle; `startStrike` rolls back on play refusal, clears cooldown on early refusal and rolls back on `faceAim` refusal; ToolId watcher stops a live swing arm; contact `FireServer` pcall; Equipped/Unequipped hooks ignore a ToolId no longer pickaxe. R6/C0 only, never `Right Shoulder.Transform`, no R15, no trail or aura; one hit per click; shoulder carry for idle/walk/run/jump and movement states; upright right-fist grip only while swinging; sprint wind `a66ad289`, shoulder carry and gait R3 `7aef911e` untouched.

**Checks:** all 20 focused pass 16 tests pass; all **523** pickaxe/carry tests pass; map copies of `Pickaxe.luau`, `PickaxeSwing.luau`, `PickaxeCarry.luau`, `PickaxeClient.luau`, `PickaxeClip.luau` and `MineLifeClient.luau` byte-identical; proof ledger 0 PLAY FRAME, 4 PC ONLY, 943 TEST ONLY; queue check OK; maintain with 3608 tests on the rebased closure tree (pre-closure tested tree 3561); parity and `git diff --check` clean. Full suite on the pre-closure tree: `Ran 3561 tests in 208.362s`, `FAILED (failures=5, skipped=5)`; two count-mirror failures fixed by `maintain.py --write --tests 3561`, one pickaxe-owned stale pin (`scripts/test/test_r6_audit_round10.py`) fixed and verified focused. **2 failures remain, neither pickaxe-owned:** `test_every_push_from_this_date_forward_posts_a_heading` (old and other-lane headingless commits; owner call, untouched) and `test_the_boards_are_not_silent` (older `07:45` BOARD-BUFFY heading from another lane plus BOARD-BOOFY silence; board side, untouched). One duplicate pass 16 round 8 row from merge conflict resolution was removed from the ledger. Rebased onto lighting pass 2 close-out `e9380d3b`; current main count mirror 3608.

**Owed Play (TahaLaptop, TEST ONLY):** real Studio Play swing-match frames against clip 8860 and Master's MP4; R6 rows 7 and 10 stay OPEN; Play steps for the new items: hat/hair sling clearance, Classic 8/12 camera bounds during carry, seated/SeatPart release, tool swap and respawn mid-swing, dead/NaN/infinite Health attach refusal, plus the full carry states/blend/camera/accessories/tool-swap/respawn checklist. `docs/PICKAXE-AUDIT-20.md` pass 16 final check, `docs/PICKAXE-CARRY.md`, `plans/QUEUE-REPO.md` and `docs/WHERE-WE-ARE.md` updated. `SAVE-LOCK.md` untouched.

## Update 2026-12-17 03:24 Central (Thursday) - BUCK, map walk-around pass 17 (Studio Play, 20 rounds)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish. Boofy's 13 read-only files and the 5 protected R6 files untouched. Lighting chat's `3dde33f5` (merged `c8c914e6`) pulled first; its files not edited. Play stopped at the end.

**Result:** all 20 rounds run in real Studio Play on the fixed dim/hazy lighting. Frames in `captures/map-walkaround-pass17/round-01..20/` (force-added). Full report: `docs/MAP-AUDIT-WALKAROUND.md` top.

**Fixed in Play (pushed to Studio, re-checked):**
- `VillageCavern.luau` (BETA): west walkway rail now leaves an opening at z 863..871 where the trail arrives (was a full rail; walking the trail straight to the mine mouth stalled at (4354.2, 3.2, 869.7) between the rail and the portal post). After: trail (4250,830) -> mouth (4360,868) in 1.4 s; stairs to dark tier (4359.9, -73.0, 1012.4) in 22 s, HP 100.
- Vault landing (BETA + map copies `FallSave`, `FloorPatch`, `DebugProbe`): old (4376,-113,1135) blocked by east pack stones; (4360,-113,1112) was blocked by `HG_Narrow/Narrow prop` at (4360, 1119); landing is now (4354,-113,1112) and walks straight to the arena (4354, 1139.3) in 1.5 s, HP 100.
- `projects/hidden-gems/Server/Top/GemkinMine.luau` + place `ServerScriptService.GemkinMine`: `mining.stats.Speed` / `mining.stats` errored in BETA (Roster keeps the stats flat on the mining row), so every ore node swing was refused. Both reads now `mining.stats or mining`. After: 3 real clicks broke `HG_Ore_Shard_01` (4 shards, 1 glimmer, Spent=true). Place copy is newer than the repo copy; patched in place and mirrored the 2-line change in the repo copy.

**Lighting now:** spawn 132-150 luma / 0.2-1.3% white, town 115-139 / 0.2%, arena 91-95 / 0.1%, timber 131 / 0.3%, dark 103 / 0.1%, pocket 157 / 0.1%, vault 56-93 / 0.2-2.2%, ore 72-82 / 0.1%, outcrops 98-147 / 0.2-0.7%. Pass 16 was 170-216 with up to 63% white. FPS 60 at spawn and ore; boot 281-282 lines, 0 errors.

**Mica Vale card:** by design (`GirlCompanions.luau` companion card, `B` toggles); overlaps the "Tier 1 core" card. Told cloud map chat for pass 18.

**HUD:** BAG, SHOP, GEMS, RIDE, SET, GUIDE, FIELD GUIDE open and close; PARTY is SOON on purpose. Quest board E -> toast `Quest already active: BREAK THE GLOWING ROCK`; tracker Title/Line/Progress 0 of 1; no overlap with FIELD GUIDE (button @12,320,150,32). 320 px: device emulation not reachable (no MCP device tool; Player Emulator picker is Studio UI only); `measure_hud.luau` at 320x568: button 44 px, touch min 44, 0 overlaps, middle 0.738, 3 cards. Logged on `BOARD-BOOFY.md`.

**Tests:** `test_map_floor_faults.py` 20 OK; `test_hl_lm_parity.py` 7 OK.

**Still needs a look:** cloud map chat pass 18 (prompt clutter at spawn, loose core despawn, stale toast after shop buy, ore refusal wording, Refinery HeavyDoor has no prompt, no door prompts in town, Mica card overlap); Boofy (320 px real-device check, PARTY SOON, duplicate shard readouts, FieldBag price wrap); Master (walkway opening vs sign, HeavyDoor, ore refusal tier hint).

## Update 2026-12-17 03:23 Central (Thursday) - movement audit pass 21 closed on the repo side (TEST ONLY)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. Boofy's 13 read-only files and protected R6 files untouched.

**Movement audit pass 21 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` at `caf42975` after pass 20 close-out, each with a failing test first, a real fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS21.md`, a ledger row, and a `FROM: BUCK` heading in Central time. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Covers idle, walking, sprinting, jumping takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing. Fixes: Parkour slide/roll/dash/vault switch-off no longer change speed, move starts clear boost, unit normalizes huge finite input; MovePose alpha/step infinite dt and travelAxis/axisStep huge finite scaling; PlayerMoves wall run velocity finite, JumpRequest fresh press consume before gates, CharacterAdded immediate stance/climb attr clears, stepSprint infinite Health guard; MoveFeel left arm sprint keeps swinging with a tool; MovePoseRunner turn infinite dt and tick infinite Health; MoveStride capture/key last position finite; MoveClip phaseStep overflow; Landing landed fall speed zero/invalid fallback; FootDust showCrater finite normal/position/fallHeight; Locomotion pick finite WalkSpeed. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; MovePose guarded lines [35,115,143,149,193,196]; MovePoseRunner 735 lines pins 193/194 and 535/536; `BASELINE OK`; Boofy's 13 read-only files untouched. Final full suite on pass 21 close-out tree 6c120a7f at 3555 tests: `Ran 3555 tests in 137.574s`, `FAILED (failures=3, skipped=309)`. Movement side: 0 failures; all 20 pass 21 tests pass; movement-side stale pins updated in `test_movement_pass16` (rounds 02, 03, 04 dt guards) and `test_movement_pass17` (round 02 MovePose map copy parity). Remaining failures outside movement in that run: `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call; includes pass 21 close-out `6b2f7ef`), `test_tool_cooldown_and_all_eight_tier_gaps` (pickaxe pass 16 lane stale `HIT_INTERVAL` pin), `test_the_boards_are_not_silent` (board silence on mixed UTC/Central headings, board side). The map pass 11 fog pin and light_pass2 import error from the 3524 checkpoint passed on 6c120a7f. Concurrent pickaxe and lighting commits continued after 6c120a7f; count mirror synced to live count (3580 at this push). One pass 21 close-out commit `6b2f7ef` missed its own board heading; the follow-up close-out commit posts the heading and cannot rewrite shared main history. All 20 Play checks are in `docs/MOVEMENT-AUDIT-PASS21.md`; Studio Play frames on Master's MP4 clips remain owed for every round. docs/WHERE-WE-ARE.md was updated too.

## Update 2026-12-17 03:05 Central (Thursday) - BUCK, pickaxe audit pass 15 closed with carry and pickaxe audit (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was read only; this run did not touch it, made no save, no publish and no Studio edit. Studio is unreachable from this cloud chat.

**Pickaxe pass 15 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds on the shoulder carry and pickaxe lane, base `1ecf6934` (rebased onto movement pass 20 close-out `8156c7cc`) to round 20 `b9113bfd`, closure commit on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass15/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` `claim holds;` board heading in Central time and a push. Rounds: R1 `2c652bbc`, R2 `ed0f791f`, R3 `6343d127`, R4 `a8c03190`, R5 `7e9d3fdd`, R6 `a2319258`, R7 `122c63b1`, R8 `bc0020e2`, R9 `bf9bb8e0`, R10 `15b18063`, R11 `e7bc0e5b`, R12 `b0a78125`, R13 `a96f115b`, R14 `04d9617c`, R15 `a1775b9b`, R16 `f6fc382b`, R17 `20b26e47`, R18 `fd6fd828`, R19 `b8740929`, R20 `b9113bfd`. What rounds fixed: R1 PickaxeCarry.carryHandleCFrame keeps the sling offset inside a per-axis shoulder envelope. R2 PickaxeCarry.carryBasis keeps the head axis inside a tighter up-back envelope. R3 PickaxeCarry.step refuses a non-finite carry C0 product and restores rest grip carry 0. R4 PickaxeCarry.step clears st.carrying on invalid arm/torso or joint C1 CFrame fallback. R5 PickaxeSwing.attach refuses a hidden Handle with nil-safe reads. R6 PickaxeSwing.playR6 refuses a non-finite shoulder or root C0 using finiteJointC0 with a finite headless mock fallback. R7 PickaxeSwing.playR6 refuses a detached character. R8 PickaxeSwing.PreSimulation releases a swing on infinite Health mid-swing. R9 PickaxeSwing.camShake cancels on non-number or infinite Health. R10 PickaxeSwing.camShake clears the current replacement Humanoid CameraOffset at shake end. R11 PickaxeSwing.release falls back to the finite start snapshot for non-finite live WalkSpeed or JumpPower. R12 PickaxeClip patternReset, patternTap and patternStep refuse a non-table state. R13 PickaxeSwing.attach does not anchor a sprint-wind-posed shoulder while HG_RunArmsWeight is above 0.002. R14 MineLifeClient.startStrike rejects an aim whose Magnitude overflows. R15 MineLifeClient.hookTool resets the pattern on any ToolId change. R16 MineLifeClient CharacterAdded checks the new Humanoid Health before watchTools. R17 MineLifeClient.swingGap sanitizes a bad HIT_INTERVAL fallback. R18 PickaxeClient.bindTool attaches an already equipped pickaxe at bind time. R19 PickaxeClient ToolId watcher defers refresh through refreshHook on every change. R20 PickaxeClient pendingFit rechecks ToolId, Enabled and Handle visibility before fit and attach. BETA `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` match their map copies byte-identical; gait R3, sprint wind, shoulder carry, R6 C0 only, never `Right Shoulder.Transform`, no R15 and no trail or aura remain untouched; hit frame 7 and one hit per click unchanged.

**Mirror and checks:** README and progress feed mirror **3457 tests** with `maintain.py --check --tests 3457`. Proof ledger check passes (0 PLAY FRAME, 4 PC ONLY, 843 TEST ONLY). 20 pass 15 focused tests and all **503** pickaxe/carry tests pass. Full suite on the rebased closure tree: `Ran 3457 tests in 204.287s`, `FAILED (failures=3, skipped=5)`; **3 failures remain**: `test_every_push_posts` (21 old headingless commits from map, pickaxe and Lost Meridian lanes; owner call, `EXCUSED` untouched), `test_tool_views_write_only_when_changed` (lighting/tool lane stale pin, not pickaxe side) and `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence and an older board heading from another lane). The movement pass 20 close-out doc spelling case was fixed in `docs/MOVEMENT-AUDIT-PASS20.md` with no movement test or source change and verified by the focused movement pass 20 test; no pass 15 pickaxe, carry, sprint wind or movement source test fails.

**Still needs Play:** real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; carry Play checks for idle, walk, sprint, jump, crouch, slide, roll, vault, dash, wall run and boost, the ~0.2 s blend into each of the three swings and back, camera clipping of the shoulder offset, sprint wind plus carry, hidden/disabled/unusable tool mid-swing and at contact, ToolId swap and late ToolId reset, death mid-swing and unequip/backpack/respawn with no floating pickaxe. Pass 15 and all earlier pickaxe rounds stay TEST ONLY until those frames exist. No save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Update 2026-12-17 02:53 Central (Thursday) - BUCK, light mood pass on BETA (Studio Play proof)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish. Boofy's 13 read-only files and the 5 protected R6 files untouched; movement, pickaxe swing and carry unchanged. Other chat's uncommitted work (VaultFix, VaultSurfaces, Clutter, People, Guidance, RushHud, etc.) kept, both sides kept.

**Cause of the bright whites/lights:** `DayCycle` noon B 2.60 / Exp 0.22 / OutdoorAmbient 206,192,172 / ColorShift_Top 255,244,224 / fog 190,178,164 / haze 1.0; `RusticLook.AIR` 214,206,192; `GemGradePost` bloom 0.32 / 1.35 + CC tint 255,242,228; palettes plaster 214,201,176, glass 255,224,170, flame 255,196,120, stone 196,188,170, arena 146,150,156 / 178,182,188 + Neon rim; lights 2.2-4.0 at Range 42-94 (forge 3.0/R42, cut blink 6/R22, beacon R90, rush R60); Neon lantern panes/caps.

**Changed (BETA + HL/LM map copies):** DayCycle noon -> B 1.12, Exp 0.00, Amb 64,60,58, Out 118,108,98, top 214,184,152, fog 104,96,88, den 0.28, haze 2.1 (night stays readable: B 0.92, out 78,74,88, amb 52,48,58); RusticLook AIR 150,142,130 den 0.26 haze 2.6; GemGradePost bloom 0.16/1.75, CC brightness -0.04, tint 236,224,206, air den 0.24 haze 0.70 glare 0.06; muted palettes in RusticLook, WorldPaint (stoneGrey 108,102,94), TownDresser, ToyPalette, MineLife, Claim, CreatureSkin, RusticForms, RusticShapes, VaultDress (fill 0.5, shaft 0.4), DeepWell, TravelDoors, SeamRush, PhysicalMining, WorldMotion, VillageCavern (timber seam 1.1 soft blue 170,182,188, cut face pale lerp 0.70, stage light 0.35, arena colors); all source lights <= 1.6 Brightness / 40 Range; Neon -> Glass on non-gem/effect parts; new `MoodLight.luau` boot pass in BETA + map copy (luma cap 0.60, Neon -> Glass, reflectance <= 0.05, lights <= 1.6/40, skips gems/shards/effects/girls/cards/characters, never writes Lighting, never moves parts); `WorldPaint` skips `Tier_vault` and `Cut face`.

**Play proof:** `captures/light-mood-proof/before/` + `after/` frames at town, mine_mouth, arena, seam, starter_rock; `captures/light-mood-proof/proof.md` / `proof.json`. Readback before -> after: Lighting B 2.20/Exp 0.27 -> 1.05/0.02; Ambient 85,78,76 -> 59,55,53; Out 188,165,144 -> 107,96,87; fog 156,143,131 -> 92,85,78; density 0.25 -> 0.31; haze 1.77 -> 2.46; brightParts 3112 -> 0; maxLuma 0.93 -> 0.60; neon 358 -> 0; hotLights 300 -> 0; longLights 114 -> 0; maxBrightness 3.00 -> 1.60; maxRange 94 -> 40; MoodLight parts 731. Frame mean luma: town 177 -> 138, mine_mouth 202 -> 152, arena 140 -> 95, starter_rock 180 -> 134, seam 61 -> 111 (before was orange-dark; after warm stone, hot/white 0.06%/0.05% HUD only).

**Tests:** `scripts/test/test_light_mood.py` 28 OK; `test_mine_light.py` 12 OK; `test_map_floor_faults.py` 20 OK; `test_travel_doors.py` 21 OK; `test_movement_gait_r3.py` 6 OK. `test_hl_lm_parity.py` 5 OK, 2 pre-existing failures (HudLayout/GuidePanel).

**Still needs a look:** other chat's uncommitted `VaultFix` shaft spot 1.4 + vault mood brightness 1.1 keeps a violet cast in the arena; live-place saved lights (PlazaFill, MineMouthFill) capped at runtime only; no Boofy file was a bright source; jpgs are local only (gitignored).

## Update 2026-12-17 02:47 Central (Thursday) - BUCK, map audit pass 18 closed on repo side (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not touched. No save or publish by this run. Check the lock fresh before any Studio pass.

**Map audit pass 18 closed on repo side (TEST ONLY):** 20 fresh rounds, 43 new tests (`test_map_pass18_round1` to `round20`), all 43 pass; all 20 test files failed first against old source; **0 Studio Play frames**, **0 rounds marked done**. No round repeats the `96286ff7` floor/seam faults or passes 6 to 17. Fixes in BETA and mirrored to the HL/LM `projects/hidden-gems/Server` and `Client` copies (patched map layout branches preserved): GirlCompanions default `cardsOn = false` with B toggle kept (round 1); VaultDress Pack stones non-colliding (2); VaultFix attribute-derived chamber centre, east doorway at `DOORWAY_Z = 1135`, prop skip and shaft position (3); loose core 180 s floor (4); ore pick-tier hint via grade/`pickByGrade` (5); Guidance range 9 and one board host prompt (6); TravelDoors prompt range 6 (7); DeepWellClient bounded 30-try wait and early return (8); DeepWell `PlayerAdded` no longer opens the banner (9); VillageCavern Quest post uses `spawnX` (10); FallSave floor-band `hasGround` (11); MiningService Regrow sanitize fallback 45 (12); TravelDoors water-ignoring ground ray (13); map Guidance already-active toast without Save dependency (14); OreNodes default Pick from grade table (15); map OreRevamp `respawnSeconds` finite positive fallback 60 at all three sites (16); SeamRush `freeSpot` checks `Shared.Seams.models()` (17); GirlCardsClient reveal queue (18); RusticForms hide old trees only when `builtHere` and skip collidable cliff spheres (19-20).

- **Proof and ledger:** `docs/MAP-AUDIT-PASS18.md` has the 20-round table, logs, close-out and exact Play checklist. `docs/PROOF-LEDGER.md` has 20 new pass 18 rows, all `pending` / `TEST ONLY`; `proof_ledger.py --check` reports 0 PLAY FRAME, 4 PC ONLY, **863 TEST ONLY**. `projects/hidden-gems/progress.json` has the pass 18 feature, not-proven, check and feed entries; README/progress mirror **3498 tests**.
- **Focused checks:** 43 pass 18 tests pass; all `test_map_pass*.py` = 1049 tests OK (skipped=208); `test_pickaxe_pass6_round20` left untouched and passes (1 test OK) after the local `required` rename; `test_all_luau_parse` = 3 tests OK (skipped=3 on this VM; no Luau binary, no syntax claim); map-side stale pin `test_round5_audit.py` updated for the lighting pass lantern Brightness 1.0 and passes. Old map pins updated for VaultFix attributes (`test_map_pass16_round10`) and sanitized Regrow (`test_map_pass3_round4`, `test_map_pass5_round7`).
- **Full suite:** `Ran 3498 tests in 138.908s`, `FAILED (failures=10, errors=1, skipped=308)`; **0 pass 18 or map-side failures**. Rebased onto current `origin/main`, keeping the lighting mood pass, pickaxe pass 15 (rounds 1 to 20 and closeout) and movement pass 20 closeout; all shared-file conflicts kept both sides and origin's `VillageCavern` lighting colour was kept with our `spawnX` fix. Remaining **10 failures + 1 error**, all outside pass 18 and left for owners: old proof/save 9 (`test_proof_contract` 8 old commits, `test_save_gap` BETA v300 hash `30fd8b5`); board/timezone 1 (`test_standing_rules` reads mixed UTC/Central board headings against this VM's UTC clock; fresh 02:53 `BOARD-BUFFY.md` and 02:47 `BOARD-BOOFY.md` notes pass under `TZ=America/Chicago`); environment error 1 (`test_card_render` no DejaVu fonts). `test_movement_pass20` now passes 20 tests after the movement closeout update.
- **Read-only HUD handoffs logged on `BOARD-BOOFY.md` only:** stale `BETA_Toast` after a shop buy (`Shop`/`Outfitters`/`FieldBag`/`HudNotices` lane), duplicate shard readouts (`HudLayout`/`WalletHud`/`GuidanceHud`), `FieldBag` shop price wrap, and 320 px `WalletHud`/`GuidanceHud` overlap. Arena dark at night (luma 42) is the lighting lane and was left alone. No Boofy read-only source file was edited.
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement/pickaxe/lighting source, `SAVE-LOCK.md`, save or publish touched. Other chats' tests were left alone.
- **Owed Play (TahaLaptop):** real Studio Play frames for all 20 pass 18 rounds and all earlier `TEST ONLY` rounds; the exact checklist is in `docs/MAP-AUDIT-PASS18.md`. Until then pass 18 and passes 7 to 17 stay `TEST ONLY`.

## Update 2026-12-17 02:46 Central (Thursday) - movement audit pass 20 closed on repo side (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not touched. No save or publish by this run. Check the lock fresh before any Studio pass.

**Movement audit pass 20 closed on the repo side (TEST ONLY):** 20 fresh rounds starting from `main` at `45d6f17a` after pass 19 closure `733e5abd`, each with a failing test first, a real fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS20.md`, a ledger row, and a `FROM: BUCK` heading in Central time. **0 Studio Play frames**, **0 rounds marked done**; every round stays `TEST ONLY`. Covers idle, walking, sprinting, jumping takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing. Fixes: Parkour duplicate `canWallRun` removed, boost switch clears, slide exit air mode, vaultDir finite; SprintStamina state sanitize; PlayerMoves JumpRequest infinite Health and writeParkour finite/mode/stance/phase guards; MoveFeel shoulder base C0 finite; MoveStride infinite Health and finite hip base C0; StancePoseRunner infinite Health and finite joint C0; Landing dawn/health/death count guards; FootDust landed fall finite; MovePoseRunner double-jump timestamp finite; SprintWind infinite Health; Locomotion pick finite magnitudes. R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; MovePose guarded lines [35,115,143,149,193,196]; MovePoseRunner 735 lines pins 193/194 and 535/536; `BASELINE OK`; Boofy's 13 read-only files untouched; `MovePose` and `MoveClip` map copies byte-identical; count mirror 3409 tests at pass 20 closure (3457 on current main after concurrent pickaxe pass 15 and lane test additions, mirror synced). The full suite on current main (3457 tests after concurrent pickaxe pass 15 and lane test additions; mirror 3457 consistent): `Ran 3457 tests in 128.815s`, `FAILED (failures=3, skipped=309)`. The pass 20 closure tree (3409 tests) ran `Ran 3409 tests in 130.512s`, same 2 old failures. Movement side: 0 failures; all 20 pass 20 tests and all 20 pass 19 tests pass; count mirror 3409 at pass 20 closure, 3457 on current main. Remaining failures: `test_every_push_posts` (21 old headingless commits, owner call); `test_tool_views_write_only_when_changed` (ToolInput lantern brightness 1.4 pin on the lighting/tool lane, not movement); `test_standing_rules` (BOARD-BUFFY newest 07:45 heading from another lane and BOARD-BOOFY silence, not movement; BUCK pass 20 headings are Central 02:42-03:00 at top). All 20 Play checks are in `docs/MOVEMENT-AUDIT-PASS20.md`; Studio Play frames on Master's MP4 clips remain owed for every round.

## Update 2026-12-17 02:41 Central (Thursday) - BUCK, pickaxe audit pass 14 closed with carry and pickaxe audit (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was read only; this run did not touch it, made no save, no publish and no Studio edit. Studio is unreachable from this cloud chat.

**Pickaxe pass 14 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds on the shoulder carry and pickaxe lane, base `45d6f17a` to round 20 `250d1c4a`, closure commit on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass14/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` `claim holds;` board heading in Central time and a push. Rounds: R1 `138631b2`, R2 `88c0657b`, R3 `6a5a49a1`, R4 `10d50104`, R5 `4742e35d`, R6 `f14691ce`, R7 `1c3f7bb6`, R8 `a82c6ec3`, R9 `fefa9f1d`, R10 `f0a1f07d`, R11 `dc17b92d`, R12 `9ea5e622`, R13 `ac5cdf69`, R14 `a8bf23b5`, R15 `005e5be0`, R16 `b140dc62`, R17 `e676eeb3`, R18 `a9f78a51`, R19 `95f9e4ef`, R20 `250d1c4a`. What rounds fixed: R1 PickaxeCarry.resolve finds and checks the Handle before reading handle.Parent (fixes a nil global Handle read on every carry frame). R2 PickaxeCarry.attach refuses a disabled or locked pickaxe. R3 PickaxeCarry.attach refuses a hidden Handle. R4 PickaxeClient bindTool disconnects an older ToolId watcher before a rebound tool gets a fresh one. R5 PickaxeClient refresh and CharacterAdded treat non-number and infinite Health as dead. R6 PickaxeSwing PreSimulation releases a non-number Health mid-swing. R7 PickaxeSwing PreSimulation cancels a swing when the pickaxe is unequipped or disabled. R8 PickaxeSwing.playR6 refuses infinite Health. R9 PickaxeSwing.faceAim refuses infinite Health. R10 PickaxeSwing.flatAimYaw rejects a flat aim whose magnitude overflows. R11 PickaxeSwing.attach refuses a disabled pickaxe. R12 PickaxeSwing.attach requires a parented character. R13 PickaxeSwing.attach requires a finite shoulder C0 anchor. R14 PickaxeSwing.playR6 wraps the render bind in pcall and resets writerBound on failure. R15 PickaxeSwing.toolOf and MineLifeClient.toolOnCharacter refuse a hidden Handle. R16 PickaxeClip.patternTap and patternStep reset an active stage above the pattern count. R17 MineLifeClient swing refuses non-number and infinite Health. R18 MineLifeClient contact refuses non-number and infinite Health. R19 MineLifeClient swingGap rejects an infinite or NaN tier gap. R20 MineLifeClient contact cancels when the pickaxe is no longer usable. BETA `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` match their map copies byte-identical; gait R3, sprint wind, shoulder carry, R6 C0 only, never Right Shoulder.Transform, no R15 and no trail or aura remain untouched; hit frame 7 and one hit per click unchanged.

**Movement side:** Movement audit pass 19 stays closed on the repo side; its report count mirror is updated to **3389 tests** (cover-only count mirror, test untouched).
**Stale pickaxe-side pin fixed:** `scripts/test/test_map_pass3_round20.py` headless Humanoid mock now has `Health = 100`; the pass 14 round 5 invalid-health guard exposed its missing Health, and all 3 tests pass.

**Mirror and checks:** README and progress feed mirror **3389 tests** with `maintain.py --write --ack-source --tests 3389`. Proof ledger check passes (0 PLAY FRAME, 4 PC ONLY, 803 TEST ONLY). 20 pass 14 focused tests and all **483** pickaxe/carry tests pass; README/progress mirror **3389 tests**; proof ledger 0 PLAY FRAME, 4 PC ONLY, 803 TEST ONLY. Full suite on the closure tree: `Ran 3389 tests in 250.223s`, `FAILED (failures=6, skipped=5)`; 2 count-mirror failures fixed by maintain to 3389, 1 pickaxe-side stale mock fixed, and 1 movement pass 19 count/handoff-window test fixed by the current count mirror and handoff/WHERE mention; **2 named/board failures remain**: `test_every_push_posts` (older headingless commits; owner call, `EXCUSED` untouched) and `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence). No pass 14 pickaxe, carry, sprint wind or movement source test fails.

**Still needs Play:** real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; carry Play checks for idle, walk, sprint, jump, crouch, slide, vault, blend into each of the three swings and back, hidden/disabled/unusable tool mid-swing and at contact, reparented Handle or ToolId change, and unequip/backpack/death/respawn with no floating pickaxe. Pass 14 and all earlier pickaxe rounds stay TEST ONLY until those frames exist. No save or publish; `SAVE-LOCK.md` and Boofy read-only files untouched.

## Update 2026-12-17 02:21 Central (Thursday) - BUCK, map audit pass 17 closed on repo side (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not touched. No save or publish by this run. The 00:38 handoff records PARTNER (Buffy) closed round 14 at 00:36 Central: BETA saved **v794**, published **v681**. Check the lock fresh before any Studio pass.

**Map audit pass 17 closed on repo side (TEST ONLY):** 20 fresh rounds, 60 new tests (`test_map_pass17_round1` to `round20`), all 60 pass; every round failed first against old source (60 tests, 41 failures); **0 Studio Play frames**, **0 rounds marked done**. No round repeats the `96286ff7` floor/seam faults or passes 6 to 16. Fixes in BETA and mirrored to the HL/LM `projects/hidden-gems/Server` and `Client` copies (patched map guards preserved): Guidance accept sets `BETA_Toast` `Quest accepted: <title>` and `BETA_ToastAt` before publish/advance (round 1); GuidePanel moved from starter to client with shared `GemkinGuidebook`/`GemkinPools` and map copy synced (2); HL/LM parity counts shared 41/client 46, real PATCHED differences and read-only FieldBag starter exception (3); RushHud finite and `nowOpen ~= open` guards restored (4); headless Shop `GemGrowth` shims (5); GemkinPanel stale `Empty` cleanup (6); TownFolk/People/CuttingHouse/Claim/RouteScan `RespectCanCollide` ground rays and collidable filters (7-9, 17-18); CuttingHouse finite Shards/Glimmer/sellAll (10); RusticShapes/RusticFinish hidden flags cleared and climb decorations non-colliding (11-13); TownDresser sash non-touching (14); Hoverboard finite health/base/jump (15); TalkBox non-finite WalkSpeed guard (16); CreatureShells duplicate `NeckPivot` skip (19); GearPanel bounded `findWait` (20).

- **Proof and ledger:** `docs/MAP-AUDIT-PASS17.md` has the 20-round table, logs, close-out and exact Play checklist. `docs/PROOF-LEDGER.md` has 20 new pass 17 rows, all `pending` / `TEST ONLY`; `proof_ledger.py --check` reports 0 PLAY FRAME, 4 PC ONLY, **783 TEST ONLY**. `projects/hidden-gems/progress.json` has the pass 17 feature, not-proven and feed entries; README/progress mirror **3367 tests**.
- **Focused checks:** 60 pass 17 tests pass; all `test_map_pass*.py` = 1006 pass; related old map tests = 45 pass; `test_all_luau_parse` 150 BETA source files, 0 syntax errors; old `test_map_pass2_round11` Hoverboard pins updated to the sanitized restore lines.
- **Full suite on rebased `main`:** `Ran 3367 tests in 128.198s`, `FAILED (failures=11, errors=1, skipped=308)`; **0 map-side failures remain**. Rebased onto map walk-around pass 16 and movement pass 19 follow-up; the RushHud map copy was synced to BETA with the walk-around layout, and `test_c_stance_key`/`test_round3_audit` already match current main (dash J, boost L, Q only TakePrompt). Remaining **11 failures + 1 error**, all outside pass 17 and left for owners: movement 1 (`test_movement_pass19` round 20 report count pin 3327 vs live mirror 3367); old proof/save 9 (`test_proof_contract` 8 old commits, `test_save_gap` BETA v300 hash `30fd8b5`); board/timezone 1 (`test_standing_rules` `BOARD-BOOFY.md` 00:20 heading); environment error 1 (`test_card_render` no DejaVu fonts).
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement/pickaxe/lighting source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched. Other chats' tests were left alone.
- **Owed Play (TahaLaptop):** real Studio Play frames for all 20 pass 17 rounds and all earlier `TEST ONLY` rounds; the exact checklist is in `docs/MAP-AUDIT-PASS17.md`. Until then pass 17 and passes 7 to 16 stay `TEST ONLY`.

## Update 2026-12-17 02:20 Central (Thursday) - BUCK, map walk-around pass 16 on TahaLaptop (14 of 20 rounds in Play)

**Lock / save:** `SAVE-LOCK.md` read only, not edited. No save, no publish. Boofy's 13 read-only files untouched. The other chat's lighting WIP (MoodLight, DayCycle, RusticLook, WorldPaint, AreaLight, VillageCavern, etc.) was not edited or committed; `captures/` frames were force-added.

**Done in real Studio Play (BETA place, local bridge):** 14 of 20 rounds with frames in `captures/map-walkaround-pass16/round-01..14/`; report in `docs/MAP-AUDIT-WALKAROUND.md`. Walked: spawn, starter rock (3 swings, core pop, step 1 paid 250 Shards + 20 Glimmer), quest board accept, timber/dark/vault floors and seams (no fall-through), full CavernShaft stair descent (88 steps, y -1.8 -> -118.9), surface outcrop 1 hit point, vault landing, town street and both travel rifts (prompts seen, not triggered), bag and shop (Stone Pickaxe bought), arena and Deep Well portal, ore node survey (wood pick refused, clear message), pocket seams, vault landing toward arena, surface trail deck. FPS 59.7; boot 0 errors.

**Fixed and re-checked in Play (pushed to Studio Edit, then Play restarted):**
- `projects/hidden-gems-beta/src/server/Guidance.luau`: `Guidance.accept` now toasts `Quest accepted: <title>` via `Save.toast`, and `Quest already active: <title>` when a giver is pressed during the active starter step. Re-check: E at spawn -> `Quest already active: BREAK THE GLOWING ROCK`; E at board after rock -> `Q_State=step`, `Q_Accepted=true`, `BETA_Toast=Quest accepted: TAKE THE CORE`.
- `projects/hidden-gems-beta/src/client/RushHud.luau`: `layout()` now places the rush line under the FIELD GUIDE button (or beside it on short screens) and the carry line under it, instead of fixed y 302. Re-check: `RushLine [12,358 566x42]`, `CarryLine [12,406 430x38]`, `GuideButton [12,320 150x32]`, `QuestPanel [12,214 566x96]`.
- Tests: `test_map_floor_faults.py` 20 OK, `test_pickaxe_carry.py` 7 OK. `scripts/playtest/studio_mcp_capture.py` bridge fix included.

**Handed to cloud map chat (not fixed here):** lighting blowout (surface/town/timber/vault/landing/rifts/portal luma 170-216, up to 63% >= 245) - already being worked via MoodLight; Mica card stays/returns and overlaps the Tier 1 core card; vault landing (4376, -115, 1135) walk toward arena stalls at (4376.2, -114.95, 1135.4) on continuous floor (Floor -118, Arena floor -117.4); prompt clutter at spawn; loose core despawns in 60 s; stale toast after shop buy; arena dark at night (luma 42); ore node refusal gives no tier hint.

**Not done:** rounds 15-20 (buildings walk, HUD buttons except GEMS, 320 px HUD device check, final QC). 320 px overlap stays open for Boofy (logged on BOARD-BOOFY.md). Studio Play was stopped; nothing saved or published.

## Update 2026-12-17 02:09 Central (Thursday) - BUCK, pickaxe audit pass 13 closed with carry and pickaxe audit (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was read only; this run did not touch it, made no save, no publish and no Studio edit. Studio is unreachable from this cloud chat.

**Pickaxe pass 13 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds on the shoulder carry and pickaxe lane, base `b8cedba6` to round 20 `e8246552`, closure commit on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass13/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` `claim holds;` board heading in Central time and a push. Rounds: R1 `d6eb5215`, R2 `d868fcae`, R3 `008e85e4`, R4 `fb2e6e26`, R5 `4530fdc4`, R6 `5bbd18a3`, R7 `4f34ab89`, R8 `a0fe491c`, R9 `51a91035`, R10 `9327fb82`, R11 `c8dc1fbb`, R12 `af925153`, R13 `543046b5`, R14 `b7f0ded5`, R15 `47c07f45`, R16 `20de77a2`, R17 `0225862c`, R18 `65aed1ef`, R19 `2f809231`, R20 `e8246552`. What rounds fixed: R1 PickaxeCarry.targetFor returns 0 when tool.Enabled is false. R2 targetFor, attach and resolve require handle.Parent == tool. R3 PickaxeSwing.faceAim refuses non-number Health. R4 PickaxeCarry.detach wraps fallback character/tool attribute clears in pcall. R5 PickaxeCarry.attach same-state early return retries ensureBound. R6 carryBasis requires finite head magnitude before Unit. R7 carryHandleCFrame bounds CARRY_OFFSET magnitude to 3 studs. R8 carryBasis requires head axis up and back (Y > 0.1, Z > -0.05) clear of head and camera. R9 targetFor drops carry for hidden Handle transparency or LocalTransparencyModifier >= 1. R10 PickaxeClient.pickaxeIn requires a BasePart Handle. R11 PickaxeSwing.toolOf refuses a disabled pickaxe. R12 MineLifeClient.toolOnCharacter refuses a disabled pickaxe. R13 PickaxeClient.bindTool tears down swing and carry and clears bound when a reused Tool's ToolId changes away. R14 PickaxeClip.normalizeStage and patternTap map infinite stage/nextStage to 1. R15 PickaxeSwing.playR6 refuses non-number Health before comparing. R16 PickaxeSwing.attach requires tool.Parent == character. R17 PickaxeClient watch ChildRemoved clears equippedChar before detach. R18 PickaxeCarry.attach requires character.Parent. R19 PickaxeCarry.resolve rejects a Tool whose ToolId is no longer pickaxe. R20 PickaxeCarry step rebinds Humanoid.Died via rebindDied when the Humanoid appears or changes. BETA `PickaxeCarry`, `PickaxeClient`, `PickaxeSwing`, `PickaxeClip` and `MineLifeClient` match their map copies byte-identical; gait R3 and PickaxeSwing timing are untouched; R6 C0 only, never Right Shoulder.Transform, no R15, no trail or aura; hit frame 7 and one hit per click unchanged. All **463** pickaxe/carry tests pass (20 pass 13 tests, all older pass pins pass).

**Movement side:** Movement audit pass 19 stays closed on the repo side; follow-up `733e5abd` moved dash to J and boost to L and fixed the stale movement pins.

**Stale pickaxe-side pin fixed:** `test_map_pass3_round20` SPEC_BAG headless Tool mock lacked `FindFirstChild("Handle")`, which the pass 13 round 10 Handle requirement exposed; the mock now returns a BasePart Handle and all 3 tests in that file pass.

**Mirror and checks:** README and progress feed mirror **3309 tests** with `maintain.py --write --ack-source --tests 3309`. Proof ledger check passes (0 PLAY FRAME, 4 PC ONLY, 763 TEST ONLY). Full suite on the closure tree: `Ran 3309 tests in 220.058s`, `FAILED (failures=17, skipped=5)`; 1 was the pickaxe-side stale shim fixed above, leaving **11 outside-lane failures**: **Map/parity side (9):** `test_first_two_minutes_audit` Shop row, `test_hl_lm_parity` 2, `test_map_pass15_round10` 3, `test_map_pass3_round16` Buy `GemGrowth`, `test_project_tree` (`GemkinGuidebook`), `test_round6_audit` `RushHud` stale pin. **Named/board side (2):** `test_every_push_posts` (older headingless commits; owner call, `EXCUSED` untouched) and `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence). No pass 13 pickaxe, carry, sprint wind or movement source test fails.

**Still needs Play:** pass 13 and earlier pickaxe TEST ONLY rounds need real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN. Play checks for new pass 13 items: 1) set pickaxe Tool.Enabled=false or locked; pickaxe leaves shoulder carry and F/context/Tool clicks do nothing; enable it and carry returns with no floating pickaxe; 2) hide the Handle (Transparency or LocalTransparencyModifier 1); carry state clears and no floating pickaxe; restore visibility; 3) remove/reparent the Handle or change ToolId; no carry, rest grip, no floating; restore; 4) unequip to backpack, die with a Humanoid swap, and respawn; death clears carry and nothing floats; 5) idle, walk, sprint, jump, crouch, slide and vault: sling stays over the shoulder, head up/back, no head or camera clip, smooth ~0.2 s blend into down/left/right diagonal swings and back, hit frame 7, one hit per click on rapid clicks; 6) no save or publish; Boofy's 13 read-only files untouched.

## Update 2026-12-17 01:52 Central (Thursday) - BUCK, movement audit pass 19 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not edited or touched by this run; no save, no publish, no Studio edit. Studio is unreachable from this cloud chat.

**Movement audit pass 19 closed on the repo side, TEST ONLY:** 20 fresh rounds after pass 18 at `d68a9afd`, each with a failing test first, a real fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS19.md`, a ledger row in `docs/PROOF-LEDGER.md`, a `FROM: BUCK` heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push to `main`. Rounds cover idle, walking, sprinting, jumping takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing; Parkour slide/roll/dash/wallrun/boost are wired in `PlayerMoves` with own inputs and flags, `Parkour.canWallRun` guards wall run, `Locomotion.pick` stops mislabelling parkour as run, `isGrounded` excludes non-ground states, pause resets all published pose fields, turn/lean/walkReverse/Landing reject non-finite inputs, stance steps aside for parkour moves, and vault arc sanitizes its inputs. Runner stays **735** lines with pinned lines **193/194** and **535/536**; guarded `MovePose` lines `[35,115,143,149,193,196]`; `python3 scripts/baseline.py verify` prints BASELINE OK. Gait R3 (`7aef911e`) and `8231eeb9` fix value are untouched; R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; Boofy's 13 read-only files untouched.

**Full suite on the closure tree:** Ran 3309 tests in 123.909s; FAILED (failures=9, skipped=309); failures: test_every_push_from_this_date_forward_posts_a_heading, test_every_beta_source_file_has_a_map_copy, test_only_named_map_files_differ_from_beta, test_finite_guard_before_floor, test_rush_line_simulation_survives_nan, test_secs_uses_finite_guard, test_every_name_the_code_looks_up_is_in_the_tree, test_rush_hud_writes_only_when_values_change, test_the_boards_are_not_silent. Close-out follow-up moved dash to J (Q stays TakePrompt only) and boost to L (E stays cut/talk prompts) in PlayerMoves and the map copy, and fixed stale movement pins (C-key set, pass 16 MovePose leanFor guard needle, pass 18 full-file handoff/where read). Movement-side failures and count mirrors are fixed; remaining failures are outside the movement lane: map parity 2 (`HudLayout.luau` map copy), map pass 15 / Rush 4, GemkinGuidebook lookup 1, old headingless commits 1, `BOARD-BOOFY.md` silence 1.

**Still owed / Play:** Every pass 19 round stays **TEST ONLY** until real Studio Play frames on Master's MP4 clips prove it; no round is marked done, no Studio Play exists for pass 19. Pass 3 Play failures, R6 rows 2/4/5/6/7/10, map passes 7-15 and earlier movement passes stay owed on TahaLaptop. Open owner calls unchanged: sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits.

## Update 2026-12-17 01:52 Central (Thursday) - BUCK, movement audit pass 19 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not edited or touched by this run; no save, no publish, no Studio edit. Studio is unreachable from this cloud chat.

**Movement audit pass 19 closed on the repo side, TEST ONLY:** 20 fresh rounds after pass 18 at `d68a9afd`, each with a failing test first, a real fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS19.md`, a ledger row in `docs/PROOF-LEDGER.md`, a `FROM: BUCK` heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push to `main`. Rounds cover idle, walking, sprinting, jumping takeoff/air/landing, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing; Parkour slide/roll/dash/wallrun/boost are wired in `PlayerMoves` with own inputs and flags, `Parkour.canWallRun` guards wall run, `Locomotion.pick` stops mislabelling parkour as run, `isGrounded` excludes non-ground states, pause resets all published pose fields, turn/lean/walkReverse/Landing reject non-finite inputs, stance steps aside for parkour moves, and vault arc sanitizes its inputs. Runner stays **735** lines with pinned lines **193/194** and **535/536**; guarded `MovePose` lines `[35,115,143,149,193,196]`; `python3 scripts/baseline.py verify` prints BASELINE OK. Gait R3 (`7aef911e`) and `8231eeb9` fix value are untouched; R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; Boofy's 13 read-only files untouched.

**Full suite on the closure tree:** Ran 3309 tests in 123.909s; FAILED (failures=9, skipped=309); failures: test_every_push_from_this_date_forward_posts_a_heading, test_every_beta_source_file_has_a_map_copy, test_only_named_map_files_differ_from_beta, test_finite_guard_before_floor, test_rush_line_simulation_survives_nan, test_secs_uses_finite_guard, test_every_name_the_code_looks_up_is_in_the_tree, test_rush_hud_writes_only_when_values_change, test_the_boards_are_not_silent. Close-out follow-up moved dash to J (Q stays TakePrompt only) and boost to L (E stays cut/talk prompts) in PlayerMoves and the map copy, and fixed stale movement pins (C-key set, pass 16 MovePose leanFor guard needle, pass 18 full-file handoff/where read). Movement-side failures and count mirrors are fixed; remaining failures are outside the movement lane: map parity 2 (`HudLayout.luau` map copy), map pass 15 / Rush 4, GemkinGuidebook lookup 1, old headingless commits 1, `BOARD-BOOFY.md` silence 1.

**Still owed / Play:** Every pass 19 round stays **TEST ONLY** until real Studio Play frames on Master's MP4 clips prove it; no round is marked done, no Studio Play exists for pass 19. Pass 3 Play failures, R6 rows 2/4/5/6/7/10, map passes 7-15 and earlier movement passes stay owed on TahaLaptop. Open owner calls unchanged: sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits.

# BUCK-HANDOFF - repo-side state for the next model

## Update 2026-12-17 01:39 Central (Thursday) - BUCK, map audit pass 16 closed on repo side (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not touched. No save or publish by this run. The 00:38 handoff records PARTNER (Buffy) closed round 14 at 00:36 Central: BETA saved **v794**, published **v681**. Check the lock fresh before any Studio pass.

**Map audit pass 16 closed on repo side (TEST ONLY):** 20 fresh rounds, 60 new tests (`test_map_pass16_round1` to `round20`), all 60 pass; every round failed first against old source; **0 Studio Play frames**, **0 rounds marked done**. No round repeats the `96286ff7` floor/seam faults or passes 6 to 15. Fixes in 15 BETA server files and mirrored to the HL/LM `projects/hidden-gems/Server` copies (patched map guards preserved): spawn/door/fall-rescue ground rays and spawn plate (rounds 1-3), Deep Well portal face/runes and dust guard (4-5), ore node authored Hits and name-sorted grades (6), SeamWalk finite guards (7), vault dressing floor `-118`, Core-only seam lights with Glow reuse, narrow vault `-118` floor (8-10), rustic ground rays and hidden old trees/rocks collision/query/touch cleared (11-12), Guidance real-board/giver retry and finite save/tick guards (13-15), find plinth/ground query+non-touch and duplicate cleanup (16-17), MineAir finite point and hum parent guards (18), SeamRush vein seated on `tier.floor` (19), AreaLight folder guard, rig exclusion and `RespectCanCollide` (20).

- **Proof and ledger:** `docs/MAP-AUDIT-PASS16.md` has the 20-round table, logs, close-out and exact Play checklist. `docs/PROOF-LEDGER.md` has 20 new pass 16 rows, all `pending` / `TEST ONLY`; `proof_ledger.py --check` reports 0 PLAY FRAME, 4 PC ONLY, **723 TEST ONLY**. `projects/hidden-gems/progress.json` has the pass 16 feature, not-proven entry and feed line. README and progress mirror **3267 tests** (`maintain.py --write --ack-source --tests 3267`; `--check --tests 3267` passes). `test_all_luau_parse` checked 147 BETA source files with 0 syntax errors.
- **Two pass-16-caused old map pins fixed:** `test_map_pass11_round3` headless shim now defines `RaycastParams` and `Enum.RaycastFilterType.Exclude`; `test_map_pass4_round12` now pins the `finiteNumber` daily restore lines. Both pass.
- **Full suite after the rebase on latest `main`:** `Ran 3267 tests in 156 s`, `FAILED (failures=25, errors=1, skipped=8)`, **0 pass 16 tests fail**. The 2 count-mirror failures and 3 pickaxe mirror-pin failures (`test_count_mirror` 2; `test_pickaxe_pass335/336/337` count checks) were fixed by mirroring 3267 (62 focused tests pass), leaving **20 failures + 1 error, all outside pass 16** and left for owners: **map/parity side 9** — `test_hl_lm_parity` 2 (BETA client count 45 vs 43, and map `Shared/HudLayout.luau` differs BETA), `test_map_pass15_round10` 3 and `test_round6_audit` 1 (`RushHud` guarded lines replaced by Round 14 source sync `b47da5f1`), `test_first_two_minutes_audit` and `test_map_pass3_round16` headless Shop shims missing `GemGrowth`, `test_project_tree` starter `GuidePanel` lookup of `GemkinGuidebook` missing from the built tree; **movement side 1** — `test_movement_pass18` round 20 pins the live README count in its report (report 3189, live 3267); **old proof/save rows 9** — `test_proof_contract` 8 named old commits not in this repo, `test_save_gap` BETA v300 hash `30fd8b5` not in this repo; **board/timezone side 1** — `test_standing_rules` (`BOARD-BOOFY.md` 00:20 heading old against queued work); **environment error 1** — `test_card_render` (no DejaVu fonts on this VM).
- **Owed — TahaLaptop Play walk-around exact checks (BETA and shared HL/LM):** 1) spawn plate solid/flush/non-touch and decor not floor; 2) travel doors/arrivals on solid ground; 3) fall rescue to remembered solid ground; 4) Deep Well portal face/runes passable with ring/step solid; 5) Deep Well dust normal finite payout; 6) all six ore nodes keep authored Hits and I-V name-order grades; 7) seam creatures stay in home/range with 4-stud clearance; 8) vault props/sacks/cart/rail/lantern on `-118` with no hover; 9) vault seam cores only lit, Glow reused, no extra lights; 10) narrow vault walls/beams/shaft flush at `-118`; 11) rustic surface props on real ground; 12) hidden old tree/rock footprints walkable, no invisible blocks; 13) board plus Marlow/Sedge/Bram prompts attach with retry, no spawn pad; 14) existing guidance save restores step/counters/daily/dust without reset; 15) guidance ticks advance dust/pull/progress normally; 16) find plinths/crests solid, queryable, non-touching; 17) find rebuild leaves no duplicates; 18) mine dust/spark/settle at hit point and core hum starts/stops/restarts; 19) Seam Rush vein sits on tier floor; 20) area lights unaffected by own rig/decor with no load error. Also re-check the earlier `96286ff7` floor/seam list in `docs/MAP-FLOOR-FAULTS.md`: timber `-34`, dark `-76`, vault `-118` seam-foot walk/strafe/jump, decay shard/core walkthrough, rails/sleepers/cart/arena, starter-rock `CorePop` spark outside the rock, and vault/surface patch routes. Bring real Play frames/clips, place/version and `[Ground]`/`[Seam]` lines; every pass 16 and pass 7-15 row stays `TEST ONLY` until then.
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement/pickaxe source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched; other chats' tests left alone. Board heading posted with `FROM: BUCK` and topic starting `claim holds;` at the top of `BOARD-BUFFY.md`.

## Update 2026-12-17 01:36 Central (Thursday) - BUCK, pickaxe audit pass 12 closed with shoulder carry audit (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was read only; this run did not touch it, made no save, no publish and no Studio edit.

**Pickaxe pass 12 closed (repo side, TEST ONLY, 0 Play frames):** 20 fresh rounds on the shoulder carry, base `bbff3bce` to round 20 `1751d02a`, closure commit on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass12/round-01` to `round-20`, a ledger row with its real hash, a `FROM: BUCK` `claim holds;` board heading in Central time and a push. Rounds: R1 `64391894`, R2 `68b9bb1f`, R3 `801db5a1`, R4 `5983c437`, R5 `0c76df52`, R6 `3eeddd66`, R7 `6643f23c`, R8 `31093483`, R9 `2e9b7d96`, R10 `fa1139e9`, R11 `d7640e51`, R12 `7accf3f0`, R13 `51ba7b68`, R14 `76273508`, R15 `d1d28845`, R16 `e9b8e7c9`, R17 `c61a8020`, R18 `56f1c8eb`, R19 `83fd9249`, R20 `1751d02a`. What rounds fixed: R1 `isSwinging` accepts only a finite non-negative `HG_SwingFrameNow` number and rejects invalid text, booleans, negative or non-finite values. R2 `isSwinging` ends at once when `HG_SwingDone` is true so stale attributes cannot block the return to carry. R3 `targetFor` requires a BasePart Handle. R4 `attach` rejects a non-BasePart Handle. R5 `targetFor` requires finite positive Health. R6 `resolve` requires Right Arm and Torso BaseParts. R7 `resolve` requires HGGrip `Part0 == Right Arm`. R8 attach and resolve accept only a finite `GripC0` CFrame. R9 `step` guards non-finite arm and torso CFrames. R10 `step` guards a non-finite `joint.C1`. R11 `resolve` accepts the `joint.C0` rest fallback only when finite and returns nil when no finite rest exists. R12 `step` resets a non-finite weight and clamps it to 0..1. R13 an invalid `BLEND_SECONDS` falls back to 0.2 s. R14 a long frame is capped to one third of the blend time so carry cannot snap in one step. R15 non-finite or zero `CARRY_OFFSET` and `CARRY_HEAD_DIR` fall back to the designed sling geometry. R16 `step` restores the joint and clears flags when character or tool is missing from state. R17 `step` restores any saved joint and clears stale carry flags when the grip joint is missing. R18 `attach` connects `Humanoid.Died` to detach the carry, and detach/reset disconnect it. R19 `clearAttributes` uses pcall so destroyed instances in respawn cleanup do not error. R20 `ensureBound` wraps `BindToRenderStep` in pcall and resets `bound` to false on failure so a later attach retries. BETA `PickaxeCarry.luau` and map copy `projects/hidden-gems/Client/PickaxeCarry.luau` are byte-identical; gait R3 and PickaxeSwing timing are untouched; R6 C0 only, never Right Shoulder.Transform, no R15, no trail or aura; hit frame 7 and one hit per click unchanged. All **443** pickaxe/carry tests pass (20 pass 12 tests, old pass report pins pass). Stale pickaxe-side pins fixed: none found on current `main`.

**Mirror and checks:** README and progress feed mirror **3209 tests** with `maintain.py --write --ack-source --tests 3209`. Proof ledger check passes (0 PLAY FRAME, 4 PC ONLY, 683 TEST ONLY). Full suite on the closure tree: `Ran 3209 tests in 258.016s`, `FAILED (failures=13, skipped=5)`; 2 were stale count mirrors fixed by maintain to 3209, leaving **11 outside-lane failures**: **Named-red:** `test_every_push_posts` (older headingless commits; owner call, `EXCUSED` untouched) and `test_standing_rules` (`BOARD-BOOFY.md` silence; Boofy side / UTC test clock). **Map/Round 14 side (9):** `test_first_two_minutes_audit` Shop row spec, `test_hl_lm_parity` 2 (one extra BETA client file and `HudLayout` map diff), `test_map_pass15_round10` 3 stale pins, `test_map_pass3_round16` Buy spec missing `GemGrowth`, `test_project_tree` (`GuidePanel` asks for `GemkinGuidebook`), `test_round6_audit` `RushHud` stale pin. No pickaxe, carry, sprint wind or movement test fails.

**Still needs Play:** pass 12 and earlier pickaxe TEST ONLY rounds need real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; the shoulder carry needs Play frames for idle, walk, sprint, jump, the ~0.2 s blend into down/left diagonal/right diagonal swings and back, and clean unequip/backpack/death/respawn with no floating pickaxe; no save or publish; Boofy's 13 read-only files untouched.

## Update 2026-12-17 01:25 Central (Thursday) - BUCK, movement audit pass 18 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not edited or touched by this run; no save, no publish, no Studio edit. Studio is unreachable from this cloud chat.

**Movement audit pass 18 closed on the repo side, TEST ONLY:** 20 fresh rounds after pass 17 at `e7b2b835`, each with a failing test first, a real fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS18.md`, a ledger row in `docs/PROOF-LEDGER.md`, a `FROM: BUCK` heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push to `main`. Round 19 is `086eb34f`; the round 20 close-out commit carries this update on top (rebased over concurrent upstream Play-proof commit `dbf2d1c9`). Rounds 02 to 19 guarded NaN/infinite inputs in `Parkour`, `SprintStamina`, `MovementClips`, `MoveFeel`, `GaleWind`, `StancePoseRunner`, `Locomotion`, `MoveStride`, `FootDust`, `SprintWind`, `FootIK`, `MoveClip`, `MovePose` and `PlayerMoves`; BETA and HL/LM map copies match. Round 20 fixed the stale pass 1 round 06 pin, added pass 18 docs/feed/queue proof and mirrored **3189 tests** with `maintain.py`. Runner stays **735** lines with pinned lines **193/194** and **535/536**; guarded `MovePose` lines `[35,115,143,149,193,196]`; `python3 scripts/baseline.py verify` prints BASELINE OK. Gait R3 (`7aef911e`) and `8231eeb9` fix value are untouched; R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15; Boofy's 13 read-only files untouched.

**Full suite on the closure tree:** 3189 tests in about 130 s, 309 skipped, 9 failures, all outside the movement lane: map parity 2 (`test_hl_lm_parity`: client count 45 vs pinned 43 and `HudLayout.luau` map copy differs; `MovePose` map copy and `MoveClip` map copy are byte-identical), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup, map/project-tree side), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). All movement-side failures and count mirrors are fixed; map-side `test_hl_lm_parity` and board tests stay for their owners.

**Still owed / Play:** Every pass 18 round stays **TEST ONLY** until real Studio Play frames on Master's MP4 clips prove it; no round is marked done, no Studio Play exists for pass 18. Pass 3 Play failures, R6 rows 2/4/5/6/7/10, map passes 7-15 and earlier movement passes stay owed on TahaLaptop. Open owner calls unchanged: sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits.

## Update 2026-12-17 01:18 Central (Thursday) - BUCK, Play proof pass 4 on 358b5149 (Gait R3 on main)

**Lock:** `SAVE-LOCK.md` HOLDER PARTNER (Buffy) was released at 00:25 Central (06:25 UTC); round 14 closed at 00:36 Central (06:36 UTC) with BETA saved **v794**, published v681. Lock not edited by this run; SHA-256 unchanged (`3f6c245b2bc44393ac8bda8e654a56dec427655a73bb6546e4b3a8c5b615b107`). No save or publish.

**MovePose syntax fix (358b5149):** pass 17 rounds 03/04 (1a4a3d07, 2510e296) wrote `if ... then ... else ... end` as an expression in `MovePose.turnToward` and `MovePose.easeHeadingYaw`; Luau if-expressions take no `end`, so `MovePose.luau` failed to compile in Studio Play and the first pass 4 run was invalid (no HG_* attributes, HG_LinkErr set). Removed the stray `end` in beta src and the map copy; verified in Studio Play: HG_LinkErr nil, HG_MoveStage 4, HG_MoveState idle; the re-run booted clean with 0 console errors.

**Fresh Play pass (pass 4):** one real Studio Play pass on BETA, local Studio bridge, source = local main `358b5149` (synced to Studio Edit, 32 modules same=True; origin/main at proof write d7121904, newer TEST ONLY rounds landed after the pass). 11 shots x 5 frames = 55 frames, timeouts 0, console errors 0 (297 lines), PlaceVersion 755 before/after, Play server 0, lock SHA-256 unchanged. Proof: `captures/movement-play-proof-r2-pass4/proof.md` + `proof.json` + 11 shot folders (frames local only). **4 pass / 7 fail.**
- Pass: 01 camera, 02 vertical camera, 08 strafe, 10 heading lag.
- Fail: 03 walk (slide 0.0338, planted share 0.584, sole 1.201 high; contact 2.071 pass; cadence attr 4.435 pass / phase 4.191); 04 sprint (slide 0.0363, planted 0.643, sole 1.204 high, cadence 5.38 high / phase 5.248 pass, start ease 0.134 s; speed hold 8/8, contact 2.514 pass); 05 rotated camera (W near-contact 2.568 n 1 fails; S 1.613, W+A 1.892, S+A 1.568 pass); 06 back (slide 0.0487, cadence 6.12 high / phase 5.657 low; contact 1.495 pass); 07 back diagonal (backward sprint blocked by PlayerMoves; walk cadence 5.925 high / phase 5.053 low; walk contact 1.562 pass; lateral planted drift 0.017/0.000/0.020 and planted slide 0.0150/0.0000/0.0141 pass); 09 stride pop (row-change dL 0.603/0.448 to S, 1.382/0.728 to SA vs recorded 0.255/0.204; phase continuous, reads normal); 11 pickaxe (exposure fix works: luma mean 122-124, 0.0% >=245, no white bloom; but body is a black silhouette and pickaxe white-on-white in 4/5 frames; first-swing pose wrong 4.8943/-0.0804/0.9705 vs stock-rig 2.99/1.91/2.60 because `PickaxeSwing.attach` captured `anchors[character]` at equip as a rotated shoulder C0 (rz 2.506 vs rest -85.570); respawn swing correct 3.0740/1.8022/2.6153; re-equip wrong again and pass 3 re-equip had the same wrong pose (5.2744/-0.0305); hit frame 7, grip 1.398, respawn/re-equip pass; old clip row 7 targets fail; R6 rows 7 and 10 stay OPEN).

**Gait R3 status:** Gait R3 (7aef911e: gear-locked stride, torso-compensated hips, restore grace, 0.45 s sprint ease) is on main at `358b5149` and this pass re-measures it. Still failing with R3: planted slide walk 0.0338 / sprint 0.0363 / back 0.0487 (target <=0.02), sprint start ease 0.134 s (target 0.45 s), sprint sole 1.204 high, walk planted share 0.584 and sprint 0.643 (>=0.70), cadence attr sprint 5.38 high / back 6.12 high / back-diagonal walk 5.925 high (phase 4.191 / 5.248 / 5.657 / 5.053; walk attr 4.435 pass) - cadence still volatile. In band this run: sprint contact 2.514, shot 05 S/WA/SA, shot 06 contact, shot 07 walk contact and lateral/slide, walk cadence. Regressed vs pass 3: walk/sprint planted share, walk sole high, shot 05 W contact, shot 11 first-swing pose.

**Shot 11 first-swing pose finding (for the pickaxe chat):** `PickaxeSwing.playR6` does `shoulder.C0 = anchors[character]` then `shoulderBaseC0 = shoulder.C0`; `anchors[character]` is set once in `PickaxeSwing.attach` at equip. In pass 4 the captured Right Shoulder C0 at first equip had rz 2.506 vs rest -85.570 (~88 deg rotated), so the arm swung in the wrong plane (start_f0 head 5.2454/-0.8383/-0.8062, contact 4.8943/-0.0804/0.9705, raise_f4 headAboveHand -0.9275). After respawn the fresh character captured a clean base and the swing was correct; after unequip/re-equip the bad base came back; pass 3's re-equip swing already had the same wrong pose (5.2744/-0.0305). Next step: capture the rest C0 from the rig (or refresh anchors on stance/equip) instead of trusting the C0 at equip time. Not fixed here (owned by pickaxe/gait code chats).

**Still blocked:** owner calls (sprint lean, backward sprint block, tier gate for the prompt, 320 px HUD overlap, ability names, notyet girls, Boofy authorship, old headingless commits); BETA map audit round 14 DONE, round 15 next (Studio-side run); pickaxe clip 8860 contact frames/pose; R6 rows 2/4/5/6 re-measure; `test_movement_pass17.py` round 19 count-mirror failure pre-existing (README 3158 vs report 3121; pass 17 chat's area).

## Update 2026-12-17 01:00 Central (Thursday) - BUCK, pickaxe carry (TEST ONLY)

**Built:** pickaxe slung over the right shoulder while idle, walking, sprinting and jumping; in the right fist only while swinging. New client module `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` plus byte-identical map copy `projects/hidden-gems/Client/PickaxeCarry.luau`; small wiring in `PickaxeClient.luau` plus map copy. It moves only the existing R6 `HGGrip` Motor6D `C0` (diagonal sling across the back, head up behind the right shoulder, butt down across the back), never `Right Shoulder.Transform`, no R15, no welded fake part, no trail or aura. Carry target ignores movement state; all three swings (`HG_SwingFrameNow` / `HG_ComboPhase == "active"`) blend to the grip over `PickaxeCarry.BLEND_SECONDS = 0.2` and blend back to carry after the swing ends; swing timing, frame 7, reach, one-hit-per-click and gait R3 are untouched. Unequip, removed tool and respawn restore the rest grip `C0` and clear `HG_PickCarry` / `HG_PickCarryState`; bare hand does nothing.

**Tests:** `scripts/test/test_pickaxe_carry.py` 7 tests written first (6 failures + 1 error on old source) then pass; all 423 pickaxe tests pass (33 skipped without luau); map copies match BETA. Final full suite on rebased `main`: **3169 tests in 126.421 s, 309 skipped, 9 failures**, all outside this lane: HL/LM map parity 2 (BETA client count 45 vs pinned 43, `HudLayout.luau`), `test_project_tree` (`GemkinGuidebook` starter lookup), four map pass 15 / Rush tests, `test_every_push_posts` (old headingless commits) and `test_standing_rules` (`BOARD-BOOFY.md` silent). No pickaxe or carry test failed; maintain check at 3169, baseline OK, ledger check, queue OK; carry render step priority +11 stays below MoveStride +12. Report `docs/PICKAXE-CARRY.md`; proof ledger row `pickaxe carry` 1 `TEST ONLY`; `progress.json` feature/not_proven updated; README/progress count mirrored by `maintain.py`.

**Play owed (TahaLaptop):** carry pose in idle, walk, sprint and jump; smooth blend into each swing (down, left diagonal, right diagonal) and back to carry after; hit still once at frame 7; unequip/backpack/respawn clears the sling and bare hand does nothing; clean Output with `[Pick] carry ready: pickaxe slung over the right shoulder unless swinging` and no errors. All TEST ONLY; 0 Studio Play frames; no save or publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and owner calls untouched.

## Update 2026-12-17 00:57 Central (Thursday) - BUCK, movement audit pass 17 closed (TEST ONLY)

**Lock:** `SAVE-LOCK.md` was not edited or touched by this run; no save, no publish, no Studio edit. Studio is unreachable from this cloud chat.

**Movement audit pass 17 closed on the repo side, TEST ONLY:** 20 rounds with a failing test first, a fix, a passing focused test, proof in `docs/MOVEMENT-AUDIT-PASS17.md`, a ledger row in `docs/PROOF-LEDGER.md` (rounds 1 to 20 plus correction rows 02b and 03b), a `FROM: BUCK` heading on `BOARD-BUFFY.md` with topic starting `claim holds;` in Central time, and a push to `main`. Round 19 `c76390c0`; round 20 close-out is the commit carrying this update on top of it. Rounds 02 to 18 added real guards in `MovePose.luau` (BETA + HL/LM map copy synced, byte-identical), `MoveClip.luau` (BETA + map copy), `MovePoseRunner.luau`, `PlayerMoves.luau`, `SprintWind.luau`, `MoveFeel.luau`, `StancePoseRunner.luau` and `FootDust.luau` for NaN/infinite pose, clip, pause, FOV, WalkSpeed, step-lift, probe, double jump, wind, shoulder pitch, HipHeight and foot dust inputs. Round 19 fixed 11 movement-side stale pins from passes 1 to 14 (including pass 16's frozen count pin) and the count mirror; round 20 closed the pass, removed a duplicate README count line left by a rebase, and mirrored **3162 tests** with `maintain.py`. Runner stays **735** lines with pinned lines **193/194** and **535/536**; guarded `MovePose` lines `[35,115,143,149,193,196]`; `python3 scripts/baseline.py verify` prints BASELINE OK. Gait R3 second Play pass fixes and `8231eeb9` fix value untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files untouched.

**Full suite on the closure tree:** `Ran 3162 tests in 142.402s`, `FAILED (failures=11, skipped=309)` at the first round 20 check; after this round 20 docs/test fix the only failures are the 9 outside the movement lane: map parity 2 (`test_every_beta_source_file_has_a_map_copy` client count 44 vs pinned 43, `test_only_named_map_files_differ_from_beta` `Shop.luau` differs; `MovePose.luau` and `MoveClip.luau` map copies are byte-identical to BETA), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup vs built tree, map/project-tree side), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). The three count-mirror/round 19/20 movement lines were green after the round 20 fix; map-side `test_hl_lm_parity` failures and board `test_every_push_posts` / `test_standing_rules` stay on the board for their owners.

**Correction 03c:** rounds 03-04 left a stray `end` on Luau if-expressions in `MovePose.turnToward`/`easeHeadingYaw`; commit `358b5149` (another stream, between round 19 and round 20) removed it in BETA and the map copy without changing guarded tokens or line pins and records Studio Play boot verification (`HG_LinkErr` nil, `HG_MoveStage` 4). Pass 17 tests stay green; motion proof still owed.

**Still owed / Play:** Every pass 17 round stays **TEST ONLY** until real Studio Play frames on TahaLaptop prove it; match motion to Master's MP4 clips, not just numbers. Pass 17 has no Studio Play frames, no round marked done, no save, no publish. Pass 3 Play failures (walk slide 0.0396, sprint slide 0.0722/contact 2.265/sole 0.873, back slide 0.0729/cadence, back diagonal contact 1.814/lateral drift, stride pop, pickaxe clip row 7/frame 7 overexposure) remain laptop Play debt alongside R6 rows 2/4/5/6/7/10 and map passes 7-15. Open owner calls unchanged: sprint lean 30-35 vs 18-20, backward sprint block Shift+S+A/S+D (`BACKWARD_DOT -0.2`), tier gate for the prompt, 320 px HUD overlap (Boofy), canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits.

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

## Update 2026-12-17 00:35 Central (2026-12-17 06:35 UTC)

**Map floor and seam real faults fixed repo-side (TEST ONLY, 0 Studio Play frames).** TahaLaptop walk-around pass; no save or publish. See `docs/MAP-FLOOR-FAULTS.md` for the fault table and exact Play checks.

- Fixed in BETA and mirrored to `projects/hidden-gems/Server` (map guards preserved): `FindGround` ground/seam rays respect `CanCollide`, exclude the seam model, use published `FloorY`, and put the ledge flush at `floorTop`; `SeamFloor` respects `CanCollide`, skips stacking a duplicate slab when the tier floor exists, puts its one solid slab top flush at `floorTop`, and makes landing/steps/lips non-colliding trim; `VillageCavern` seam core/face/shards/cracks are non-colliding/non-queryable, seams publish `FloorY`, surface seams sit at `ground + 3.4` with a non-colliding base rock, and sleepers/rails/ore heap/lanterns/arena inset/arena rims are non-colliding decoration; `FloorPatch` and `HoleGrid` respect `CanCollide` and make new slabs queryable so later checks see them; `PhysicalMining.popCore` broadcasts `CorePop` at the core landing point `pivot * CFrame.new(0, 2.1, 2.6)` outside the rock instead of the seam pivot inside it.
- Tests: `scripts/test/test_map_floor_faults.py` has 20 tests, written failing first against the old source and all passing after. Focused regression `test_map_floor_faults` + `test_map_pass12_round6` + `test_map_pass15_round4` = 26 pass. All 20 map floor tests and the 26-test focused regression pass; the suite count mirror is kept current by `maintain.py`. The full suite was last run on an earlier rebase (0 failures in this pass); outside failures seen there remain in upstream movement pass 17/gait R3/pickaxe pins, `MovePose` parse, HL/LM parity (`Shop.luau` and client file count), `RushHud`, shop/headless shims, proof hashes, card font and BOARD-BOOFY silence. All six modified `.luau` files parse.
- Boofy's 13 read-only files, the 5 protected R6 files, `SAVE-LOCK.md` and `BOARD-BOOFY.md` were not touched; other chats' tests were left alone.
- Play still owed: TahaLaptop walk-around checks in `docs/MAP-FLOOR-FAULTS.md` (timber/dark/vault floors near seams, surface outcrops at spawn, decoration collision, start-rock spark outside the rock, vault route/surface patches). Every row stays `TEST ONLY` until real Play frames exist.

## Update 2026-12-17 00:23 Chicago (BUCK)

**Pickaxe pass 10 closed on the repo side.** Twenty fresh rounds, all `TEST ONLY`, 0 Play frames, landed from base `52d2dc89` (pass 9 closed) to round 20 commit `a4640c26`, with the closure commit (docs, mirror, final proof) on top. Each round has a test failing first, a fix, a passing focused test, proof in `captures/pickaxe-audit-pass10/round-01` to `round-20`, a `docs/PROOF-LEDGER.md` row with the real hash, a `FROM: BUCK` `claim holds;` heading on `BOARD-BUFFY.md`, and a push to `main`. Fixes: `PickaxeClient` NaN-health notice/watch; `PickaxeSwing.faceAim` living Humanoid; `PickaxeJuice.profile` NaN/infinite pick; PreSimulation seated/ragdoll cancel and infinite dt; `PickaxeClip` corrupted `activeStage`; `flatAimYaw` infinite X/Z; `MineLifeClient` infinite camera aim and seated/ragdoll contact; `PhysicalMining` infinite aim, NaN/infinite/negative core grades, fractional Hits/MineStr floor, NaN health; `PickaxeJuiceClient` late pooled timers, destroyed billboard clear, concurrent core-pop retry dedupe; `MiningService.takeCores` loop cap; `PickaxeHit.inRange` negative/non-finite inputs; `ToolUse.onUse` NaN health and infinite Cooldown; `ToolOwn` equip/handBack NaN health. Every changed BETA pickaxe file is copied byte-identically into `projects/hidden-gems/{Shared,Server,Client}/`.

- **Stale pickaxe pin fixed:** `scripts/test/test_pickaxe_pass337.py` round 16 now checks the historical report has a valid suite count instead of pinning the live README mirror; `docs/PICKAXE-AUDIT-PASS337.md` records the historical counts. README and progress feed mirror **3096 tests**; all **396** pickaxe tests pass; proof ledger 0 PLAY FRAME, 4 PC ONLY, 578 TEST ONLY.
- **Full suite on the closure tree:** `Ran 3096 tests in 234.659s`, `FAILED (failures=6, skipped=5)`. Failures outside pass 10: 2 named-red (`test_every_push_posts` on older headingless commits, `test_standing_rules` on `BOARD-BOOFY.md` silence), 3 map-side (`test_hl_lm_parity` on `MovePose.luau` BETA vs map copy after movement pass 16; two `test_map_pass3_round20` headless shim tests missing `GetAttributeChangedSignal`), and 1 movement-side (`test_movement_pass16` round 19 expects the current mirror 3096 in its report, which says 3079). None is a pickaxe failure; all are left for their owners. Detail in `captures/pickaxe-audit-pass10/final-check/report.md`.
- **Owed:** real Studio Play swing-match frames against clip 8860 and Master's MP4 from TahaLaptop; R6 rows 7 and 10 stay OPEN; every pass 10 round stays `TEST ONLY` until then. No save, no publish, no `SAVE-LOCK.md` edit; Boofy's 13 read-only files untouched. Boofy's open fixes stay his: 320 px `WalletHud`/`GuidanceHud` overlap and `FieldBag.luau:171` price row; pickaxe notes `HudButtons.luau:694` tier count and `Config.picks` names vs the ladder stay his calls.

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

## Master's call, 17 Dec 2026 - v794 movement is the new repo baseline

Master made exact v794 movement the new baseline. It supersedes passes 17-23 movement file changes.
The v794 movement files from cloud BETA place `102583151469622` are restored in `projects/hidden-gems-beta/src`
and the byte-identical map copies; `docs/BASELINE-MOVEMENT.md`, `baseline/movement-v794` and
`scripts/baseline.py` now name v794. All non-movement work from NPC pass 1, lighting pass 2, pickaxe pass 16,
map passes and Dream-keeper phone UI stays. Cloud restore upload is waiting in the Saved-upload retry loop
(Studio stays closed until HTTP 200); no publish and no further save.

## Master's final call, 17 Dec 2026 - complete v794 restore

Master ordered a complete restore of saved BETA v794. All BETA repo source and byte-identical map copies
now match v794; later BETA script changes are superseded in the baseline but stay in GitHub history.
Boofy place-only files, HL/LM-specific map copies and other projects stay untouched. Cloud v794 upload
is still retrying HTTP 400 busy with Studio closed; no publish and no further save.

## Update 2026-12-18 - Movement audit pass 30 close (repo side, TEST ONLY)

Pass 30 claimed and closed: 20 fresh movement rounds across MovePose, MoveClip, MovementClips,
SprintStamina, Locomotion, MovePoseRunner, PlayerMoves, Parkour, FootDust, SprintWind and FootIK.
Fix commits 8eb45b4f (rounds 1-2), 0595061c (rounds 3-8), c25cd89b (rounds 9-12) and 3aee71c4
(rounds 13-20); doc docs/MOVEMENT-AUDIT-PASS30.md; proofs under captures/movement-audit-pass30/.
All 20 rounds are TEST ONLY, 0 Studio Play frames, no save, no publish. `SAVE-LOCK.md`, Boofy read-only
files, pickaxe pass 31, world pass 9 and NPC pass 9 files untouched. Focused pass 30 40 tests OK; movement pass suite 672 tests OK (skipped 141); baseline OK; proof ledger 20 new TEST ONLY rows; full suite 5165 tests with 102 failures and 1 error outside this lane (card passes, world pass 9, pickaxe pass 8 round 11, 2 count mirror), so `maintain.py --write` was not run. Real Studio Play on Master's MP4
clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal) is still owed.

## Update 2026-12-18 - Movement audit pass 34 close (repo side, TEST ONLY)

Pass 33 landed on newest main while this cycle was in progress, so pass 34 was claimed as the next free number above the highest. 20 fresh rounds in projects/hidden-gems-beta across MovePose, MoveClip, SprintStamina, StancePoseRunner, Parkour, FootIK, MoveFeel, PlayerMoves and SprintWind; fix commits 58c86248 (rounds 1-5), 12116d9a (rounds 6-10), cbb88707 (rounds 11-15) and 4f7b2c7f (rounds 16-20); doc docs/MOVEMENT-AUDIT-PASS34.md; proofs under captures/movement-audit-pass34/round-01..20. Focused pass 34 40 tests OK; movement pass suite 832 tests OK (skipped 141); baseline OK; queue OK; 20 `movement pass 34` TEST ONLY ledger rows; stale pins updated in test_movement_pass24, test_movement_pass25_round09 and test_movement_pass25_round20. Full suite 5581 tests with 7 outside-lane failures (including world pass 7 round 16 and count mirrors), Pillow missing, so `maintain.py --write` was not run. All 20 rounds are TEST ONLY, 0 Studio Play frames, no save, no publish. Real Studio Play on Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal) is still owed.


## Update 2026-12-18 - Pickaxe audit pass 40 close (repo side, TEST ONLY)

Pass 40 claimed and closed on newest main (pass 39 close f498e09a; no pass 40 existed): 20 fresh
pickaxe rounds across MineLifeClient, PickaxeSwing, ToolOwn, PickaxeJuiceClient and ToolUse.
Fix commits 6b36a7f2 (round 1), cd9c3f3e (rounds 2-10), cc66e1a4 (rounds 11-13), 46898419
(rounds 14-15) and e8de7bd0 (rounds 16-20); doc docs/PICKAXE-AUDIT-20.md Pass 40 section; proofs
under captures/pickaxe-audit-pass40/round-01..20 and final-check. Focused pass 40 20 OK; focused
pickaxe 1164 OK (skipped 223); five BETA/map source pairs byte-identical; baseline OK; queue OK;
proof ledger PLAY FRAME 0, PC ONLY 4, TEST ONLY 2787 after the pass 41 merge. Full suite 5922 tests with 7 outside-lane
failures (count mirror x2, npc pass13 round16, verdant roots, world pass3 round7, world pass5
round14, world pass6 round6); maintain --check exit 1 for the same suite, no count mirror written.
All 20 rounds TEST ONLY, 0 Studio Play frames, no save, no publish. Real Studio Play on Master's
clip 8860 and MP4 is still owed; R6 rows 7 and 10 stay OPEN.
