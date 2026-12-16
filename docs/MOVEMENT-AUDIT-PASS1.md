# Movement audit pass 1 - 20 rounds on the R6 rig

Owner: movement stream (Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project `projects/hidden-gems-beta`.
No place save, no publish, no Studio edit. The locked movement baseline in `docs/BASELINE-MOVEMENT.md`
(walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id) is unchanged; `scripts/baseline.py verify`
runs on every round.

## Studio reachability and proof rule

Roblox Studio is not reachable from this cloud chat. No round captures real Studio Play frames, so no
round claims Play proof and no fake frame is committed. Each round is `TEST ONLY`:

- proof folder: `captures/movement-audit-pass1/round-NN/`
- files: `proof.md`, `proof.json`, `checks.log`
- every proof says the round is test-only and that no Studio Play comparison was made
- a fix is proved by a focused test `scripts/test/test_movement_pass1_roundNN.py` that failed before the
  fix and passed after it
- PC Play proof still owed for movement pass 1 rounds 16 to 20 and their open focus faults (planted
  share 0.70, reversal off travel, proof camera/nameplate, eight-direction notes)

## Known conflict recorded, not guessed

The handoff's second close read says sprint lean should be 18 to 20 degrees. `plans/MOVEMENT-CLOSE-READ.md`
and the repo Play PASS record in `docs/R6-ACCEPTANCE.md` say 30 to 35 degrees with 31.6 mean / 32 peak.
This audit follows the repo truth and does not change the locked lean numbers to 18 to 20.

## Pass 1 - the 20 rounds

1. Route clip playback through `LocomotionSet.RATE` so walk and run cadence matches speed (feet slide).
2. Gate the pose lean at quiet speed and ease the published lean out on release (permanent lean).
3. Guard the move fallback against a zero-flat `Unit` (NaN direction).
4. Clear stale speed and lean state on teleport.
5. Clear cached locomotion tracks on detach.
6. Publish `HG_MoveWalkSpeed` when walk speed changes during the burst.
7. Make proof camera floor, head and sight rays respect collision.
8. Bind a late `PlayerGui` and its new ScreenGuis while photo mode is on (nameplate/HUD proof).
9. Prefer an exact part name before a substring in the proof camera lookup.
10. Match `MoveClip.STRIDE` to the upgraded hip angles and add the ground-lock phase helper.
11. Wire `MoveClip.UPGRADE_CFG` into side angle, warp, overshoot, settle and twist.
12. Add walk/run hysteresis to the clip state at the boundary.
13. Read the direction `bank` in `MovePose.step` and publish the eased `outBank`.
14. Reconcile `docs/MOVE-POSE.md` eight-direction, lean, beat, ease and seam notes with the module.
15. Make the FootIK ground ray respect collision.
16. Reset the sprint FOV when the local character changes.
17. Fall back to target height when the proof camera floor ray misses.
18. Stop the MoveFeel sprint arm overlay on death and a new character.
19. Check the no-backward-sprint dot against the flat camera forward.
20. Stop old-body footstep sound and clear landing protection on body change or loss.

## Close-out

All 20 rounds are fixed in the repo with one focused test per round, one proof folder per round
(`captures/movement-audit-pass1/round-01` to `round-20`), and one board heading per push. Every round is
`TEST ONLY`: Studio is not reachable from this cloud chat, no Play frame was captured, no side-by-side Play
comparison was made, and no fake Play frame or Play claim is stored.

| round | commit | test | proof |
| --- | --- | --- | --- |
| 01 | `b6f6de62` | `scripts/test/test_movement_pass1_round01.py` | `captures/movement-audit-pass1/round-01/` |
| 02 | `287cf47a` | `scripts/test/test_movement_pass1_round02.py` | `captures/movement-audit-pass1/round-02/` |
| 03 | `de73a8ee` | `scripts/test/test_movement_pass1_round03.py` | `captures/movement-audit-pass1/round-03/` |
| 04 | `0701ebb4` | `scripts/test/test_movement_pass1_round04.py` | `captures/movement-audit-pass1/round-04/` |
| 05 | `0eb102a2` | `scripts/test/test_movement_pass1_round05.py` | `captures/movement-audit-pass1/round-05/` |
| 06 | `ba64272a` | `scripts/test/test_movement_pass1_round06.py` | `captures/movement-audit-pass1/round-06/` |
| 07 | `9ee51ab7` | `scripts/test/test_movement_pass1_round07.py` | `captures/movement-audit-pass1/round-07/` |
| 08 | `e314647b` | `scripts/test/test_movement_pass1_round08.py` | `captures/movement-audit-pass1/round-08/` |
| 09 | `07ae381d` | `scripts/test/test_movement_pass1_round09.py` | `captures/movement-audit-pass1/round-09/` |
| 10 | `1d96f864` | `scripts/test/test_movement_pass1_round10.py` | `captures/movement-audit-pass1/round-10/` |
| 11 | `84819a3d` | `scripts/test/test_movement_pass1_round11.py` | `captures/movement-audit-pass1/round-11/` |
| 12 | `6011ff69` | `scripts/test/test_movement_pass1_round12.py` | `captures/movement-audit-pass1/round-12/` |
| 13 | `314b3c72` | `scripts/test/test_movement_pass1_round13.py` | `captures/movement-audit-pass1/round-13/` |
| 14 | `a71786ce` | `scripts/test/test_movement_pass1_round14.py` | `captures/movement-audit-pass1/round-14/` |
| 15 | `f28fcd56` | `scripts/test/test_movement_pass1_round15.py` | `captures/movement-audit-pass1/round-15/` |
| 16 | `019d596b` | `scripts/test/test_movement_pass1_round16.py` | `captures/movement-audit-pass1/round-16/` |
| 17 | `06989e12` | `scripts/test/test_movement_pass1_round17.py` | `captures/movement-audit-pass1/round-17/` |
| 18 | `fc7bc58e` | `scripts/test/test_movement_pass1_round18.py` | `captures/movement-audit-pass1/round-18/` |
| 19 | `48aa3fd7` | `scripts/test/test_movement_pass1_round19.py` | `captures/movement-audit-pass1/round-19/` |
| 20 | `ae325c91` | `scripts/test/test_movement_pass1_round20.py` | `captures/movement-audit-pass1/round-20/` |

Every round's proof folder carries `proof.md`, `proof.json` and `checks.log`; each focused test failed on the
pre-fix tree and passed after its fix; the locked baseline check (`python3 scripts/baseline.py verify`) stayed
green on every round. `docs/PROOF-LEDGER.md` carries the 20 `movement pass 1` `TEST ONLY` rows.

### Real PC Play proof still owed for movement rounds 16 to 20

The runbook `docs/MOVEMENT-PLAY-PROOF.md` names the real PC/laptop Play proof still owed for movement rounds 16
to 20 against the owner's MP4 clips 8865 to 8868; none of it was taken from this cloud chat. Each round needs one
Play pass and five frames under `captures/movement-r6/round-16` to `round-20`:

- **Round 16 - planted share / feet slide at 0.70:** stride vs speed and ground lock; walk 18 and sprint 26 real
  speed over 8 s, planted share near 1.00, stride separation, hip/torso, stop without slide.
- **Round 17 - back reversal 46 degrees off travel:** heading vs travel at the S reversal, 0 degrees off travel,
  back walk 18 with no backward sprint, A/D sidestep and W+A diagonal.
- **Round 18 - lean at rest, growth with speed, return to 0 on release:** lean 0 at rest, walk/sprint lean growth,
  return to 0 after release, FOV 70 to 78, strafe/back lean; record both sprint lean reads (repo truth 30-35
  degrees, measured 31.6 mean / 32 peak; handoff second close read 18-20 degrees).
- **Round 19 - proof camera / nameplate out of frame:** walk, sprint, strafe, back and crouch frames with the full
  body visible and no nameplate card over the head or torso.
- **Round 20 - final check for walk, sprint, strafe, back and crouch:** all five modes in one Play pass with real
  speed, planted share, stride separation, lean/hip/torso, reversal and `nameplate_in_frame` recorded.

The known sprint lean conflict stays recorded and unresolved here: the handoff's second close read says 18-20
degrees; `plans/MOVEMENT-CLOSE-READ.md` and the repo Play PASS record say 30-35 degrees with 31.6 mean / 32 peak.
This audit followed the repo truth and changed no locked baseline number (walk 18, sprint 26, turn, walkReverse,
rigidity, walk clip id).

## Round log

Newest first. Every row is `TEST ONLY`; no real Play frame exists from this cloud chat.

- **Round 20** - FootDust stops old step sound on body change or loss. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round20.py`. Proof: `captures/movement-audit-pass1/round-20/`.

- **Round 19** - Flat camera dot for no-backward sprint. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round19.py`. Proof: `captures/movement-audit-pass1/round-19/`.

- **Round 18** - MoveFeel stops the sprint arm overlay on death and body swap. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round18.py`. Proof: `captures/movement-audit-pass1/round-18/`.

- **Round 17** - Proof camera floor miss falls back to target height. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round17.py`. Proof: `captures/movement-audit-pass1/round-17/`.

- **Round 16** - Reset sprint FOV on a new local character. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round16.py`. Proof: `captures/movement-audit-pass1/round-16/`.

- **Round 15** - FootIK ground ray respects collision. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round15.py`. Proof: `captures/movement-audit-pass1/round-15/`.

- **Round 14** - MOVE-POSE eight-direction notes match the module. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round14.py`. Proof: `captures/movement-audit-pass1/round-14/`.

- **Round 13** - Read direction bank in MovePose.step. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round13.py`. Proof: `captures/movement-audit-pass1/round-13/`.

- **Round 12** - Walk/run clip state hysteresis. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round12.py`. Proof: `captures/movement-audit-pass1/round-12/`.

- **Round 11** - Wire UPGRADE_CFG into pose helpers. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round11.py`. Proof: `captures/movement-audit-pass1/round-11/`.

- **Round 10** - Stride and ground-lock phase from upgraded hips. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round10.py`. Proof: `captures/movement-audit-pass1/round-10/`.

- **Round 09** - Exact part name before substring in HG_SHOT. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round09.py`. Proof: `captures/movement-audit-pass1/round-09/`.

- **Round 08** - Photo mode binds a late PlayerGui. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round08.py`. Proof: `captures/movement-audit-pass1/round-08/`.

- **Round 07** - Proof camera rays respect collision. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round07.py`. Proof: `captures/movement-audit-pass1/round-07/`.

- **Round 06** - Publish WalkSpeed changes during the sprint burst. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round06.py`. Proof: `captures/movement-audit-pass1/round-06/`.

- **Round 05** - Clear cached tracks on detach. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round05.py`. Proof: `captures/movement-audit-pass1/round-05/`.

- **Round 04** - Clear speed and lean on teleport. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round04.py`. Proof: `captures/movement-audit-pass1/round-04/`.

- **Round 03** - Guard zero-flat Unit in move fallback. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round03.py`. Proof: `captures/movement-audit-pass1/round-03/`.

- **Round 02** - No permanent lean at rest and ease out on release. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round02.py`. Proof: `captures/movement-audit-pass1/round-02/`.

- **Round 01** - Play clips at LocomotionSet.RATE. Status: `TEST ONLY`; Studio not reachable from this cloud chat; no fake Play claim. Test: `scripts/test/test_movement_pass1_round01.py`. Proof: `captures/movement-audit-pass1/round-01/`.
