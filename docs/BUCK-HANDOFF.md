# BUCK-HANDOFF - repo-side state for the next model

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
