# R6-ACCEPTANCE-AUDIT - what each acceptance row still needs (repo side)

Audit date: 2026-12-17 (UTC). Base commit: `9617c8d2`. Scope: read-only repo and capture
audit of all 10 rows in `docs/R6-ACCEPTANCE.md`, cross-checked against
`docs/PROOF-LEDGER.md`. No Studio, no Play run, no game code, no locked numbers, no
`SAVE-LOCK.md`, no `BOARD-BOOFY.md`, no parked files, no edit to `docs/R6-ACCEPTANCE.md`.

**Main finding.** The sheet table shows 6 PASS and 4 OPEN (rows 2, 4, 7 and 10), but its
header and final sections say "all ten rows PASS" and "the milestone is accepted". Those
statements disagree with the table itself and with the proof files in the repo. The
"final" proof path `captures/r6-accept/final/proof.md` now exists in the repo (commit
`dacd23ba`), but it is a reconstructed **map audit round 6** proof for BETA v757 with no
owner Play frames, not the PC-chat R6 acceptance proof the sheet describes. No owner Play
frames for the acceptance session are in the repo. Rows 7 and 10 remain OPEN, rows 2 and 4
remain OPEN and their claims are now out of date after `d27cc07a`, and the PASS on movement
rows 5 and 6 predates the movement gait code changes `4bbdcfc7`, `7ad278c3` and `393c3c51`.

## Summary table

| row | claim (short) | status in sheet | proof in repo now | what is still missing | recommended sheet update |
| --- | --- | --- | --- | --- | --- |
| 1 | Stock R6 body, stock sizes | PASS | PC-chat report in sheet; `captures/r6-accept/proof.md`; stock R6 `StarterCharacter.rbxmx`; `test_blocky_body.py`; re-applied R6 proof path is `PC ONLY` and absent | Play frames on current `d27cc07a` code; `before-f01`/`after-f01` frames | Keep PASS for geometry, add note that the PASS is from the PC-chat report and needs frames re-captured after `d27cc07a` |
| 2 | Owner's own look | OPEN | Old look in `captures/r6-accept/proof.md`; new look code in `d27cc07a`, `docs/BLOCKY-BODY.md`, `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`, `test_blocky_body.py`, `test_blocky_look.py` | `captures/blocky-look/` absent; no Play frames; row claim is obsolete because `d27cc07a` no longer applies the owner's own look | Rewrite row 2 to the shipped flat BlockyLook look (Shirt `122826810369690`, Pants `8844410314`) on the stock R6 body; keep OPEN until Play frames |
| 3 | No fake hair or collar blocks | PASS | Owner report in `captures/r6-accept/proof.md`; repo source clean; `d27cc07a` guard in `test_blocky_body.py` | `final-row03-row04-clean-still.png` and `after-f01-respawn-clean` are absent; no check of the saved place's `BlockyBody` source | Keep PASS, note frames absent and the saved-place source check is still owed |
| 4 | No fixed jacket or white glove or shoe colours | OPEN | Old 2420d4c look; `d27cc07a` deliberately wears the flat catalog jacket/pants (white cuffs, white shoes) | `captures/blocky-look/` absent; no Play frames; row claim conflicts with the shipped catalog clothing; sheet still describes the removed "fallback to the player's own clothes" | Rewrite row 4 to "no painted fixed part colours, no white glove blocks, no fake painted shoes; only the catalog Shirt/Pants pair"; keep OPEN until Play frames |
| 5 | Legs never pass the torso in walk or sprint | PASS | Old owner report `captures/r6-accept/proof-fix.md` (3.48/3.83 stride); `MoveStride.luau` added in `4bbdcfc7`, corrected in `7ad278c3`, direction rows in `393c3c51`; `test_move_stride.py`, `test_movement_pass2.py`; real Play `captures/movement-r6/proof.md` on `6011ff69` measured planted share 0.205/0.194 and stride 3.36/3.31 (FAIL, before gait fix) | Play frames and measurement on the current gait code; planted share target 0.70; side-on leg-vs-torso read | Keep PASS as historical, mark stale after gait fixes; needs one new Play proof with `before-f02`, `before-f03`, `after-f02` and leg/torso check |
| 6 | Stock R6 walk and run visible | PASS | Old owner report (`proof-fix.md`: walk 17.0, sprint 26.1); older stride frames absent; real Play `captures/movement-r6/` on `6011ff69` measured stride 3.36/3.31 (FAIL, before gait fix); `test_move_stride.py` | Play frames and measurements on current gait code; sprint 8 s speed hold; planted share / stride | Keep PASS as historical, mark stale after gait fixes; needs one new Play pass |
| 7 | Pickaxe swings one hit per click in a three-swing pattern | OPEN | Passes 330-332 in `docs/PICKAXE-SWING-BLOCKER.md`; commits `db177a50`, `cdf8bb39`, `fbddf08a`; `test_pickaxe_pose_8860.py`, `test_pickaxe_combo.py`, `test_pickaxe_juice.py`; real Play `captures/pickaxe-clip-8860/proof.md` (grip/timing pass, pose FAIL); ledger rows `db177a50`, `cdf8bb39`, `fbddf08a` all `TEST ONLY` | One real Play pass on current main: one click one hit, contact frame 7, no chain; three clicks down/left/right; shoulder pitch +60/-30/-30, roll -40, root twist, pick head vs +0.64/+2.87; frames absent | Keep OPEN; record that passes 331/332 are `TEST ONLY` and `captures/pickaxe-clip-8860` is a FAIL pose proof on `6011ff69` |
| 8 | No yellow trail or aura | PASS | Old owner report `captures/r6-accept/proof.md`; source cleared at `5f83ead`; guards in `test_pickaxe_juice.py`; `PickaxeJuice.luau` config flags `trail`/`aura` remain but are not read by the client | Play frames on current main before/after respawn and swing; final frame list absent | Keep PASS, note frames are absent and the PASS predates the current pickaxe changes; verify no trail/aura in the same new Play pass |
| 9 | Pickaxe stays in the right hand | PASS | Old owner report; real Play `captures/pickaxe-clip-8860/proof.md` measured grip pass (`Right Arm` -> `Handle`, fist-to-handle 1.398, head above hand, on `6011ff69`); grip locked 0/45 in `e04d3ac` (ledger `PC ONLY captures/r6-reapply/06-swing-contact.jpg`, absent); `test_pickaxe_grip_swing.py` | Live Play frames on current main through idle/walk/sprint/swing and after respawn/re-equip; final frame list absent | Keep PASS, note the Play grip evidence is from `6011ff69` and the agreed final frames are still owed |
| 10 | Swing works after a respawn | OPEN | Older 3-hit PASS only in report text; one-hit reset code in `MineLifeClient`/`PickaxeSwing`/`PickaxeClip`; tests; passes 331/332 `TEST ONLY`; `captures/r6-accept/final/proof.md` is a map-audit proof, not a swing proof | One real Play session with death, 4.0 s respawn and unequip/re-equip: next click is straight down (one hit), then left, then right; frames `after-f01`, `after-f03`, `after-f04`, `after-f05`, `after-f06` | Keep OPEN; `docs/PICKAXE-SWING-BLOCKER.md` pass 332 already says rows 7 and 10 OPEN |

## Row by row

### Row 1 - Stock R6 body with stock blocky sizes

- **Claim:** The player is the stock R6 character: `HumanoidRootPart`, `Torso`, `Head`,
  `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg` at stock blocky sizes,
  `Humanoid.RigType = R6`, no R15 parts and no extra welded parts.
- **Status in sheet:** PASS - stock R6 body: `RigType R6`, 7 stock parts, no extra blocks.
- **Proof in repo now:**
  - Sheet records the owner Play result and the PC-chat re-apply report (`RigType = R6`,
    7 body parts, 0 R15 parts, stock sizes, `LoadCharacterAppearance = false`).
  - `captures/r6-accept/proof.md` (2026-12-16 04:45 UTC report) records row 1 PASS from the
    owner's first Play proof.
  - `projects/hidden-gems-beta/src/world/StarterCharacter.rbxmx` has 7 stock R6 parts and
    6 stock `Motor6D` joints; `docs/BLOCKY-BODY.md` records the stock sizes; guard tests
    `scripts/test/test_blocky_body.py` and `scripts/test/test_blocky_look.py`.
  - `projects/hidden-gems-beta/src/server/BlockyBody.luau` after `d27cc07a` applies only a
    clean stock R6 description.
- **Proof missing:** Owner Play frames. `captures/r6-reapply/` is absent and the ledger
  marks its frames `PC ONLY`. `captures/r6-accept/final/` has no frame files.
- **Exact real check to close it:** One real Studio Play session under
  `docs/PLAY-PROOF-PROTOCOL.md` on the newest saved place with the R6
  `StarterCharacter.rbxmx` installed and `StarterPlayer.LoadCharacterAppearance = false`.
  Pull `before-f01-spawn-idle-hold` and `after-f01-respawn-clean`; read
  `Humanoid.RigType`, the 7 part names and sizes, and confirm 0 R15 parts and no extra
  welded parts before and after one respawn. Save the frames under `captures/r6-accept/`.
- **Recommended update:** Keep PASS, but state that it rests on the owner/PC-chat report
  and that frames and one Play check on `d27cc07a` are still owed.

### Row 2 - Owner's own look

- **Claim:** Shirt, pants, skin tone and real Roblox accessories match the owner's Roblox
  avatar on spawn and after respawn; nothing falls back to a default placeholder look.
- **Status in sheet:** OPEN - the earlier session proved the owner's own look, but the
  blocky look `2420d4c` now puts the catalog pair on the stock R6 body and is still NOT
  Play-verified; `captures/blocky-look/` is absent.
- **Proof in repo now:**
  - Old look: `captures/r6-accept/proof.md` records row 2 PASS from the first owner Play
    proof (shirt, pants and both accessories, same after respawn).
  - Current look code: `d27cc07a` (2026-12-16 22:21 UTC, "R6 reblock: stock R6 body with
    flat BlockyLook clothes only") removes all reads of the player's own
    `HumanoidDescription` and applies a clean stock R6 description with only Shirt
    `122826810369690` and Pants `8844410314`; each ID is checked with
    `MarketplaceService:GetProductInfo` and a failed slot stays blank (no fallback to the
    player's own clothes).
  - Docs/tests: `docs/BLOCKY-BODY.md`, `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`,
    `scripts/test/test_blocky_body.py`, `scripts/test/test_blocky_look.py`.
- **Proof missing:** `captures/blocky-look/` is absent; `captures/r6-reapply/` is absent;
  no Play frames of the current clean-description look on spawn and after respawn.
- **Exact real check to close it:** One real Play pass on the newest saved place with the
  R6 rig installed. Capture a clean full-body still at spawn (`final-row03-row04-clean-still.png`
  or a new `captures/blocky-look/` proof) and after one respawn: confirm 7-part stock R6
  body, flat black jacket with white cuffs and black pants with white shoes, no player's
  own accessories, and no fallback placeholder. Check the server log line
  `[BlockyBody] R6-only body on: ...`.
- **Recommended update:** The row's claim is out of date. `d27cc07a` deliberately does
  **not** show the owner's own look; it shows the flat catalog pair. Rewrite the row to
  the shipped BlockyLook look (or retire the owner's-own-look check) and keep it OPEN
  until Play frames exist. Also fix the sheet's "fallback to the player's own clothes"
  wording: `d27cc07a` removed that fallback.

### Row 3 - No fake hair or collar blocks

- **Claim:** No `HG_Collar`, no `HG_Hair` model and no other fake welded hair, collar or
  dressing blocks appear on the rig in Edit or Play.
- **Status in sheet:** PASS - clean still and spawn/respawn frames show the stock R6 body
  with no fake hair, collar or welded dressing blocks.
- **Proof in repo now:**
  - Sheet records the PC-chat final-session result.
  - `captures/r6-accept/proof.md` says no fake hair, collar or painted-colour objects
    existed in the place copy.
  - Repo source clean: `BlockyBody.luau` and `StarterCharacter.rbxmx` have no
    `HG_Collar`, `HG_Hair` or welded dressing blocks; `scripts/test/test_blocky_body.py`
    guards against their return after `d27cc07a`.
  - `docs/BLOCKY-BODY.md` records the Studio/place source check instructions.
- **Proof missing:** `final-row03-row04-clean-still.png` and the `after-f01-respawn-clean`
  frame are not in the repo; the sheet's "clean still" has no file here. There is no
  current exported place description to read the saved place's `BlockyBody` source.
- **Exact real check to close it:** In one Play pass, take the clean full-body still at
  spawn before any swing or movement and `after-f01-respawn-clean`; confirm no
  `HG_Collar`, no `HG_Hair`, no welded dressing blocks. Also open the saved place's
  `ServerScriptService.BetaServer.BlockyBody` source and confirm it has no `HG_Collar`,
  `HG_Hair` or `COLOURS`.
- **Recommended update:** Keep PASS, but note the named clean still is absent from the repo
  and the saved-place source check is still owed.

### Row 4 - No fixed jacket or white glove or shoe colours

- **Claim:** Torso, arms, hands, legs and feet show the owner's own avatar colours; no
  painted fixed jacket torso, blue trousers, white gloves or white shoes.
- **Status in sheet:** OPEN - the earlier session showed the owner's own look with no fixed
  paint or white gloves or shoes; the blocky look `2420d4c` now wears the flat public
  catalog pair (Shirt `122826810369690`, Pants `8844410314`; product-type checked, fallback
  to the player's own clothes) and is still NOT Play-verified; `captures/blocky-look/` is
  absent.
- **Proof in repo now:**
  - Old look: `captures/r6-accept/proof.md` records the earlier owner look.
  - Current code: `d27cc07a` and `BlockyBody.luau` apply only the catalog Shirt/Pants on a
    clean stock R6 description. They do not paint parts, weld glove/shoe blocks, or write
    part colours; `test_blocky_body.py` guards against fixed paint and welds.
  - The catalog shirt has white cuffs and the catalog pants have white shoes by design,
    so the row's "no white gloves or white shoes" wording now conflicts with the shipped
    look.
- **Proof missing:** `captures/blocky-look/` is absent; no Play still/frames of the
  catalog look on spawn and after respawn; the sheet still claims a fallback to the
  player's own clothes that `d27cc07a` removed.
- **Exact real check to close it:** In the same Play pass as row 2/3, take the clean still
  at spawn and `after-f01-respawn-clean`; confirm the body is the 7-part stock R6 rig
  wearing only the catalog Shirt/Pants, with no painted part colours (`COLOURS`), no
  glove/shoe blocks and no welded dressing. Record the actual clothes IDs seen.
- **Recommended update:** Rewrite the row and its pass condition to the shipped catalog
  look: "no fixed part paint, no white glove blocks, no welded dressing; only the checked
  classic Shirt `122826810369690` and Pants `8844410314`." Remove the "fallback to the
  player's own clothes" text. Keep OPEN until Play frames exist.

### Row 5 - Legs never pass the torso in walk or sprint

- **Claim:** During a walk and a full sprint, every leg part stays below the torso; no leg
  lifts through or clips into the torso on any frame.
- **Status in sheet:** PASS - legs never pass the torso in walk or sprint. Movement
  re-measured in the second Play proof: sprint lean 31.6 mean / 32 peak, hips ±6, torso
  ±10, stride separation walk 3.48 and sprint 3.83.
- **Proof in repo now:**
  - `captures/r6-accept/proof.md` records row 5 PASS from the first owner Play proof.
  - `captures/r6-accept/proof-fix.md` records the second proof movement re-measure
    (sprint lean 31.6/32, hips ±6, torso ±10, stride walk 3.48 / sprint 3.83, walk 17.0,
    sprint 26.1).
  - Gait code changed after those proofs: `4bbdcfc7` added ground-locked `MoveStride.luau`
    writing the two R6 hip `Motor6D` joints and `MovePose.STRIDE` walk 4.08 / sprint 5.02;
    `7ad278c3` corrected one cycle = one stride, contact separation 2.04/2.51, reach 2.0,
    lift 55, cadence 4.41/5.18 cycles/s; `393c3c51` wired direction stride kept rows.
  - `docs/MOVEMENT-AUDIT-PASS2.md`, `docs/MOVE-POSE.md`, `scripts/test/test_move_stride.py`
    (planted-share simulation share 1.000, drift 0.000; old reach 2.6 control fails),
    `scripts/test/test_movement_pass2.py`.
  - Real Play proof `captures/movement-r6/proof.md` (commit `321abb99`, synced code
    `6011ff69`) measured planted share 0.205 walk / 0.194 sprint (target 0.70) and stride
    separation 3.36 / 3.31 vs clip 4.08 / 5.02, both FAIL - but that run is **before**
    the gait fix commits.
- **Proof missing:** A real Play pass on current main (after `4bbdcfc7`, `7ad278c3`,
  `393c3c51`). The old leg/torso PASS was measured before `MoveStride` wrote the hips.
  The movement proofs' own debt is still open: planted share >= 0.70, stride separation,
  swing sole and 8 s sprint speed hold.
- **Exact real check to close it:** One Play pass on the newest saved place with current
  code. Pull `before-f02-walk-stride`, `before-f03-sprint-stride` and `after-f02-walk-hold`
  with a locked side-on camera and the nameplate out of frame; read every leg part's
  position against the torso on each frame. In the same pass (or the `captures/movement-r6/`
  rounds 16 and 19 runbook) measure planted share (target 0.70, drift <= 0.02), stride
  separation (clip 4.08 walk / 5.02 sprint per cycle), swing sole (1.03 ± 0.15 studs) and
  real walk 18 / sprint 26.
- **Recommended update:** Keep the historical PASS, but mark it **stale after the gait
  fixes** and add that frames/measurements from the new gait code are still owed. Link
  the open movement pass 2 debt in `docs/MOVEMENT-AUDIT-PASS2.md`.

### Row 6 - Stock R6 walk and run visible

- **Claim:** The stock R6 idle, walk and run animations show in Play; the legs and arms
  move in the stock R6 walk and run and do not look frozen or hand-posed.
- **Status in sheet:** PASS - walk and sprint show with real stride frames. Second Play
  proof movement re-measure: real walk speed 17.0, sprint 26.1.
- **Proof in repo now:**
  - `captures/r6-accept/proof.md` and `captures/r6-accept/proof-fix.md` record the owner
    Play PASS and the walk/sprint speeds.
  - Older stride frame folder `captures/r6-accept/frames-fix/` and clip `swing-fix.mp4`
    are named in the sheet and `proof-fix.md`, but absent from the repo.
  - After the gait fix, `MoveStride.luau` writes the hips and `MovePose.STRIDE`/`GAIT`
    drive the stride; `docs/MOVE-POSE.md` records "hips only, rest of limbs stock R6";
    tests `test_move_stride.py`, `test_movement_pass2.py`.
  - Real Play `captures/movement-r6/proof.md` (on `6011ff69`, before the gait fix)
    measured walk speed 17.1 / sprint 25.33, stride separation 3.36/3.31 (FAIL vs clip)
    and recorded the first true stride numbers; it is not a pass proof for the new gait.
- **Proof missing:** Play frames on current gait code showing real stride poses in walk
  and sprint; sprint speed held at ~26 for 8 s; the earlier `frames-fix/` and
  `swing-fix.mp4` are absent.
- **Exact real check to close it:** One Play pass on current code: pull
  `before-f02-walk-stride`, `before-f03-sprint-stride`, `after-f02-walk-hold`; confirm the
  leg and arm poses are real strides (stock R6 `Animate` plus `MoveStride` hips), read
  real ground speed over at least 8 s (walk 18 locked / recorded 17.0; sprint 26 locked /
  recorded 26.1, must hold for 8 s) and record stride separation and planted share.
- **Recommended update:** Keep PASS as historical, mark it **stale after the gait
  fixes**, and add that the real Play stride frames on current code and the 8 s sprint
  hold are still owed.

### Row 7 - Pickaxe swings one hit per click in a three-swing pattern

- **Claim:** One click (or tap) plays one full swing on `Right Arm`: raise, contact on
  frame 7, back to rest. Clicks repeat straight down, left diagonal, right diagonal, then
  straight down again; one click never chains into a second hit.
- **Status in sheet:** OPEN - the older PASS proved the 3-hit combo (second Play proof,
  after the `970bd20` `Right Shoulder.C0` fix; `captures/r6-accept/frames-fix/`,
  `swing-fix.mp4`); the new one-hit three-swing pattern needs the next PC Play proof.
- **Proof in repo now:**
  - Sheet design-change note (2026-12-16) says one click plays one hit and the pattern
    repeats down, left diagonal, right diagonal, then down again; resets after about 1 s
    without a click, on respawn and on re-equip.
  - `docs/PICKAXE-SWING-BLOCKER.md` passes 330, 331 and 332:
    - Pass 330 / `db177a50` (ledger row `pickaxe clip 8860 | 1`): R6 shoulder pitch takes
      clip 8860 `RightShoulder` directly (+60 / -30 / -30), stage 1 contact roll -40.
    - Pass 331 / `cdf8bb39` (ledger row `pickaxe clip 8860 | 2`): hardened
      `test_pickaxe_pose_8860.py`, locked grip/timing/one-hit test; rows 7 and 10 stay
      OPEN; no Studio Play.
    - Pass 332 / `fbddf08a` (ledger row `pickaxe clip 8860 | 3`): adds elbow -45, wrist
      +10 and torso twist +30 to the R6 sample and read-back attributes; stock R6 has no
      elbow or wrist joint, so those two do not move the arm; rows 7 and 10 stay OPEN.
  - Tests: `scripts/test/test_pickaxe_pose_8860.py`,
    `scripts/test/test_pickaxe_combo.py`, `scripts/test/test_pickaxe_juice.py`,
    `scripts/test/test_pickaxe_grip_swing.py`.
  - Real Studio Play proof `captures/pickaxe-clip-8860/proof.md` / `proof.json`
    (`321abb99`, synced `6011ff69`, 2026-12-16 22:50 UTC): grip pass, timing/hit pass
    (one click, contact frame 7 at 0.2333 s, `MineStr` 0 -> 1), no-overhead pass, but the
    pose FAILED the clip (shoulder pitch 0/+15/-75/-95/0, roll 1.45, pick head +4.98
    above sole / +1.78 ahead of hip, 5.40 studs from the seam). That proof is before the
    pass 330-332 fixes.
  - Older 3-hit PASS: `captures/r6-accept/proof-fix.md` (report only; frames absent).
- **Proof missing:** A real Studio Play pass on current main (`db177a50` + `cdf8bb39` +
  `fbddf08a` and the one-hit pattern) is missing. The repo has no frames for row 7 on
  current code; the clip 8860 proof is a pre-fix FAIL; the older 3-hit PASS does not
  cover the one-hit rule.
- **Exact real check to close it:** One real Play pass at a seam on the newest saved
  place. Click once: confirm one full swing with raise, contact on frame 7 (0.2333 s) and
  rest; confirm no second hit starts by itself (one click, one hit). Click three times,
  one swing each: confirm straight down, left diagonal, right diagonal, then straight
  down. Read shoulder C0 pitch at frames 4 / 7 / 12 (+60 / -30 / -30), contact roll -40,
  `HG_SwingRootTwist` ~ +30, pick head above sole vs +0.64 and ahead of hip vs +2.87, and
  seam distance. Save five frames under a new `captures/` proof folder per
  `docs/PLAY-PROOF-PROTOCOL.md` plus the `before-f04`..`before-f06`/`after-f04`..`after-f06`
  frames named in `docs/R6-ACCEPTANCE.md`.
- **Recommended update:** Keep OPEN. Record pass 331/332 as `TEST ONLY` and
  `captures/pickaxe-clip-8860` as a pre-fix FAIL; note the one-hit rule and the clip
  8860 pose read-back are the check.

### Row 8 - No yellow trail or aura

- **Claim:** No yellow swing trail, no `SwingTrail` part, no `HG_Slash` ribbon and no
  bright pickaxe aura or glow appear during or after a swing, after a respawn or after an
  unequip/re-equip.
- **Status in sheet:** PASS - no trail and no aura. Also no trail in the row 7 second
  Play proof.
- **Proof in repo now:**
  - `captures/r6-accept/proof.md` records row 8 PASS from the owner's first Play proof.
  - Source cleared at `5f83ead` (2026-12-16 03:16 UTC): no `SwingTrail` pool,
    `HG_Slash` Trail, `HG_Aura` PointLight or trail/aura builders in
    `projects/hidden-gems-beta/src/client/MineLifeClient.luau` and
    `PickaxeJuiceClient.luau`; respawn/re-bind guards in `scripts/test/test_pickaxe_juice.py`.
  - Config-only leftovers remain in `projects/hidden-gems-beta/src/shared/PickaxeJuice.luau`
    (`trail = true`, `aura = true`, profile `glow`/`trailWidth`/`trailLife`/`aura`), and
    tests still read some of those values; the client does not read them to build objects.
- **Proof missing:** No Play frames in the repo for the final session; the PASS predates
  the pickaxe pose/pass 330-332 changes (`db177a50`, `cdf8bb39`, `fbddf08a`) and the
  result has not been re-looked on current main.
- **Exact real check to close it:** In the same Play pass as rows 7 and 9, pull
  `before-f01-spawn-idle-hold`, `before-f04`..`before-f06`, `after-f01-respawn-clean` and
  `after-f04`..`after-f06`; confirm no yellow trail, aura, `SwingTrail`, `HG_Slash` ribbon
  or bright glow during or after a swing, after respawn and after re-equip.
- **Recommended update:** Keep PASS, note that the PASS is from the earlier owner session
  and current Play frames are still owed; optionally record the config-only leftovers in
  `PickaxeJuice.luau` as harmless but open to cleanup.

### Row 9 - Pickaxe stays in the right hand

- **Claim:** The pickaxe stays gripped in the R6 right arm (`Right Arm`) through idle,
  walk, sprint and swing; it never drops, floats or jumps to the left hand or back.
- **Status in sheet:** PASS - pickaxe stays in the right hand through idle, walk, sprint
  and swing before and after a respawn and after a re-equip; no drop, float or left-hand
  jump.
- **Proof in repo now:**
  - `captures/r6-accept/proof.md`, `captures/r6-accept/proof-fix.md` and the sheet record
    the owner Play results.
  - Real Studio Play `captures/pickaxe-clip-8860/proof.md` (on `6011ff69`) measured grip
    pass: `Right Arm` -> `Handle`, tool Wood Pickaxe, fist-to-handle 1.398 studs
    constant, pick head above the hand in all five samples; no left-hand jump seen in
    that pass.
  - Grip locked at `0` out / `45` forward in `e04d3ac` (ledger `re-apply R6 | grip`,
    `PC ONLY captures/r6-reapply/06-swing-contact.jpg`, absent from repo); `Pickaxe.luau`
    and `test_pickaxe_grip_swing.py` guard the grip.
  - `PickaxeSwing.attach` requires ToolId pickaxe and a BasePart Handle; `Pickaxe.grip`
    attaches only to the equipped `Right Arm` (movement rounds 6/7/14/15; pickaxe pass 1
    rounds 16/19; pickaxe pass 2 rounds 6/14).
- **Proof missing:** Live Play frames on current main through idle, walk, sprint, swing
  and after respawn and re-equip; the named `captures/r6-accept/final` frame list is
  absent; `captures/r6-reapply/06-swing-contact.jpg` is absent.
- **Exact real check to close it:** In one Play pass before and after one respawn, pull
  `before-f01`..`before-f06` and `after-f01`..`after-f06` (or the row 9 frame list in the
  sheet); read the tool's grip joint on every frame: Part0 `Right Arm`, Part1 `Handle`,
  fist-to-handle distance constant, pickaxe never in the left hand, never in the
  Backpack, never floating or dropped.
- **Recommended update:** Keep PASS, note that the Play grip evidence is from
  `6011ff69` / the owner report and the full before/after frame list is still owed.

### Row 10 - Swing works after a respawn

- **Claim:** After one death and respawn, and after an unequip/re-equip, the next single
  click plays the straight-down swing (one hit) with the pickaxe in the right hand; the
  pattern resets to straight down on respawn and re-equip; no missing arm motion, no
  yellow trail and no aura.
- **Status in sheet:** OPEN - the older PASS proved the 3-hit combo after respawn and
  re-equip; the new one-hit pattern reset needs the next PC Play proof.
- **Proof in repo now:**
  - `docs/PICKAXE-SWING-BLOCKER.md` pass 332 explicitly says rows 7 and 10 stay OPEN;
    passes 331/332 are `TEST ONLY` (ledger rows `cdf8bb39`, `fbddf08a`).
  - Repo code: `MineLifeClient` resets the pattern and stops its loop on
    `CharacterAdded` and tool `Unequipped`; `PickaxeSwing.release` restores the R6 right
    arm; `PickaxeClip` holds the one-hit timing (20 frames at 30 fps, contact frame 7),
    reset about 1 s, on respawn and re-equip.
  - Tests: `scripts/test/test_pickaxe_combo.py`, `test_pickaxe_pose_8860.py`,
    `test_pickaxe_juice.py`.
  - Older 3-hit report: `captures/r6-accept/proof-fix.md`; frames and clip are absent.
  - `captures/r6-accept/final/proof.md` is a reconstructed map-audit round 6 proof, not
    a swing/respawn proof.
- **Proof missing:** One real Play session on current main with one death, a 4.0 s
  respawn and an unequip/re-equip; no frames exist for the one-hit reset.
- **Exact real check to close it:** One Play pass: die once, wait for the complete
  respawn, unequip and re-equip the pickaxe, then click three times (one swing each).
  Pull `after-f01-respawn-clean`, `after-f03-unequip-reequip-hold`,
  `after-f04-swing-click1-down`, `after-f05-swing-click2-left`,
  `after-f06-swing-click3-right` (plus the before frames). Confirm the next click after
  respawn and after re-equip is straight down, one hit only, contact on frame 7, arm
  raised, pickaxe in the right hand, no trail or aura; then left diagonal and right
  diagonal.
- **Recommended update:** Keep OPEN. The pass 332 record already agrees; the one-hit
  reset Play proof is the only close.

## Cross-check with docs/PROOF-LEDGER.md

`python3 scripts/proof_ledger.py --check` reports: `PLAY FRAME: 0 rows; PC ONLY: 2 rows;
TEST ONLY: 183 rows` (count at this audit's rebase onto `34e6c3d4`; the map pass 7 rows
are `TEST ONLY`). The ledger and the acceptance sheet mostly agree that no R6
acceptance row has a repo-play frame proof. Disagreements and gaps to fix in a later
record commit (not edited here):

| item | ledger says | acceptance sheet says | audit view |
| --- | --- | --- | --- |
| R6 acceptance final proof | no ledger row for `captures/r6-accept/final/proof.md` or `final-proof.json` | sheet says the PC-chat final proof file at that path is absent and must be committed | the path is now present (`dacd23ba`) but is a **map-audit round 6** proof (BETA v757, no frames), not the R6 acceptance proof. The sheet's sentence is stale. Add a ledger note or rename the R6 final proof path so the two do not collide. |
| re-apply R6 body / grip | two `PC ONLY` rows (`2420d4c`, `e04d3ac`): `captures/r6-reapply/01-stand-front.jpg`, `02-stand-side.jpg`, `03-walk.jpg`, `06-swing-contact.jpg` | rows 1, 9 rely on the PC-chat report; sheet says `captures/r6-reapply/` is absent | Both agree the files are absent from the repo. `proof_ledger.py --check` passes because `PC ONLY` paths count without failing. No row closes from these files until they are committed or re-captured. |
| blocky look `d27cc07a` | no ledger row for the R6 reblock (`d27cc07a`); only the older re-apply R6 body row `2420d4c` | rows 2 and 4 still mention `2420d4c` and a fallback to the player's own clothes | Out of date on both sides. Add a ledger row for `d27cc07a` (`TEST ONLY`, no Play frames) and update the sheet rows; `docs/BLOCKY-BODY.md` and `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` also still carry some old fallback text. |
| movement pass 2 | no ledger rows for `4bbdcfc7`, `7ad278c3`, `393c3c51`; ledger covers movement on R6 rig rounds 1-20 and movement pass 1 rounds 1-20 only | rows 5 and 6 still quote the older Play measure (stride 3.48/3.83, sprint lean 31.6/32) | Add ledger rows for the movement pass 2 rounds / gait commits (`TEST ONLY`) so the ledger and the sheet do not silently skip the hip-writing gait change. |
| pickaxe passes 331/332 | ledger rows for `db177a50` (clip 8860 round 1), `cdf8bb39` (round 2), `fbddf08a` (round 3), all `TEST ONLY` | rows 7 and 10 OPEN; sheet does not name passes 331/332 | Agree: no Play frame; rows 7 and 10 stay OPEN. The sheet's older "PASS" text is the 3-hit build only. |
| real Play proofs in repo | ledger has no row for `captures/pickaxe-clip-8860/` (real Play, result FAIL pose) or `captures/movement-r6/` (real Play, rounds 16-20; planted share and stride FAIL on `6011ff69`) | sheet mentions neither folder outside row 7's older proof; its movement rows quote the older 3.48/3.83 numbers | Add record rows or notes to the ledger for these two real Play proofs. They are not PASS rows; they are the pre-fix measurements the next Play pass must beat. |
| `PLAY FRAME` count | 0 rows | sheet says all ten pass from PC-chat report and no local frames | Agree with the repo reality: no `PLAY FRAME` path exists in the ledger. Do not claim a row closed from a `TEST ONLY` or `PC ONLY` row. |

## Recommended acceptance-sheet updates (not applied here)

1. Remove or qualify the header and final "all ten rows PASS / milestone accepted" text.
   The table itself has rows 2, 4, 7 and 10 OPEN; the R6 milestone is not closed in the
   repo record.
2. Fix the final-proof path statement: `captures/r6-accept/final/proof.md` now exists
   (`dacd23ba`) and is a reconstructed map-audit round 6 proof at BETA v757 with no
   frames. It does not verify any R6 acceptance row. Keep the PC-chat R6 acceptance proof
   listed as missing.
3. Rewrite rows 2 and 4 for the shipped `d27cc07a` look: clean stock R6 body + classic
   Shirt `122826810369690` + classic Pants `8844410314`, with no fallback to the owner's
   own clothes. Keep them OPEN until Play frames exist.
4. Mark rows 5 and 6 PASS as historical and stale after `4bbdcfc7`, `7ad278c3` and
   `393c3c51`; add the current gait Play proof debt (planted share >= 0.70, stride
   separation, leg/torso frames, 8 s sprint hold).
5. Add passes 331/332 (`cdf8bb39`, `fbddf08a`) and `captures/pickaxe-clip-8860` to the
   row 7/10 notes; keep both OPEN.
6. Note that rows 1, 3, 8 and 9 keep their historical PASS but have no frames in the
   repo (`captures/r6-reapply/`, `captures/r6-accept/frames-fix/`, `swing-fix.mp4`, the
   `final-*` frames and clean still are absent).
7. Add the `docs/PROOF-LEDGER.md` rows listed above in a later record commit so the
   ledger, the acceptance sheet and the real Play proof folders agree.

`docs/MAP-AUDIT-R6-CLOSE.md` (lines 24, 204) and `docs/MAP-AUDIT-20.md` (line 377) also
repeat the "all ten rows PASS / milestone accepted" claim. They need the same correction
in a later record commit; they were not edited here.

## Checks run for this audit

- `python3 scripts/proof_ledger.py --check` -> PASS (see counts above).
- Repo reads only: `CLAUDE.md`, `RULES.md`, `docs/R6-ACCEPTANCE.md`,
  `docs/PROOF-LEDGER.md`, `docs/PICKAXE-SWING-BLOCKER.md`,
  `docs/MOVEMENT-AUDIT-PASS2.md`, `docs/BLOCKY-BODY.md`, `docs/PLAY-PROOF-PROTOCOL.md`,
  `docs/MOVEMENT-PLAY-PROOF.md`, `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`, the
  capture proof files named above, and `git log` / `git show --stat` for the named commits.
  `START-HERE.md` is not present at the repo root on `9617c8d2`.
- No Studio, no Play, no game code, no locked numbers, no edit to
  `docs/R6-ACCEPTANCE.md`, `SAVE-LOCK.md` or `BOARD-BOOFY.md`.
