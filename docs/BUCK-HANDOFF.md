# BUCK-HANDOFF - repo-side state for the next model

Updated 2026-12-16 20:34 Chicago (2026-12-17 02:34 UTC). Written by buck (Buffy) at a save point.

Read first: `BOARD-BUFFY.md` top, `SAVE-LOCK.md` header, `docs/CURRENT-STATE.md`, `docs/PROOF-LEDGER.md`.
BETA place 102583151469622 is saved at **v778** (map audit round 11, 01:39 UTC 17 Dec); Studio last answered Edit at PlaceVersion 755 on the 20:09 UTC probe. Published stays **v681**. `SAVE-ACKS.md` still has BETA **v757**; rows for v770, v772, v775, v777 and v778 wait on Studio confirmation. Suite on main: **2268 tests**, 2 known failures (`test_every_push_posts` older headingless commits, `test_standing_rules` BOARD-BOOFY silence).

## Landed since the 19:40 handoff, 16 Dec 2026 (verified on origin/main)

1. **Forge-style pickaxe hit** `e2e51918`: new `projects/hidden-gems-beta/src/shared/PickaxeHit.luau` (`inRange`, `powerMeets`, `canHit`); `PhysicalMining.strike` and `nearestSeam` use it. Reach 13, facing > 0.1, pick level vs seam `Pick` attribute, contact timing from `PickaxeClip` frame 7. Locked pose and grip untouched. Tests `test_pickaxe_forge_hit.py`. TEST ONLY; rows 7 and 10 stay OPEN until Play.
2. **Movement pass 6** `ea5c7d08`: `HG_PoseStride` eases from the camera-relative heading row; `HG_PoseSide` reads world forward with no camera so strafes read +1/-1; camera roll at the exact pole recorded only. `test_movement_pass6.py` (20 tests). TEST ONLY.
3. **Map audit pass 9** `2b1bb556`: 19 clear faults fixed in 15 beta source files (Save, DeepWellClient, NpcTalk, CuttingHouse, RushHud, WalletLogic, Hoverboard, FallSave, UltimateBar, Claim, DeepWell, TravelDoorsClient, ToolOwn, TalkBox), 19 new test files, 56 tests. Round 4 skipped (Boofy read-only WalletHud / GuidanceHud). 0 rounds done; every round needs Studio Play. Open: 320 px WalletHud/GuidanceHud overlap needs a Boofy decision.
4. **Day cycle test fix** `dda8c1ed`: DeepHall cave brightness moved 0.50 to 0.80 in `6d077724` (Hollow Lanterns round 3); test updated. Suite cleared back to the 2 known failures.
5. **Blocky body stale notes** `0f3ca222`: BlockyLook comment, docs/BLOCKY-BODY.md, PLACE-CONTRACT.md, R6-ACCEPTANCE.md supersede notes, BLOCKY-BODY-PLAY-RUNBOOK.md status (items 1,2,3,5 closed, item 4 open). Unused `BLOCKY_BODY` keys in Config.luau noted as an open item (Config is read-only for us).
6. **Docs**: runbooks `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md`, `docs/BLOCKY-BODY-PLAY-RUNBOOK.md`; `docs/GIRLS-ABILITY-NAME-DIFFS.md`; `docs/WHERE-WE-ARE.md`; daily page 16 Dec refreshed `9fa51d62`.

## Running now (02:34 UTC)

- **Local Part (laptop, desktop project)**: the one real Studio Play proof pass, sent 20:12 Chicago. No save, no publish, lock untouched. 11 shots per `docs/MOVEMENT-PLAY-PROOF-R2.md` (5 frames f01 to f05 each), pickaxe clip 8860 contact checks, and one Forge-hit check (one click = one hit at contact frame 7).
- **Cloud**: Pickaxe Chop Audit Pass 335, Movement Audit Pass 7, Map Audit Pass 10, Live Mining Wiring Fix (owner said go on 20:30).

## Studio lock

`SAVE-LOCK.md` on main still reads HOLDER: PARTNER (Buffy), SINCE 2026-12-17 01:39 UTC. No Dream-keeper commits since 01:39 UTC and Studio reads idle in Edit. The Play pass runs without saving. Always check the lock file and Studio fresh before saying free or locked.

Updated 2026-12-16 19:40 Chicago (2026-12-17 01:40 UTC). Written by buck (Buffy) at a save point.

Read first: `BOARD-BUFFY.md` top, `SAVE-LOCK.md` header, `docs/CURRENT-STATE.md`, `docs/PROOF-LEDGER.md`.
BETA place 102583151469622 is saved at **v778** (map audit round 11, 01:39 UTC 17 Dec). Published stays **v681**. `SAVE-ACKS.md` still has BETA **v757**; rows for v770, v772, v775, v777 and v778 wait on Studio confirmation.

## Rules (do not change)

- origin/main is truth.
- Every push posts a FROM: BUCK heading via `scripts/post_heading.py`, with the topic starting `claim holds;`.
- One Studio owner at a time. Never publish.
- Never overwrite or delete what you did not create.
- Parked chibis and the mine stay untouched.
- Tests alone are TEST ONLY. A real match needs Studio Play frames.

## Landed since the 18:25 handoff, 16 Dec 2026 (verified on origin/main)

1. **LSP clearout.** Batch 7 (`62a14d01`, board `f34d6701`): sourcemap cause fixed, findings **276 to 3** (Shop `Outfitters` require, `MineLifeClient` Tween?, `PhotoModeClient` watchedGui); test count mirror synced to 2093. Batches 5 and 6: `de9152d4`, `307ee5df`, `254f33d5`. Batch 8 Outfitters open item: `b54a0ad5` (+ board `64168709`) - `ServerScriptService/Outfitters` is place-only, absent from repo, no code change.
2. **Map audit pass 7.** Plan `160e44c9`, rounds 2 to 20 `118ae517`, final QC `2226e742` (20 TEST ONLY rounds, 0 real Play frames). Pass 8: plan and round 1 `65c26523`; rounds 1 to 20 tests-only `180ace49` (one fault per round, 0 rounds done, every round waits on Studio Play).
3. **Movement.** Pass 2 `7ad278c3`; MoveStride direction wiring `393c3c51`; pass 3 `5d907a85`; pass 4 `3a42cddd` (20 TEST ONLY rounds; fixed `flatYaw` so a camera facing straight down or up still gives a camera-relative heading). Locked baseline walk 18 / sprint 26 unchanged.
4. **R6 acceptance.** Audit `dc4f2f65`, sheet and proof-ledger alignment `1ae92f14`: **6 PASS** (rows 1, 3, 5, 6, 8, 9), **4 OPEN** (rows 2, 4, 7, 10). Milestone **NOT closed**. Rows 5 and 6 PASS predate gait commits `4bbdcfc7`, `7ad278c3`, `393c3c51`.
5. **Pickaxe.** Pass 331 `cdf8bb39`, `d089e95a`; pass 332 `fbddf08a`, `8d25e0e8`; pass 333 `7db64881` (rounds `6222113c`..`0f24863b`, final check `8d114e57`) - all TEST ONLY. Contact study (pass 334) `c26b2204` (`docs/PICKAXE-CONTACT-STUDY.md`): stock R6 cannot reach clip 8860 row 7 with locked values; closest legal pose is the shipped pass 332 pose. Notice test fix `7c3539c6`.
6. **Live girls.** Live audit `a2f80096`; raw read in repo `9617c8d2`; 50-girl table `e17cb7fd` (`docs/GIRLS-MINING-TABLE.md`); live mining wiring plan `ba94a5e7` (`docs/LIVE-MINING-WIRING-PLAN.md`) - live Roster has no `.mining`, so live GemkinMine sees zero girls.
7. **Docs.** Daily page `0fa5be46`; previous handoff `d58d28cb`.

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
