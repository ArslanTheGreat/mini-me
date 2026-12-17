# Shot 07 - back diagonal 0.80 row and lateral slide - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction, back diagonals)
- **Camera:** Scripted proof camera: rear three-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear three-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2/07-back-diagonal/f01-bd-rest.jpg`
  - `captures/movement-play-proof-r2/07-back-diagonal/f02-bd-WA-walk.jpg`
  - `captures/movement-play-proof-r2/07-back-diagonal/f03-bd-SA-sprint.jpg`
  - `captures/movement-play-proof-r2/07-back-diagonal/f04-bd-SD-sprint.jpg`
  - `captures/movement-play-proof-r2/07-back-diagonal/f05-bd-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection | backLeft / backRight; kept row 0.80 [est] | backLeft 27/27 steady walk and 28/28 sprint attempt; backRight 24/24 sprint attempt; stride target 3.26-3.40 median = 0.80 of walk 4.08 | PASS |
| contact separation walk | 1.632 +/-0.15 | 3.41 studs (SA walk) | FAIL |
| contact separation sprint | 2.008 +/-0.15 | sprint did not start (speed 17.98, HG_Sprint 0, WalkAnim); measured 3.38 S+A and 3.55 S+D | FAIL |
| HG_StrideCadence sprint back diagonal | 3.98 cycles/s (pass 3.8-4.2) | sprint did not start; measured 3.195 median S+A and 3.615 median S+D (walk cadence) | FAIL |
| lateral diagonal slide | record lateral slide in studs; note whether visible | median stance-run lateral drift 0.878 studs SA walk, 0.882 SA sprint attempt, 1.058 SD sprint attempt; lateral speed median 13.42/9.76/13.46 studs/s vs body 18.18; visible as wide splayed legs and slipping feet in frames | PASS |
| facing | body keeps camera facing plus +/-10 deg side lean; SIDE_LEAN 10 | facing offset +7.1 deg SA, -7.1 deg SD; body does not turn to face travel | PASS |
| speed | walk 18 | 18.01 / 17.98 / 18.03 studs/s | PASS |

## What the frames and readings show

- Back diagonal rows read backLeft/backRight and carry the 0.80 row in the stride target attribute.
- Shift+S+A and Shift+S+D did not sprint: speed stayed 18, HG_Sprint stayed 0, poseSprint 0.0, WalkAnim played.
- Feet drift sideways about 0.9-1.1 studs per stance run; legs splay wider than targets.
- No nameplate in frame.

## What was not seen

- A backward sprint: PlayerMoves blocks sprint when moving backward (MoveDirection Dot camera.LookVector <= -0.2), so sprint contact 2.008 and sprint cadence 3.98 were not reached.
- Contact separation near 1.632 even on the walk row.

## Result

**FAIL** - Direction name and 0.80 row pass. Walk contact separation 3.41 vs 1.632 fails. Backward sprint is blocked by PlayerMoves; sprint checks fail as not reached. Lateral slide recorded; visible.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
