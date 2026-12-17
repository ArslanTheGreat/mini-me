# WHERE WE ARE - 2026-12-17

## Update 2026-12-17 04:52 UTC (BUCK)

Verified in git history at `cdf3dc51` and against `SAVE-LOCK.md`, `docs/BUCK-HANDOFF.md` and `README.md`. All entries below this update stay as written; where an older entry conflicts with this update, both are kept here.

### Version fact (newer than the older entry below)

- `SAVE-LOCK.md` records BETA saved **v784** by map audit round 13 (2026-12-17 03:50 UTC release; previous saved was v781; Team Create may add intermediate versions). Published stays **v681** at 2026-12-15 19:01 UTC; nothing published.
- `SAVE-LOCK.md` is held by PARTNER (Buffy) since 04:02 UTC for BETA map audit **round 14** (reload v784 in Play; phone taps at 401x778 and 750x381 for BAG, SHOP, Gemkin cards, card scroll, shop Buy and Deep Well pull; check new lights; check the 2 HG_DeepTrail samples; lower the CaptainHall lantern). Rounds 14 to 20 remain. The older entry below said round 12 was running and BETA was v778; that was true at 01:39 UTC.
- `docs/SAVE-ACKS.md` still has newest BETA row **v757**; SAVE-ACK rows for v770 to v784 wait on Studio confirmation.
- `BOARD-BOOFY.md` (04:25 and 04:49 UTC) records Hollow Lanterns **v113** (map audit round 5 DONE; round 6 not started; save ACK 113 while Edit `game.PlaceVersion` still read 99) and Lost Meridian **v96** (map audit round 4 DONE; round 5 not started). The older entries below say HL v99 (round 3) and LM v85 (round 2); both stay.

### Landed on main since the previous page (verified in git)

- **Gait Play proof fix** `8231eeb9` (03:53 UTC): MoveStride pins both hip Motor6D.Transform to identity on PreSimulation so the stock clip no longer adds hip swing on top of ours; 2D travel-line swing; phase kept across restore; `BURST_SPEED = SPRINT_SPEED` so start overshoot 29 is gone; real planted test and `test_movement_play_fix.py`; TEST ONLY.
- **Pickaxe contact pose pass 337** source `c383d101` (heading record `842eb61e`): R6 contact rig model, flatAimYaw/faceAim so the body faces the camera aim, `PickaxeJuice.CONFIG.flash=false` so the white HG_HitFlash ball is gone, contact pose recomputed from the real stock rig (predicted 2.990 above sole, 1.908 aheadT, 2.601 aheadF, grip 1.398, head up); stock R6 still cannot reach +0.64, Forge hit stays; TEST ONLY.
- **Movement passes 10 to 13**: pass 10 `9f2e3e5a` (single yaw ease, deferRows, zero-row turn skip, first Play record); pass 11 `67eb1ef5` (yaw wrap normalize, FOV kick 0.25 s ease/reset, flatYaw LSP clear); pass 12 `f0ee5535` (remote character no longer touches local FOV, turn publishes yaw, yaw normalizes across seam); pass 13 `cdf3dc51` (landed 04:47 UTC after the handoff: MovePose.roundProof symmetric rounding on 21 numeric proof attributes, no-camera local FOV reset to base 70, dead runner.dir/blend tables removed; 20 pass 13 tests pass; TEST ONLY).
- **Map audit pass 11 carry** `89fee44c` (rounds 1 to 20, tests only) and **map audit pass 12 repo-side** `66d4d262` (rounds 1 to 20, tests only, 60 pass 12 tests); parallel map stream pushed its own passes 11 and 12, including pass 12 `b71eea92` (60 tests). Map spec drift fix `1967d5dd` aligned stale map specs.
- **Pickaxe pass 336** `bef2a909` (fresh-server first swing works, all 8 tier names, reach text two decimals). Parallel pickaxe stream pushed pass 8 commits up to `a8a2db29` (round 14 follow-up: guard Players service in hit broadcast; all 336 pickaxe tests pass, 0 Play frames). Pickaxe test drift triage `c7348dc3` (13 pass 335/336 failures already fixed by `a8a2db29`; 2 SeamRush toast counts aligned).
- **Live mining wiring** `79c5197e`: `Roster.luau` carries the live 50-girl mining table (43 placed + 7 live-only `notyet`), `.mining` on every row, 100 abilities, 4 name diffs keep both names; TEST ONLY, needs a Studio read-back and one Play run. The older entry below said the owner had not said go on the plan; the wiring has now landed TEST ONLY.
- **BUCK-HANDOFF refresh** `8045c228` (04:45 UTC, 22:45 Chicago).
- **Suite:** **2809 tests** on current main (`cdf3dc51` added 20 pass 13 tests to the 2789 count in the 04:45 handoff), 297 skipped; only `test_every_push_posts` and `test_standing_rules` fail (BOARD-BOOFY silence). `README.md` mirrors 2809 and `python3 scripts/maintain.py --check --tests 2809` passes.

### First real Studio Play pass (Local Part, laptop)

- Proof record `1d98f4fa`, tested commit `97a3d8bf`, v755, 11 shots x 5 frames, 0 console errors; proof records are in `captures/movement-play-proof-r2/` (frames local per handoff).
- **PASS:** shot 01 camera, 02 vertical camera, 08 strafe, 10 heading lag, and the pickaxe HIT check (PickaxeHit accepted at 7.7 studs, one click = one hit at contact frame 7, MineStr 0->1, INTACT->CRACKED, duplicate ignored).
- **FAIL:** gait (walk planted 0.057 vs >=0.70, separation 4.16 vs 2.04, sole 2.48 vs 1.03; sprint planted 0.196, separation 4.18 vs 2.51, sole 3.06 vs 1.167, slide 0.069 vs <=0.02, start overshoot 29; rotated camera separations 4.10/3.89/4.17/3.41 vs 2.04/1.53/1.938/1.632; back 4.18 vs 1.53; back diagonal 3.41 vs 1.632 and Shift+S+A/S+D did not sprint); stride pop reads wrong (1.29 studs jump vs 0.255, legs splay ~4.1); pickaxe contact pose (head 3.278 vs +0.64, ahead 1.770 vs +2.87, seam 7.222 vs <5.40; grip 1.398, head up, shoulder/elbow/wrist/twist pass; heavy white bloom hides pick head and seam).
- The tested commit `97a3d8bf` is before movement passes 6 to 9, so a fresh Play pass on current main is needed after the fixes. R6 rows 7 and 10 stay OPEN.

### Running now

- Laptop Studio (Local Part): **second Studio Play pass** on current main (sent 22:04 Chicago, 04:04 UTC); fresh lock + Studio read first; 11 shots x 5 frames; shot 11 adds aim/flash, duplicate-click, respawn/re-equip checks.
- Studio, BETA place 102583151469622: map audit **round 14** under lock since 04:02 UTC (round 13 DONE, saved v784). Rounds 14 to 20 remain. Hollow Lanterns round 5 DONE (v113), round 6 not started; Lost Meridian round 4 DONE (v96), round 5 not started.
- Cloud: the 04:45 UTC handoff listed Map Audit Pass 13, Pickaxe Chop Audit Pass 337 and Movement Audit Pass 13 running. Movement Audit Pass 13 has since landed on main (`cdf3dc51`, 04:47 UTC); Map Audit Pass 13 and Pickaxe Chop Audit Pass 337 are not shown as landed after the handoff.

### Open owner calls (from the 04:45 UTC handoff)

- **Sprint lean number:** handoff gives repo 30-35, handoff 18-20, rig Play ~15; the older entry below says clips support 18-20 sprint / 8-12 run and rig Play 31.6 mean / 32 peak (`docs/SPRINT-LEAN-CONFLICT.md`). Both readings stay; owner must pick.
- **Backward sprint:** `BACKWARD_DOT -0.2` denies Shift+S+A/S+D while shot 07 expects sprint.
- **Tier gate for the prompt:** which is authoritative, `profile.pick` or equipped tool tier.
- **320 px WalletHud/GuidanceHud overlap** (Boofy).
- **Canonical ability names** for pippa, anwe, lyn, letty; **7 `notyet` girls** in `Roster.all` (ids roselle, isolde, nellmoon, sakura, oren, vireo, halo).
- **Boofy ability authorship** (unconfirmed; one comment mention in live `PlayerMoves` line 709).
- **15 old headingless commits:** whether to add an `EXCUSED` entry (`docs/HEADING-TEST-NOTE.md`); test stays red.
- Older entry below also lists: live mining wiring fix go (now landed TEST ONLY `79c5197e`), and the pickaxe rig vs locked pose call (stock R6 cannot reach clip 8860 row 7; Forge hit stays).

### Real Play proof still owed

- Second Studio Play pass result on current main; fresh gait Play re-measure for R6 rows 5 and 6; R6 rows 2 and 4 under the shipped blocky look; R6 rows 7 and 10 (contact pose and Forge hit).
- Pickaxe clip 8860 contact frames and the one-hit three-swing pattern; five hand MeshParts placed and one real Play tier 2 buy proof; real Studio Play swing-match frames against clip 8860 and Master's MP4.
- Map audit passes 7 to 12 real Play frames (0 so far; pass 12 repo-side 0 frames); BETA rounds 14 to 20; HL round 6 and LM round 5.
- BETA SAVE-ACK rows for v770 to v784 and a day-page refresh after Studio confirmation; raw roster dump file `GEMKIN-ROSTER-DUMP-2026-12-16.txt` was not found on the laptop.
- Chibis, card art and the mine stay parked until the owner unparks them or sends the new card images.

Day page with the detail: `docs/day/2026-12-16.md` (newest day page).
Quick state: `docs/CURRENT-STATE.md`. Handoff: `docs/BUCK-HANDOFF.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: **2168 tests** in this repo is the real one; README and the feed mirror 2168.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.
Known pre-existing reds: the heading test on 15 headingless pushes, and `BOARD-BOOFY.md` silent.

**Version fact:** BETA saved **v778** at 01:39 UTC on 2026-12-17 (map audit round 11); published stays **v681** at 2026-12-15 19:01 UTC. Round 12 is running now; v778 is not published.

## Live: BETA saved v778, published v681

- BETA **v778** is saved (map audit round 11, 01:39 UTC). Rounds 7 to 11 saved **v770, v772, v775, v777, v778**. Published stays **v681** (2026-12-15 19:01 UTC); v778 is not published.
- Round 11 Play on v778: 1,009 lights (934 on), 31,794 BaseParts, 52/52 seam prompts ready, dark samples 0 in Sunlit, Waterfall and Plaza. DataStore is blocked in Studio, so a real leave-save is not tested.
- `docs/SAVE-ACKS.md` still has newest BETA row **v757**; SAVE-ACK rows for v770 to v778 wait on Studio confirmation.
- Hollow Lanterns saved **v95** (round 2 DONE); round 3 running. Lost Meridian saved **v85** (round 2 DONE); round 3 running.
- `SAVE-LOCK.md` is held by PARTNER (Buffy) since 01:39 UTC for BETA map audit round 12. Rounds 13 to 20 remain.

## Running now

- Studio, BETA place 102583151469622: map audit **round 12** (end-to-end gameplay Play pass). Rounds 13 to 20 remain.
- Studio, Hollow Lanterns 107283362385679: map audit **round 3**. Lost Meridian 86033568702773: map audit **round 3**.
- Laptop Studio (Local Part): the real Play pass waits on the Studio lock; a check runs every 15 minutes. Runbooks ready: `docs/MOVEMENT-PLAY-PROOF-R2.md` (movement passes 2 to 4, 11 shots) and `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md` (five hand meshes and one tier 2 buy proof).
- Cloud: of the jobs named in the 01:40 handoff, map pass 8 (`180ace49`), the Luau harness fix (`c693f2be`) and the project tree fix (`dac1c6f8`) have landed. Movement Audit Pass 5 has no landed commit.

## Three streams

### Movement

- Passes 2 to 4 landed in repo (TEST ONLY): pass 2 `7ad278c3`, direction wiring `393c3c51`, pass 3 `5d907a85`, pass 4 `3a42cddd` (20 rounds, `flatYaw` fix so a straight-down or straight-up camera still gives a camera-relative heading). Locked baseline walk 18 / sprint 26 is unchanged.
- Movement pass 5 has not landed.
- R6 rows 5 and 6 PASS predate gait commits `4bbdcfc7`, `7ad278c3` and `393c3c51`; a fresh Play re-measure is owed. The old Play proof `captures/movement-r6/proof.md` failed: planted share 0.205 walk / 0.194 sprint against 0.70.

### Pickaxe

- Passes 331 to 333 landed (TEST ONLY, 0 real Play frames): 331 `cdf8bb39` / `d089e95a`; 332 `fbddf08a` / `8d25e0e8`; 333 `7db64881`, rounds `6222113c`..`0f24863b`, final `8d114e57`.
- Pass 334 contact study `c26b2204` (`docs/PICKAXE-CONTACT-STUDY.md`): stock R6 cannot reach clip 8860 row 7 with locked values; the closest legal pose is the shipped pass 332 pose. R6 rows 7 and 10 stay OPEN.
- Owner decided to use The Forge style stat-driven hit: the swing is visual only; the hit is decided by power vs ore need, one hit at contact frame 7, in range.
- Tier Play runbook added `bded0f77` (`docs/PICKAXE-TIERS-PLAY-RUNBOOK.md`); placing the five owned hand MeshParts and one real Play tier 2 buy proof are owed.

### Map

- BETA map audit: rounds 1 to 11 DONE (saved v770 to v778); round 12 running; rounds 13 to 20 remain.
- Repo-side map passes 7 and 8 are TEST ONLY with 0 real Play frames: pass 7 plan `160e44c9`, rounds `118ae517`, final QC `2226e742`; pass 8 plan and round 1 `65c26523`, rounds `180ace49`.
- Map pass 9 has **not** landed on `origin/main`; pass 8 ends with a carry list for pass 9.
- Hollow Lanterns and Lost Meridian round 2 are DONE (saved v95 / v85); round 3 is running on both.

## Other repo facts

- **LSP:** findings went from **276 to 3** with the sourcemap (Batch 7 `62a14d01`). The 3 left: `Shop` Outfitters require (live-only, absent from repo, open item `b54a0ad5`), `MineLifeClient` Tween?, and `PhotoModeClient` watchedGui.
- **R6 acceptance:** **6 PASS** (rows 1, 3, 5, 6, 8, 9) and **4 OPEN** (rows 2, 4, 7, 10); milestone NOT closed. Sheet and proof ledger aligned (`dc4f2f65`, `1ae92f14`).
- **Live girls:** audit `a2f80096`, raw read `9617c8d2`, 50-girl table `e17cb7fd` (`docs/GIRLS-MINING-TABLE.md`): 50 live girls (43 repo + 7 live-only) and 4 first-ability name diffs. Repo `Roster.luau` fix landed 2026-12-17 (50 girls with `.mining`, 100 abilities, TEST ONLY; live Studio Play still needed); plan `ba94a5e7` (`docs/LIVE-MINING-WIRING-PLAN.md`).

## Open owner calls

- **Sprint lean number:** clips support 18-20 sprint / 8-12 run; our rig's Play read is 31.6 mean / 32 peak; `MovePose.luau` still carries the old target (`docs/SPRINT-LEAN-CONFLICT.md`). Owner must pick.
- **Live mining wiring fix go:** plan is ready; owner has not said go.
- **Boofy ability authorship:** unconfirmed; only one comment mention in live `PlayerMoves` line 709.
- **15 headingless commits excused?** `docs/HEADING-TEST-NOTE.md`: 15 work commits from 2026-12-16 07:10 to 2026-12-17 01:39 UTC fall inside the rule window and carry no `BOARD-BUFFY.md` heading. The test stays red; only the owner can add an `EXCUSED` entry.
- **Live-only girls:** whether the 7 live-only girls move into repo `Roster.luau` is the owner's call.

## Real Play proof still owed

- R6 rows 2 and 4 under the shipped blocky look (`d27cc07a`), and rows 7 and 10 for the pickaxe: real Play frames.
- Fresh gait Play re-measure for R6 rows 5 and 6, plus the movement R2 runbook shots (planted share 0.70, contact split, sole, cadence, vertical camera, sprint 26 held 8 s).
- Pickaxe clip 8860 contact frames and the one-hit three-swing pattern; five hand MeshParts placed and one real Play tier 2 buy proof.
- Map audit pass 7 and pass 8 real Play frames (0 so far); BETA rounds 12 to 20; HL and LM round 3.
- BETA v770 to v778 SAVE-ACK rows and a day-page refresh after Studio confirmation; the 7 live-only girl names (raw roster dump file not found on the laptop).
- Chibis, card art and the mine stay parked until the owner unparkes them or sends the new card images.
