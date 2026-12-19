from pathlib import Path
import re

FIX = "c7c86adc5"
STAMP = "2026-12-18 20:20 CST (Friday)"
B = "2026-12-18 20:20"
CARRY = "140475 B, sha256 `41f1b5d7922ec652`"
JUICE = "39568 B, sha256 `d34d7320e75d8836` (unchanged from pass 73)"
CLIENT = "171275 B, sha256 `1568efea2e525129` (unchanged from pass 73)"

summary = ("pickaxe feel pass 74 closed on the repo side: idle rest now uses the head-up hit shoulder direction "
           "(REST_HIT_PITCH_DEG 60, REST_HEAD_UP 0.10/0.96/0.25) in torso space, the shoulder write keeps the "
           "handle world pose, stray RightGrip welds are cleared and idle rest/head-up state is published; "
           "pass 73 gait caps, vertical white slash and stronger impact kept; proof frames and notes, count mirror 8573, TEST ONLY")

feel = Path('docs/PICKAXE-FEEL.md')
s = feel.read_text(encoding='utf-8')
anchor = '## Pass 73 feel and look pass (18 Dec 2026)\n'
assert anchor in s
block = '''## Pass 74 idle rest matches the head-up hit pose (18 Dec 2026)

Pass 74 responds to the guardian's real Play finding in BETA Studio: standing idle, the pickaxe hung
head-down at rest, while the seam-hit frames showed the head up over the shoulder as Master wants.
The pass makes the live idle rest use the same head-up shoulder read as the hit frames and keeps
pass 73's gait bounds, vertical white slash and stronger impact. Work is only in `PickaxeCarry.luau`
and its tests, in byte-identical BETA and map copies. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement, mine, model,
Tools or protected `Pickaxe.luau` edits. TEST ONLY, 0 Studio Play frames here, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass74_base.py` (lifted from pass 73 base) runs first and passes:
  `Ran 3 tests OK`. v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel
  movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow fix; hold
  constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.

### 1. Likely cause of the idle head-down hang

- The swing's seam-hit/windup frames show the head up because `PickaxeSwing` drives the R6 Right
  Shoulder C0 (pitch +60 at chamber) over the rest grip C0, which rotates the handle head axis to
  `(0, 0.966, 0.259)` in torso space (up and slightly back over the shoulder).
- The idle carry built its handle axis from a raw world-space sling vector in `carryBasis` and
  wrote the shoulder C0 in the same frame after reading the stale `Right Arm.CFrame`; that let the
  shoulder write and any late engine `RightGrip` weld hold a different C0 at rest than the carry
  target, so idle did not match the head-up hit read.

### 2. Idle rest fix (PickaxeCarry.luau)

- New constants: `FEEL_PASS_74 = 74`, `REST_HIT_PITCH_DEG = 60`, `REST_HIT_ROLL_DEG = 0`,
  `REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit`, `REST_WORLD_UP_MIN = 0.45`.
- `carryBasis` now builds the idle handle in torso space: the rest grip and head direction are
  rotated by `torsoCFrame.Rotation`, the head follows `REST_HEAD_UP` (dot > 0.995 with the hit-pose
  head axis), and if torso tilt drops world Y below `0.45` it falls back to the hit-derived head
  axis `CFrame.Angles(rad(60), 0, 0) * (0, cos45, -sin45)`. Pass 72/73 rest tilt 6, yaw -4, roll -8
  and +4 outward roll stay on top. Head end sits about `(1.77, 3.15, 0.13)`: right of the head
  block, above the shoulder and behind it, clear of cheek and torso.
- `step` keeps the handle world pose fixed when the carry shoulder C0 is written in the same frame:
  after the shoulder write it computes `predictedArm = torso.CFrame * shoulder.C0 * shoulder.C1:Inverse()`
  and left-multiplies `joint.C0` by `predictedArm:Inverse() * st.arm.CFrame` when not swinging.
- `dropStrayRightGrip` destroys any late `RightGrip` Weld/Motor6D under Right Arm, Handle or tool
  during idle/non-swing frames so a default hand weld cannot hold the old C0 over the carry pose.
- `HG_PickCarryIdleRest` and `HG_PickCarryHeadUp` (1 at idle rest) are published each frame; new
  print: `[Carry] feel pass 74 ready: idle rest matches the head-up hit pose in torso space, stray RightGrip cleared, shoulder and arm C0 stay locked on C0`.
- Pass 73 kept: `REST_OUT_DEG 4`, `REST_CLEAR_SIDE 0.04`, `REST_CLEAR_LIFT 0.03`,
  `CARRY_BODY_SIDE_MIN -0.06`, `CARRY_GAIT_SIDE_CAP 0.10`, `CARRY_CAMERA_BACK_MAX 0.08`,
  `CARRY_HEAD_CAP 0.08`; `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` are byte-unchanged
  (slash 0.10/0.06/0.22, impact 0.08/0.18/0.15/0.015).

### Captures, checks and flags (`captures/pickaxe-feel-pass74/`)

- 16 fresh frames, each with `frame.svg` and `note.md`: 4 summary frames (idle 3 angles, idle vs
  hit pose, vertical slash 3 angles, stronger impact) and 12 round frames; `NOTES.md`,
  `LOOK-CHECK.md` and `look-check.svg` added. Frames are source SVG mockups, not live Studio Play;
  live look is owed on TahaLaptop. Pointer doc: `docs/PICKAXE-FEEL-CAPTURES.md`.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK, base +
  12 = `15 OK`; focused pickaxe `Ran 1806 tests OK (skipped=211)`; movement with base `Ran 65 tests
  OK`; BETA/map copies byte-identical; count mirror 8573 (`test_count_mirror` 2 OK);
  `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK.
- Still weird: source mockups only, 0 live Play frames here; live Play look on TahaLaptop and
  guardian push into BETA Studio Edit (byte-verify, no save, no publish) are owed; shared CC0 tier
  silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags
  outside effect scripts. Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine
  lighting, mine mouth and seam colours not touched. `SAVE-LOCK.md`, Boofy's 13 read-only files,
  protected `Pickaxe.luau`, movement and Tools/model untouched.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding='utf-8')

Path('docs/PICKAXE-FEEL-CAPTURES.md').write_text(f'''# Pickaxe feel captures pointer (TEST ONLY)

This pointer lists where the pickaxe feel proof frames and notes live. No `PLAY FRAME` proof exists
for this lane: all frames are source SVG mockups, 0 live Studio Play frames here. No save, no publish.

- **Pass 74 (current, 2026-12-18):** `captures/pickaxe-feel-pass74/` - 16 frames under `frames/`
  with `frame.svg` and `note.md` each (idle 3 angles, idle vs hit pose, slash 3 angles, stronger
  impact, plus `r01`..`r12` round frames), `NOTES.md`, `LOOK-CHECK.md`, `look-check.svg`, logs
  under `logs/`, generators `make_frames.py` and `update_docs.py`. The pass 74 fix and Play
  checklist are in `docs/PICKAXE-FEEL.md` under "Pass 74 idle rest matches the head-up hit pose".
- **Pass 73:** `captures/pickaxe-feel-pass73/` - 16 frames + notes + `LOOK-CHECK.md` (idle 3
  angles, slash 3 angles, stronger impact, body/camera carry bounds, `r01`..`r12`).
- **Earlier passes (72, 70, ...):** `captures/pickaxe-feel-pass72/`, `captures/pickaxe-feel-pass70/`
  and earlier per-pass folders in the same pattern.
- Live Play look for pass 73 and pass 74 is owed on TahaLaptop; guardian push into BETA Studio Edit
  is owed (byte-verify, no save, no publish).
''', encoding='utf-8')

handoff = Path('docs/BUCK-HANDOFF.md')
h = handoff.read_text(encoding='utf-8')
entry = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 74 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeCarry.luau` ({CARRY}); `PickaxeJuice.luau` ({JUICE}) and `PickaxeJuiceClient.luau` ({CLIENT}). Likely cause: the idle carry built its handle axis from a raw world-space sling vector and wrote the carry shoulder C0 in the same frame after reading the stale Right Arm CFrame, so the shoulder write and any late engine RightGrip weld could hold a different C0 at idle than the carry target, while the swing's seam-hit/windup frames read head-up from the R6 Right Shoulder C0 over the rest grip. Fix: pass 74 constants `FEEL_PASS_74 74`, `REST_HIT_PITCH_DEG 60`, `REST_HIT_ROLL_DEG 0`, `REST_HEAD_UP 0.10/0.96/0.25`, `REST_WORLD_UP_MIN 0.45`; `carryBasis` builds the idle handle in torso space from the head-up hit direction with a world-up guard and keeps pass 72/73 rest tilt/yaw/roll/out; `step` locks the handle world pose across the carry shoulder C0 write with `predictedArm`, clears stray RightGrip welds, and publishes `HG_PickCarryIdleRest` and `HG_PickCarryHeadUp`; new print `[Carry] feel pass 74 ready: ...`. Pass 73 gait bounds, vertical white slash and stronger impact are unchanged.
- **Base check first:** `test_pickaxe_feel_pass74_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 round tests `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1806 tests OK (skipped=211)`; BETA/map copies byte-identical; count mirror 8573 (`test_count_mirror` 2 OK); `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 74` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass74/` with 16 frames, per-frame `note.md`, `NOTES.md`, `LOOK-CHECK.md`, `look-check.svg`, logs. Frames are source SVG mockups, not live Studio Play.
- **Flagged weird:** frames are source mockups, live Play look owed on TahaLaptop; guardian push of pass 72-74 files into BETA Studio Edit owed if not yet done; shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags; Luau analyzer binary not on this VM; pass 54-73 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 74 `PickaxeCarry` 140475 B (and pass 72/73 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 74 checklist in `docs/PICKAXE-FEEL.md` (idle rest head-up over shoulder matching hit frames, clear of cheek/shoulder/torso, no head-down hang; walk/run/jump/land bounds, vertical white slash, stronger impact); (3) Master look at remaining tier/mesh flags; (4) no pass 75 started. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

'''
assert h.startswith('## Update')
handoff.write_text(entry + h, encoding='utf-8')

where = Path('docs/WHERE-WE-ARE.md')
w = where.read_text(encoding='utf-8')
wentry = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 74 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` ({CARRY}), BETA = map; `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` unchanged from pass 73. Idle rest now uses the head-up hit pose direction in torso space, locks the handle world pose across the shoulder C0 write, clears stray RightGrip welds and publishes idle/head-up state. Likely cause: raw world-space idle sling plus same-frame shoulder C0 write and late default RightGrip could hold a different C0 at rest than the carry target, while the swing hit frames read head-up.
- **Base check first:** `test_pickaxe_feel_pass74_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1806 tests OK (skipped=211)`; count mirror 8573 (2 OK); ledger and queue checks clean; heading tests OK; 13 `pickaxe feel pass 74` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass74/` with 16 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Flagged weird:** live Play look owed on TahaLaptop; guardian push owed; shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge remain content flags; no save, no publish, no mine access.

'''
assert w.startswith('## Update') or w.startswith('- **Status')
where.write_text(wentry + w, encoding='utf-8')

board = Path('BOARD-BUFFY.md')
b = board.read_text(encoding='utf-8')
bentry = f'''### [{B}] FROM: BUCK

**claim holds; {summary}**

- **Pass 74 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` 140475 B, sha256 `41f1b5d7922ec652`, byte-identical BETA/map; `PickaxeJuice.luau` 39568 B and `PickaxeJuiceClient.luau` 171275 B unchanged. Likely cause: idle carry built its handle from a raw world-space sling vector and wrote the carry shoulder C0 after reading the stale Right Arm CFrame, so the shoulder write and a late engine RightGrip weld could hold a different C0 at rest than the carry target, while the swing seam-hit/windup frames read head-up over the shoulder. Fix: `REST_HIT_PITCH_DEG 60`, `REST_HEAD_UP 0.10/0.96/0.25`, `REST_WORLD_UP_MIN 0.45`; torso-space idle rest matching hit head direction (dot > 0.995), head clear of cheek/shoulder/torso; `predictedArm` keep-world lock after the shoulder write; stray RightGrip cleared; `HG_PickCarryIdleRest` and `HG_PickCarryHeadUp` published; pass 74 print. Pass 73 gait caps, vertical white slash and stronger impact kept.
- **Base and checks:** base `Ran 3 tests OK`; fail-first 12 `FAILED (failures=12)`; after fix 12 round OK + base `15 OK`; focused pickaxe `Ran 1806 tests OK (skipped=211)`; movement with base `Ran 65 tests OK`; count mirror 8573 (2 OK); ledger/queue/heading checks clean; 13 `pickaxe feel pass 74` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass74/` 16 frames + notes + look check; pointer `docs/PICKAXE-FEEL-CAPTURES.md`.
- **Watch:** idle rest head-up over shoulder matching hit frames, clear of cheek/shoulder/torso, walk/run/jump/land bounds, vertical white slash and stronger impact need live Play look on TahaLaptop; source frames are mockups only. Guardian push into BETA Studio Edit owed. Content flags stay open. R6 only, joint C0 only, no Transform, no R15, no movement/model/Tools edits; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau` untouched; no save, no publish; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for pass 74 files (and pass 72/73 if not yet in Studio Edit); TahaLaptop Play check; Master look at tier/mesh flags; pass 75 only if briefed.

'''
assert b.startswith('### [')
board.write_text(bentry + b, encoding='utf-8')

queue = Path('plans/QUEUE-REPO.md')
q = queue.read_text(encoding='utf-8')
done_anchor = '## DONE\n\n'
assert done_anchor in q
q_entry = f'''- Pickaxe feel pass 74 (repo side, TEST ONLY, {STAMP}): pass 73 kept; guardian real Play finding (idle head-down at rest vs head-up hit frames) fixed in byte-identical BETA/map `PickaxeCarry.luau` (`{FIX}`, 140475 B, sha256 `41f1b5d7922ec652`); pass 73 `PickaxeJuice` and `PickaxeJuiceClient` unchanged. Idle rest built in torso space from the hit pose head direction `REST_HIT_PITCH_DEG 60` / `REST_HEAD_UP 0.10/0.96/0.25` with world-up guard, head clear of cheek/shoulder/torso; `predictedArm` keep-world lock after shoulder C0 write; stray RightGrip cleared; `HG_PickCarryIdleRest`/`HG_PickCarryHeadUp` published. Base 3 OK, fail-first 12 `FAILED (failures=12)`, after fix 15 OK, focused pickaxe `1806 OK (skipped=211)`, movement with base `65 OK`; count mirror 8573; 13 `pickaxe feel pass 74` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass74/` 16 frames + notes + look check; pointer `docs/PICKAXE-FEEL-CAPTURES.md`; 0 Studio Play frames, no save, no publish.
'''
q = q.replace(done_anchor, done_anchor + q_entry, 1)
old_state = re.search(r'- \*\*State 2026-12-18 19:09 CST:\*\*.*?(?=\n)', q)
if old_state:
    new_state = (f'- **State {B} CST:** pickaxe feel pass **74** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): '
                 'idle rest matches the head-up hit shoulder pose in torso space (REST_HIT_PITCH_DEG 60, REST_HEAD_UP 0.10/0.96/0.25), '
                 'head clear of cheek/shoulder/torso, handle world pose locked across the shoulder C0 write, stray RightGrip cleared, idle/head-up state published; '
                 'pass 73 gait caps, vertical white slash and stronger impact kept; 12 fail-first tests (15 with base), focused pickaxe `1806 OK (skipped=211)`, '
                 'movement with base `65 OK`, base `3 OK`; count mirror 8573; 13 `pickaxe feel pass 74` TEST ONLY ledger rows; 16 frames + notes under '
                 '`captures/pickaxe-feel-pass74/`; pointer `docs/PICKAXE-FEEL-CAPTURES.md`; live Play look owed on TahaLaptop; guardian push owed.')
    q = q.replace(old_state.group(0), new_state, 1)
old_next = '2. **Pickaxe: feel pass 73 closed on the repo side'
idx = q.find(old_next)
if idx != -1:
    end = q.find('\n', idx)
    q = q[:idx] + (f'2. **Pickaxe: feel pass 74 closed on the repo side (`{FIX}`, TEST ONLY); idle rest matches the head-up hit shoulder pose in torso space, head clear of cheek/shoulder/torso, handle world pose locked across the shoulder C0 write, stray RightGrip cleared; pass 73 gait caps, vertical white slash and stronger impact kept; proof frames + notes under `captures/pickaxe-feel-pass74/`; pass 72-74 pickaxe files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 74 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags need Master/guardian look; pass 75 only if briefed.**') + q[end:]
queue.write_text(q, encoding='utf-8')

ledger = Path('docs/PROOF-LEDGER.md')
l = ledger.read_text(encoding='utf-8')
anchor_row = '| pickaxe feel pass 73 base | 0 |'
assert anchor_row in l
rows = [
    ("pickaxe feel pass 74 base", "0", "Fault: pass 74 needed the v794-base carry build, pickaxe position and pre-feel movement checked first. Fix: test_pickaxe_feel_pass74_base.py pins baseline/pickaxe-v794 hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau 153f021c..., arm-follow fix, hold constants and clip locks; base 3 tests OK, movement with base 65 tests OK."),
    ("pickaxe feel pass 74", "01", "Fault: live idle pickaxe hung head-down while hit frames showed the head up over the shoulder. Fix: PickaxeCarry adds FEEL_PASS_74, REST_HIT_PITCH_DEG 60, REST_HIT_ROLL_DEG 0 and REST_HEAD_UP (0.10, 0.96, 0.25).Unit so idle head axis matches the hit-pose head direction (dot > 0.985); proof frame frames/r01-idle-head-match/frame.svg; focused test test_pickaxe_feel_pass74_round01.py failed first then passed."),
    ("pickaxe feel pass 74", "02", "Fault: idle carry built its handle from world-space sling vectors and did not follow torso facing or world up. Fix: carryBasis adds torsoRot, rotates REST_HEAD_UP and the grip offset by torso rotation, and builds pass74 handleCF from passGripWorld + passHeadWorld * passC1X after pass 73 rest angles; proof frame frames/r02-torso-space/frame.svg; focused test test_pickaxe_feel_pass74_round02.py failed first then passed."),
    ("pickaxe feel pass 74", "03", "Fault: the carry shoulder C0 write moved the arm in the same frame after carryBasis read the stale Right Arm CFrame, shifting the idle handle. Fix: PickaxeCarry.step adds predictedArm = torso.CFrame * shoulder.C0 * shoulder.C1:Inverse() and left-multiplies joint.C0 by predictedArm:Inverse() * st.arm.CFrame when not swinging; proof frame frames/r03-shoulder-keep/frame.svg; focused test test_pickaxe_feel_pass74_round03.py failed first then passed."),
    ("pickaxe feel pass 74", "04", "Fault: a late engine RightGrip weld could hold the old hand C0 at idle while the swing used HGGrip. Fix: PickaxeCarry adds dropStrayRightGrip and destroys RightGrip Weld/Motor6D under arm, handle and tool in idle/non-swing frames; proof frame frames/r04-stray-rightgrip/frame.svg; focused test test_pickaxe_feel_pass74_round04.py failed first then passed."),
    ("pickaxe feel pass 74", "05", "Fault: idle rest state did not expose whether the carry reached full weight, so a half blend could read as the hang. Fix: PickaxeCarry.step adds local idleRest = target == 1 and weight >= 1 and publishes HG_PickCarryIdleRest and HG_PickCarryHeadUp; proof frame frames/r05-idle-state/frame.svg; focused test test_pickaxe_feel_pass74_round05.py failed first then passed."),
    ("pickaxe feel pass 74", "06", "Fault: idle head clearance from cheek, shoulder and torso was not anchored to the head-up rest axis. Fix: pass 74 REST_HEAD_UP places the head end at about (1.77, 3.15, 0.13), right of the head block, above and behind the shoulder; proof frame frames/r06-head-clearance/frame.svg; focused test test_pickaxe_feel_pass74_round06.py failed first then passed."),
    ("pickaxe feel pass 74", "07", "Fault: pass 74 needed to keep the pass 73 gait bounds and announce the new carry build. Fix: pass 73 REST_OUT_DEG 4, REST_CLEAR_SIDE 0.04, REST_CLEAR_LIFT 0.03, CARRY_BODY_SIDE_MIN -0.06, CARRY_GAIT_SIDE_CAP 0.10, CARRY_CAMERA_BACK_MAX 0.08 and CARRY_HEAD_CAP 0.08 stay; [Carry] feel pass 74 ready print added; proof frame frames/r07-gait-caps-print/frame.svg; focused test test_pickaxe_feel_pass74_round07.py failed first then passed."),
    ("pickaxe feel pass 74", "08", "Fault: pass 74 could have disturbed the pass 73 vertical white slash. Fix: PickaxeJuice slashVerticalRight 0.10, slashVerticalLift 0.06 and slashVerticalEdge 0.22 plus client reads stay byte-unchanged; proof frame frames/r08-slash-kept/frame.svg; focused test test_pickaxe_feel_pass74_round08.py failed first then passed."),
    ("pickaxe feel pass 74", "09", "Fault: torso tilt could point the idle rest head too low, and pass 74 had to keep the stronger impact. Fix: PickaxeCarry adds REST_WORLD_UP_MIN 0.45 and falls back to the hit-derived head axis when world Y drops below it; pass 73 impact keys 0.08/0.18/0.15/0.015 stay; proof frame frames/r09-impact-guard/frame.svg; focused test test_pickaxe_feel_pass74_round09.py failed first then passed."),
    ("pickaxe feel pass 74", "10", "Fault: the idle fix had to stay R6 joint C0 only with no Transform or Handle writes. Fix: PickaxeCarry keeps HGGrip C0 and Right Shoulder C0 only, adds the keepWorld C0 lock, and writes no Transform, R15, RightHand or Handle.CFrame; proof frame frames/r10-c0-only/frame.svg; focused test test_pickaxe_feel_pass74_round10.py failed first then passed."),
    ("pickaxe feel pass 74", "11", "Fault: BETA and map copies or the protected Pickaxe could drift during pass 74. Fix: PickaxeCarry.luau is byte-identical BETA/map, PickaxeJuice and PickaxeJuiceClient stay unchanged, and protected Pickaxe.luau stays sha 153f021c...; proof frame frames/r11-copies-protected/frame.svg; focused test test_pickaxe_feel_pass74_round11.py failed first then passed."),
    ("pickaxe feel pass 74", "12", "Fault: Play had no pass 74 ready marker or head-up attribute to confirm the idle rest. Fix: PickaxeCarry prints [Carry] feel pass 74 ready and publishes HG_PickCarryHeadUp (1 at idle rest); proof frame frames/r12-pass74-ready/frame.svg; focused test test_pickaxe_feel_pass74_round12.py failed first then passed."),
]
rows_text = ''.join(f'| {a} | {b} | {c} | {FIX} | TEST ONLY |\n' for a, b, c in rows)
l = l.replace(anchor_row, rows_text + anchor_row, 1)
ledger.write_text(l, encoding='utf-8')

readme = Path('README.md')
r = readme.read_text(encoding='utf-8')
r = r.replace('# 8558 tests, stdlib only; this gate also runs the suite', '# 8573 tests, stdlib only; this gate also runs the suite', 1)
readme.write_text(r, encoding='utf-8')

prog = Path('projects/hidden-gems/progress.json')
p = prog.read_text(encoding='utf-8')
p = p.replace('count mirror 8558 Python tests', 'count mirror 8573 Python tests', 1)
prog.write_text(p, encoding='utf-8')
print('docs updated')
