from pathlib import Path

FIX = "97cfa79fd"
STAMP = "2026-12-18 19:09 CST (Friday)"
B = "2026-12-18 19:09"
CARRY = "136303 B, sha256 `b7a4fa5d1a70726a`"
JUICE = "39568 B, sha256 `d34d7320e75d8836`"
CLIENT = "171275 B, sha256 `1568efea2e525129`"

summary = ("pickaxe feel pass 73 closed on the repo side after base check: idle rest clears cheek and torso "
           "from 3 angles (+4 deg out roll, +0.04 side, +0.03 lift), walk/run/jump/land carriage capped to "
           "side -0.06..+0.10, back -0.12..+0.08 and head +/-0.08, slash is a cleaner right-side lifted "
           "vertical white C with pure white ends, impact is stronger (star x1.312 first / x1.215 follow, "
           "frame x1.18, bar x1.15, hold 0.060 s); proof frames and notes, count mirror 8538, checks green, TEST ONLY")

feel = Path('docs/PICKAXE-FEEL.md')
s = feel.read_text(encoding='utf-8')
anchor = '## Pass 72 feel and look pass (19 Dec 2026)\n'
assert anchor in s
block = '''## Pass 73 feel and look pass (18 Dec 2026)

Pass 73 continues the Master direction polish on main after pass 72 (`fa22cd3de`, merged with
origin `8016e6f4e`). It reviews the idle rest from three camera angles, tightens walk, run, jump
and land carry so the pickaxe stays clear of the body and camera, makes the vertical white slash
a cleaner right-side C arc, and makes the impact pop, frame, bar and hold clearly stronger. Work
is only in `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau`, their tests and
docs, in byte-identical BETA and map copies. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement, mine or
model edits. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass73_base.py` (lifted from pass 72 base to the pass 73
  known-good pins) runs first and passes: `Ran 3 tests OK`. v794 baseline hashes unchanged and
  PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected
  `Pickaxe.luau` `153f021c...`; arm-follow fix; hold constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.

### 1. Idle pose from several camera angles (PickaxeCarry.luau)

- Pass 72 rest values stay (`SHOULDER_GRIP (1.42, 0.32, -0.58)`, arm reach 0.78, head dir
  `(0.08, 0.62, 0.78)`, rest tilt 6 / yaw -4 / roll -8).
- `REST_OUT_DEG = 4` adds a small outward roll after the pass 72 handle matrix, clamped
  -10..+10, so the pick face clears the cheek from front, side and three-quarter views.
- `REST_CLEAR_SIDE = 0.04` and `REST_CLEAR_LIFT = 0.03` move the grip 0.04 right and 0.03 up in
  both carry builders (`carryBasis` and `carryShoulderC0`), keeping the shaft right of the head
  block and torso and the head clear of the shoulder in three-quarter view.
- Frame: `captures/pickaxe-feel-pass73/frames/idle-multi-angle/`.

### 2. Walk, run, jump and land carry clear of body and camera (PickaxeCarry.luau)

- `CARRY_BODY_SIDE_MIN = -0.06`: side offset never pushes toward or across the torso (was -0.12).
- `CARRY_GAIT_SIDE_CAP = 0.10`: tighter side cap after the pass 72 cap so gait offsets stay in a
  right-shoulder lane.
- `CARRY_CAMERA_BACK_MAX = 0.08`: back offset never moves past +0.08 toward the camera (was
  +0.12), so the pick head cannot back into a close third-person camera.
- `CARRY_HEAD_CAP = 0.08`: `headLift`, `headBack` and `bend` are clamped in `carryBasis` before
  the head axis is built, so the head cannot whip far while running, jumping or landing.
- Frame: `captures/pickaxe-feel-pass73/frames/carry-body-camera/`.

### 3. Slash: clean right-side lifted vertical white C from 3 angles (PickaxeJuice, PickaxeJuiceClient)

- New config keys: `slashVerticalRight = 0.10`, `slashVerticalLift = 0.06`,
  `slashVerticalEdge = 0.22`.
- On the camera plane the vertical arc shifts 0.10 studs right and lifts 0.06 studs, so the C
  sits right of the character and runs from head height down past the hip from front, side and
  three-quarter views.
- Outer segments mix a further 0.22 toward pure white after the rim lerp, so both ends of the
  crescent read crisp white next to the pass 72 white core and base. One arc per swing, existing
  7 segments and pools, no Trail/Aura/Attachment/new parts.
- Frames: `slash-3-angles-clean/`, `r07`..`r09`.

### 4. Impact clearly stronger (PickaxeJuice, PickaxeJuiceClient)

- New config keys: `impactStarPunch = 0.08`, `impactFramePop = 0.18`, `impactBarPop = 0.15`,
  `impactHoldAdd = 0.015`.
- Star: pass 72 first/follow pop plus `x (1 + 0.08)` punch = x1.312 on a first hit and x1.215 on
  a follow-up, so the burst reads clearly stronger than mid while follow-ups stay smaller.
- Frame and bar: full-screen impact frame scale is multiplied by 1.18 (clamp 1.8); hit bar width
  and height are multiplied by 1.15 before the bar size is set, so the frame and white bar land
  bolder at the hit point.
- Hold: `impactHoldAdd 0.015` adds to the pass 72 `impactStarHold 0.045`, so the crisp star sits
  about 0.060 s before the fade tween starts; cleanup delay uses the same `starHold`.
- Frames: `impact-stronger/`, `r10`..`r12`.

### Captures, checks and flags (`captures/pickaxe-feel-pass73/`)

- 16 fresh frames, each with `frame.svg` and `note.md`: 4 summary frames (idle 3 angles, slash 3
  angles, stronger impact, body/camera bounds) and 12 round frames; `NOTES.md`, `LOOK-CHECK.md`
  and `look-check.svg` added. Frames are source SVG mockups, not live Studio Play captures; live
  pass 73 look is owed on TahaLaptop, and the guardian is taking real Play frames of pass 72.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK,
  base + 12 = `15 OK`; focused pickaxe `Ran 1791 tests OK (skipped=211)`; movement with base
  `Ran 65 tests OK`; new prints `[Carry] feel pass 73 ready: ...` and `[Juice] feel pass 73
  ready: ...`; count mirror 8538 (`test_count_mirror` 2 OK); `proof_ledger.py --check` clean;
  `queue_check.py` `QUEUE OK`; heading tests OK.
- Still weird: source mockups only, 0 live Play frames here; shared CC0 tier silhouette, flat
  Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect
  scripts. Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine lighting, mine
  mouth and seam colours not touched. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected
  `Pickaxe.luau`, movement and Tools/model untouched.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding='utf-8')

led = Path('docs/PROOF-LEDGER.md')
l = led.read_text(encoding='utf-8')
header = '| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n'
assert header in l
rows = [('pickaxe feel pass 73 base', '0',
         'Fault: pass 73 needed the v794-base carry build, pickaxe position and pre-feel movement checked first. Fix: test_pickaxe_feel_pass73_base.py pins baseline/pickaxe-v794 hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau 153f021c..., arm-follow fix, hold constants and clip locks; base 3 tests OK, movement with base 65 tests OK.')]
rf = [
    ('Idle extra outward roll', 'PickaxeCarry adds REST_OUT_DEG 4 after the pass 72 handle matrix, clamped -10..+10', 'r01-idle-out-roll', 'round01'),
    ('Idle grip side clearance', 'PickaxeCarry adds REST_CLEAR_SIDE 0.04 in both carryBasis and carryShoulderC0 grip builders', 'r02-idle-side-clear', 'round02'),
    ('Idle grip lift clearance', 'PickaxeCarry adds REST_CLEAR_LIFT 0.03 in both carryBasis and carryShoulderC0 grip builders', 'r03-idle-lift-clear', 'round03'),
    ('Carry body side min', 'PickaxeCarry adds CARRY_BODY_SIDE_MIN -0.06 and keeps side from crossing toward the torso in feelPose', 'r04-body-side-min', 'round04'),
    ('Gait and camera caps plus Carry print', 'PickaxeCarry adds CARRY_GAIT_SIDE_CAP 0.10 and CARRY_CAMERA_BACK_MAX 0.08 after pass 72 caps; pass 73 ready print', 'r05-gait-camera-caps', 'round05'),
    ('Carry head swing cap', 'PickaxeCarry adds CARRY_HEAD_CAP 0.08 clamping headLift, headBack and bend in carryBasis before head axis', 'r06-head-swing-cap', 'round06'),
    ('Vertical slash right shift', 'PickaxeJuice adds slashVerticalRight 0.10; slash shifts vertical arc right on camera plane before clearance', 'r07-slash-right', 'round07'),
    ('Vertical slash lift', 'PickaxeJuice adds slashVerticalLift 0.06; slash lifts vertical arc before clearance', 'r08-slash-lift', 'round08'),
    ('Vertical slash pure white ends', 'PickaxeJuice adds slashVerticalEdge 0.22; slash mixes rim toward pure white after rim lerp', 'r09-slash-edge-white', 'round09'),
    ('Impact star punch', 'PickaxeJuice adds impactStarPunch 0.08 multiplying star size after pass 72 first/follow pop', 'r10-impact-star-punch', 'round10'),
    ('Impact frame and bar pop', 'PickaxeJuice adds impactFramePop 0.18 and impactBarPop 0.15; frame scale x1.18, bar width/height x1.15', 'r11-impact-frame-bar', 'round11'),
    ('Impact hold add and Juice print', 'PickaxeJuice adds impactHoldAdd 0.015 to impactStarHold so star holds about 0.060 s; pass 73 ready print', 'r12-impact-hold', 'round12'),
]
for title, fix, slug, test in rf:
    rows.append(('pickaxe feel pass 73', test[-2:],
                 f'Fault: {title} was off or mid before pass 73. Fix: {fix}; proof frame frames/{slug}/frame.svg; focused test test_pickaxe_feel_pass73_{test}.py failed first then passed.'))
led.write_text(l.replace(header, header + ''.join(f'| {a} | {b} | {c} | {FIX} | TEST ONLY |\n' for a, b, c in rows), 1), encoding='utf-8')

h = Path('docs/BUCK-HANDOFF.md')
ht = h.read_text(encoding='utf-8')
hblock = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 73 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeCarry.luau` ({CARRY}), `PickaxeJuice.luau` ({JUICE}) and `PickaxeJuiceClient.luau` ({CLIENT}). Pass 72 kept on main (`fa22cd3de`, merged with origin `8016e6f4e`). Idle: pass 72 rest kept plus `REST_OUT_DEG 4`, `REST_CLEAR_SIDE 0.04`, `REST_CLEAR_LIFT 0.03` in both carry builders. Carry: `CARRY_BODY_SIDE_MIN -0.06`, `CARRY_GAIT_SIDE_CAP 0.10`, `CARRY_CAMERA_BACK_MAX 0.08`, `CARRY_HEAD_CAP 0.08`. Slash: `slashVerticalRight 0.10`, `slashVerticalLift 0.06`, `slashVerticalEdge 0.22` on top of pass 72 vertical white arc. Impact: `impactStarPunch 0.08`, `impactFramePop 0.18`, `impactBarPop 0.15`, `impactHoldAdd 0.015` (star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s). R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment/new parts, no movement edits.
- **Base check first:** `test_pickaxe_feel_pass73_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 round tests `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1791 tests OK (skipped=211)`; BETA/map copies byte-identical; count mirror 8538 (`test_count_mirror` 2 OK); `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 73` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass73/` with 16 frames (idle 3 angles, slash 3 angles, stronger impact, carry bounds plus 12 round frames), per-frame `note.md`, `NOTES.md`, `LOOK-CHECK.md`, `look-check.svg`, logs. Frames are source SVG mockups, not live Studio Play.
- **Flagged weird:** frames are source mockups, live Play look owed on TahaLaptop; guardian is taking real Play frames of pass 72; shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags; Luau analyzer binary not on this VM; pass 54-72 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 73 files `PickaxeCarry` 136303, `PickaxeJuice` 39568, `PickaxeJuiceClient` 171275 (and pass 61-72 if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 73 checklist in `docs/PICKAXE-FEEL.md` (idle 3 angles, body/camera clearance in gait, right-side white vertical slash, stronger impact pop/frame/bar/hold); (3) Master look at pass 72 guardian Play frames and remaining tier/mesh flags; (4) pass 74 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

'''
h.write_text(hblock + ht, encoding='utf-8')

w = Path('docs/WHERE-WE-ARE.md')
wt = w.read_text(encoding='utf-8')
wblock = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 73 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` (136303 B), `PickaxeJuice.luau` (39568 B), `PickaxeJuiceClient.luau` (171275 B), BETA = map. Idle: +4 deg out roll, +0.04 side, +0.03 lift after pass 72 rest. Carry: side min -0.06, gait side cap 0.10, camera back max 0.08, head cap +/-0.08. Slash: right +0.10, lift +0.06, pure white ends 0.22. Impact: star punch x1.08 (first x1.312, follow x1.215), frame x1.18, bar x1.15, hold 0.045 + 0.015 = 0.060 s. R6 C0 only, no Transform/R15/movement edits.
- **Base check first:** `test_pickaxe_feel_pass73_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1791 tests OK (skipped=211)`; count mirror 8538 (2 OK); ledger and queue checks clean; heading tests OK; 13 `pickaxe feel pass 73` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass73/` with 16 frames + notes, `LOOK-CHECK.md`, logs. Source SVG mockups, not live Play.
- **Flagged weird:** live Play look owed on TahaLaptop; guardian pass 72 Play frames in progress; shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge remain content flags; guardian push owed; no save, no publish, no mine access.

'''
w.write_text(wblock + wt, encoding='utf-8')

b = Path('BOARD-BUFFY.md')
bt = b.read_text(encoding='utf-8')
bb = f'''### [{B}] FROM: BUCK

**claim holds; {summary}**

- **Pass 73 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` 136303 B, `PickaxeJuice.luau` 39568 B, `PickaxeJuiceClient.luau` 171275 B, byte-identical BETA/map. Idle: pass 72 rest kept plus `REST_OUT_DEG 4`, `REST_CLEAR_SIDE 0.04`, `REST_CLEAR_LIFT 0.03` in both carry builders, reviewed from front, side and three-quarter frames. Carry: `CARRY_BODY_SIDE_MIN -0.06`, `CARRY_GAIT_SIDE_CAP 0.10`, `CARRY_CAMERA_BACK_MAX 0.08`, `CARRY_HEAD_CAP 0.08` keep walk/run/jump/land clear of body and camera. Slash: `slashVerticalRight 0.10`, `slashVerticalLift 0.06`, `slashVerticalEdge 0.22` make one clean right-side lifted white vertical C with pure white ends from 3 angles. Impact: `impactStarPunch 0.08`, `impactFramePop 0.18`, `impactBarPop 0.15`, `impactHoldAdd 0.015`; star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s.
- **Base and checks:** base `Ran 3 tests OK`; fail-first 12 `FAILED (failures=12)`; after fix 12 round OK + base `15 OK`; focused pickaxe `Ran 1791 tests OK (skipped=211)`; movement with base `Ran 65 tests OK`; count mirror 8538 (2 OK); ledger/queue/heading checks clean; 13 `pickaxe feel pass 73` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass73/` 16 frames + notes + look check.
- **Watch:** idle rest from 3 angles, body/camera clearance in gait, right-side white vertical slash and stronger impact need live Play look on TahaLaptop; source frames are mockups only. Guardian pass 72 Play frames still in progress. Content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) stay open. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no movement edits; main BETA map mine untouched; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau` untouched; no save, no publish; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for pass 73 files into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop Play check; Master look at tier/mesh flags; pass 74 only if briefed.

'''
b.write_text(bb + bt, encoding='utf-8')

q = Path('plans/QUEUE-REPO.md')
qt = q.read_text(encoding='utf-8')
na = '## NOW\n\n'
assert na in qt
state = f'- **State 2026-12-18 19:09 CST:** pickaxe feel pass **73** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): idle rest clears cheek and torso from 3 angles (+4 deg out roll, +0.04 side, +0.03 lift); walk/run/jump/land carry capped to side -0.06..+0.10, back -0.12..+0.08 and head +/-0.08; slash is a cleaner right-side lifted white vertical C with pure white ends; impact stronger (star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s); 12 fail-first tests (15 with base), focused pickaxe `1791 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`; count mirror 8538; 13 `pickaxe feel pass 73` TEST ONLY ledger rows; 16 frames + notes under `captures/pickaxe-feel-pass73/`; live Play look owed on TahaLaptop; guardian push owed.\n'
qt = qt.replace(na, na + state, 1)
lines = qt.splitlines(keepends=True)
new = f'2. **Pickaxe: feel pass 73 closed on the repo side (`{FIX}`); idle rest reviewed from 3 angles with +4 deg out roll, +0.04 side and +0.03 lift; walk/run/jump/land carry capped to side -0.06..+0.10, back -0.12..+0.08 and head +/-0.08; slash is a cleaner right-side lifted vertical white C with pure white ends readable from 3 angles; impact is stronger (star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s); proof frames + per-frame notes under `captures/pickaxe-feel-pass73/`; pass 61-73 pickaxe files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 73 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags still need Master/guardian look; pass 74 only if briefed.**\n'
found = False
for i, line in enumerate(lines):
    if line.startswith('2. **Pickaxe: feel pass 72 closed'):
        lines[i] = new
        found = True
        break
assert found, 'queue item 2 not found'
q.write_text(''.join(lines), encoding='utf-8')
print('docs updated')
