# Pickaxe Feel Pass 75 (TEST ONLY)

Pickaxe feel pass 75, repo side only, on main. Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and
docs. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new
parts, no movement, mine, model, Tools or protected `Pickaxe.luau` edits. TEST ONLY, 0 Studio Play
frames, no save, no publish.

Fix commit: `39bf171a5`. Date: 2026-12-18 21:52 CST (Friday).

## What the player reported

The player reported the pickaxe still going low at rest and flipping between head-up and head-down
in motion. Pass 74 fixed the idle rest direction, but three gaps remained:

1. State head terms (`headLift`, `headBack`, `bend` from walk, run, jump and land) never reached the
   pass 74 head-up handle axis, and nothing capped the axis when states changed.
2. State offsets were added per frame from impulses (`walkPush`, `runPush`, `land`, `landRest*`) with
   no shared blend, so idle, walk, run, jump and land could step the carry.
3. `carryShoulderC0` built the arm grip target in world axes while `carryBasis` built the handle grip
   in torso space, so turning the character pulled the arm target off the handle. Also the carry
   dropped its weight to the hand rest pose over 0.12 s when a swing started, snapping into windup.

## What changed

### PickaxeCarry.luau

- New constants: `FEEL_PASS_75 = 75`, `REST_HEAD_MIN_UP = 0.86`, `BLEND_HEAD_PERTURB = 0.05`,
  `STATE_BLEND_SECONDS = 0.12`, `SWING_BLEND_SECONDS = 0.20`, `HEAD_CLEAR_SIDE = 1.02`,
  `HEAD_CLEAR_UP = 1.15`, `CARRY_C1_X = 1.265`.
- `blendPoseState(st, feel, step)` smooths `lift`, `back`, `side`, `dip`, `pull`, `headLift`,
  `headBack` and `bend` with `smoothValue` over `STATE_BLEND_SECONDS` each frame before `carryBasis`.
  It is called right after `feelPose` in `step`.
- `carryBasis`: the state head terms enter the pass 74 head-up axis at `BLEND_HEAD_PERTURB` gain
  (capped +/-0.12 each), the torso-local axis is clamped to `Y >= REST_HEAD_MIN_UP 0.86`, and the
  head end is pushed clear of the cheek, shoulder and torso in torso space (`x >= HEAD_CLEAR_SIDE
  1.02`, `y >= HEAD_CLEAR_UP 1.15`). Worst blend pose stays at about x 1.54, y 1.58; idle sits at
  x 1.60, y 1.57 torso-local.
- `carryShoulderC0`: the grip target now rotates with `torso.CFrame.Rotation`, matching `carryBasis`,
  so the right arm points at the same grip point at every facing.
- `step`: while `swingingNow`, carry weight eases to the hand pose over `SWING_BLEND_SECONDS 0.20`
  instead of the 0.12 s off-blend snap; the fast off-blend stays for a hidden or unequipped tool.
- New attribute `HG_PickCarryBlend` (blend weight 0..1) and print
  `[Carry] feel pass 75 ready: idle, walk, run, jump, land and windup blend head-up over the shoulder with capped state offsets, head clear of cheek, shoulder and torso, torso-space shoulder grip, smooth swing blend`.

### PickaxeJuice.luau and PickaxeJuiceClient.luau (swing review)

Review found two clear defects; pass 73/74 slash and impact look was kept.

- Slash white arc: pass 73 vertical white values stay (`slashVertical 1`, span 0.92, white 0.82,
  core 0.55, rim 0.12, right 0.10, lift 0.06, edge 0.22). New `slashLingerCap = 1.10` clamps the
  linger after stage/streak afterglow so it stays about one second. New `slashCleanupPad = 0.05` and
  `maxDelay` tracking make the cleanup wait `seconds + maxDelay + cleanupPad`, so the slowest tail
  segment finishes its fade instead of being parked early.
- Impact: pass 73 stronger values stay (`impactStarPunch 0.08`, `impactFramePop 0.18`,
  `impactBarPop 0.15`, `impactHoldAdd 0.015`) and the break cues stay stronger (`impactBreaking`).
  Clear defect fixed: the 0.06 s impact frame cleanup hid the white hit bar and cancelled its tween
  while the bar's own 0.14 s fade was still running. Now frame cleanup hides only the frame and
  tint; the bar hides after `barSeconds + impactBarCleanupPad 0.03` under its own token and tween
  check. New config `impactBarCleanupPad = 0.03`.

### Tests (15 new, fail first)

- `scripts/test/test_pickaxe_feel_pass75_base.py` (3 tests, lifted from pass 74 base) and
  `test_pickaxe_feel_pass75_round01..12.py` (12 tests). Failing first on the pre-fix source:
  `Ran 15 tests in 0.030s FAILED (failures=10)` (base 3, r11 kept-values and the old-code R6
  contract r10 passed on pre-fix source; all new-fix checks failed). After fix:
  `Ran 15 tests in 0.019s OK`.
- Updated stale pin `test_pickaxe_anim_pass1_round17.py` for the pass 75 slash cleanup delay.
- Focused pickaxe: `Ran 1821 tests in 1.937s OK (skipped=227)`.
- Focused movement with base: `Ran 65 tests in 0.264s OK`.
- Proof ledger + queue + heading tests + count mirror 8729.

### Proof frames (`captures/pickaxe-feel-pass75/`)

- 16 source SVG mockups with `frame.svg` and `note.md` each: 4 summary frames (`blend-states`,
  `head-clearance`, `slash-3-angles`, `impact-stronger`) and `r01`..`r12`; plus `NOTES.md`,
  `LOOK-CHECK.md`, `look-check.svg`, `logs/` (`fail-first.log`, `pass75.log`,
  `focused-pickaxe.log`, `focused-movement.log`), `make_frames.py` and `update_docs.py`.
- Frames are source mockups, not live Studio Play. 0 Studio Play frames here.

## Content flags left open

- Shared CC0 tier silhouette (pickaxe head shape reads the same across tiers).
- Flat Slate contrast on obsidian and uranium tiers.
- Thin 0.285 stud CC0 edge on the pickaxe head.
- Pass 73/74/75 look still needs live Studio Play on TahaLaptop.

## Play check for pass 75 (owed on TahaLaptop)

1. Stand idle: pickaxe head up over the right shoulder, not hanging low.
2. Walk, then run: head stays up over the shoulder; no flip to head-down between steps.
3. Jump and land: the pickaxe blends through the air and landing without dropping or flipping.
4. Swing while moving and from idle: windup blends from the shoulder pose into the swing without a
   head-down flick, and the carry returns head-up after the swing.
5. Turn in place and walk in a circle: the right arm stays on the grip at every facing.
6. Swing down, left and right: white vertical arc lingers about one second, fully fades out, and
   does not vanish abruptly; one arc per swing.
7. Hit a seam or ore: star and hit bar pop; the white bar fades for its own short life and is not
   cut off when the screen flash ends.
8. Break a seam: break cues stay stronger than a normal hit.
9. R6 check: stock R6 only, joint C0 only, no Right Shoulder.Transform, no R15; Output shows the
   pass 75 carry ready line; `HG_PickCarryBlend` reads 1 at rest.
