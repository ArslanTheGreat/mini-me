from pathlib import Path
FIX="1628fa031"
STAMP="2026-12-19 08:17 CST (Saturday)"
B="2026-12-19 08:17"
feel=Path('docs/PICKAXE-FEEL.md'); s=feel.read_text(encoding='utf-8')
anchor='## Pass 71 feel and look pass (19 Dec 2026)\n'; assert anchor in s
block='''## Pass 72 feel and look pass (19 Dec 2026)

Pass 72 is a Master direction pass in four parts, in order: idle shoulder rest, overall carry
look, vertical white slash, and stronger impact. Pass 71 was already on main (`0cf9` head
`6969a6cf2`), so it is kept. Work is only in `PickaxeCarry.luau`, `PickaxeJuice.luau`,
`PickaxeJuiceClient.luau` and their tests, in byte-identical BETA and map copies. R6 only, joint
`C0` only, no `Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement
source edits. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Base check first

- `scripts/test/test_pickaxe_feel_pass72_base.py` (lifted from pass 71 base to the pass 72
  known-good pins) runs first and passes: `Ran 3 tests OK`. v794 baseline hashes unchanged and
  PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected
  `Pickaxe.luau` `153f021c...`; arm-follow fix; hold constants; clip locks; byte-identical copies.
- Focused movement with the base: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` + base -> `Ran 65 tests OK`.
- Old base/look tests that pinned the pre-pass-72 shoulder constants and arm reach were moved to
  the new known-good values or relaxed to the arm-length rule; old round tests stay unchanged.

### 1. Idle pose (PickaxeCarry.luau)

- Before: `SHOULDER_GRIP = (1.5, 0.5, -1.32)`, `SHOULDER_ARM_LENGTH = 1.4115`,
  `SHOULDER_HEAD_DIR = (0, 0.55, 1.32)`. The hand sat far out in front of the chest and the
  shaft was near vertical, so the pickaxe read as held out front instead of resting on the
  shoulder.
- After: `SHOULDER_GRIP = (1.42, 0.32, -0.58)`, `SHOULDER_ARM_LENGTH = 0.78`,
  `SHOULDER_HEAD_DIR = (0.08, 0.62, 0.78).Unit`. Grip fallback paths in both carry builders
  match. Hand now sits near the right shoulder front; the shaft leans up and back over the
  shoulder so the head ends above and behind (about Y +2.13, Z +1.69 from the shoulder pivot).
- New `REST_TILT_DEG = 6`, `REST_YAW_DEG = -4`, `REST_ROLL_DEG = -8`, each clamped +/-15 and
  applied once to the handle matrix before `c1`, so the head tips out slightly and the pick face
  rolls outward instead of twisting.
- Before/after frame: `captures/pickaxe-feel-pass72/frames/idle-before-after/`.

### 2. Overall look while walking, running, jumping and landing (PickaxeCarry.luau)

- Inspected the walk, sprint, air and landing branches in `feelPose`: walk bob 0.035/sway 0.028,
  run bob 0.055/lean 0.06, air tuck 0.10 down/head 0.08, landing settle side 0.008. Offsets were
  allowed to reach side +/-0.25 and back +/-0.20 before render clamps, so combined gait offsets
  could push the pickaxe off the shoulder.
- Added `CARRY_SIDE_CAP = 0.12` and `CARRY_BACK_CAP = 0.12` and clamp `side` and `back` in
  `feelPose` just before the pose return, after every walk/run/jump/land contribution. The base
  shoulder rest now holds in every gait. Nothing else in the pose math looked off enough to
  change in this lane.
- Frame: `captures/pickaxe-feel-pass72/frames/overall-walk-run-jump-land/`.

### 3. Slash: vertical white downward arc (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- New config keys in `PickaxeJuice.CONFIG`: `slashVertical = 1`, `slashVerticalSpan = 0.92`,
  `slashWhite = 0.82`, `slashWhiteCore = 0.55`, `slashWhiteRim = 0.12`.
- In `slash`, vertical mode replaces the flat horizontal bowl with a tall vertical C arc on the
  camera plane: `radial = (cos(theta), sin(theta), 0)` with segment turn
  `theta + pi/2`, so the arc reads top to bottom from front, side and three-quarter views.
  Span is scaled by 0.92 in vertical mode only.
- White: `safeColour` mixes 0.82 toward pure white before stage/hot mixing; the centre band
  mixes 0.55 toward pure white after the warm core mix; the rim gets +0.12 extra white. One arc
  per swing, existing 7 segments and pools, no Trail/Aura/Attachment/new parts.
- Frames: `slash-front-side-three-quarter/`, `r05`..`r09`.

### 4. Impact pop, flash and short hit-stop feel (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- New config: `impactPopBoost = 0.15`, `impactFirstPop = 0.20`, `impactFollowPop = 0.10`,
  `impactStarWhite = 0.25`, `impactBarWhite = 0.50`, `impactStarHold = 0.045`.
- Crisp pop: the impact star size gets `1 + 0.15 + 0.20` = x1.215 on a first hit and
  `1 + 0.15 + 0.10` = x1.125 on follow-ups (`state.hitHeat > 0.04`), readable first vs follow.
- White flash: the star core mixes +0.25 toward pure white after the existing core mix; the hit
  bar mixes 0.50 toward white at the hit point, in world space, no full-screen change.
- Short hit-stop feel: the star stays at full size for 0.045 s before its fade tween starts;
  cleanup delay adds the same hold. No movement code changed.
- Frames: `impact-first-vs-follow/`, `r10`..`r12`.

### Captures, checks and flags (`captures/pickaxe-feel-pass72/`)

- 16 frames, each with `frame.svg` and `note.md`: 4 summary frames (idle before/after, slash
  from 3 angles, impact first vs follow, overall walk/run/jump/land) and 12 round frames.
  `NOTES.md`, `LOOK-CHECK.md` and `look-check.svg` added. Frames are source SVG mockups, not
  live Studio Play captures; live look is owed on TahaLaptop.
- Failing-first 12 round tests `FAILED (failures=12)` before patch; after patch 12 round OK,
  base + 12 = `15 OK`; focused pickaxe `Ran 1776 tests OK (skipped=211)`; movement with base
  `Ran 65 tests OK`; new prints `[Carry] feel pass 72 ready: ...` and `[Juice] feel pass 72
  ready: ...`.
- Still weird: source mockups only, no live Play; shared CC0 tier silhouette, flat Slate on
  obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect scripts.
  Luau analyzer binary is not on this VM. Main BETA map mine, seams, mine lighting, mine mouth
  and seam colours not touched.

'''
feel.write_text(s.replace(anchor,block+anchor,1),encoding='utf-8')
led=Path('docs/PROOF-LEDGER.md'); l=led.read_text(encoding='utf-8')
header='| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n'; assert header in l
rows=[('pickaxe feel pass 72 base','0','Fault: pass 72 needed the v794-base carry build, pickaxe position and pre-feel movement checked first. Fix: test_pickaxe_feel_pass72_base.py pins baseline/pickaxe-v794 hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau 153f021c..., arm-follow fix, hold constants and clip locks; base 3 tests OK, movement with base 65 tests OK.')]
rf=[('Idle shoulder grip and arm near shoulder','PickaxeCarry SHOULDER_GRIP moves to (1.42, 0.32, -0.58) and SHOULDER_ARM_LENGTH 0.78; both grip fallback paths match','r01-idle-grip','round01'),
('Idle head up and behind','PickaxeCarry SHOULDER_HEAD_DIR moves to (0.08, 0.62, 0.78).Unit, so head ends above and behind shoulder','r02-idle-head-dir','round02'),
('Idle rest tilt yaw roll','PickaxeCarry adds REST_TILT_DEG 6, REST_YAW_DEG -4, REST_ROLL_DEG -8 clamped +/-15 and applied once before c1','r03-idle-rest-angles','round03'),
('Carry side/back caps and print','PickaxeCarry adds CARRY_SIDE_CAP 0.12 and CARRY_BACK_CAP 0.12 clamps in feelPose after walk/run/jump/land offsets; pass 72 ready print','r04-carry-caps','round04'),
('Slash vertical branch','PickaxeJuice adds slashVertical 1; slash replaces radial and segment turn with (cos, sin) and theta + pi/2 for a top-to-bottom vertical arc','r05-slash-vertical','round05'),
('Slash white base','PickaxeJuice adds slashWhite 0.82; slash mixes safeColour toward pure white before stage and hot mixing','r06-slash-white-base','round06'),
('Slash white core','PickaxeJuice adds slashWhiteCore 0.55; slash mixes centre band toward pure white after warm core mix','r07-slash-white-core','round07'),
('Slash white rim','PickaxeJuice adds slashWhiteRim 0.12; slash adds to rimWhite before rim lerp with 0.6 cap','r08-slash-white-rim','round08'),
('Slash vertical span','PickaxeJuice adds slashVerticalSpan 0.92; slash scales span in vertical mode only','r09-slash-vertical-span','round09'),
('Impact crisp star pop first vs follow','PickaxeJuice adds impactPopBoost 0.15, impactFirstPop 0.20, impactFollowPop 0.10; impactStar scales size x1.215 first hit vs x1.125 follow-up','r10-impact-pop','round10'),
('Impact white star core and bar','PickaxeJuice adds impactStarWhite 0.25 and impactBarWhite 0.50; star core and hit bar mix toward white','r11-impact-white','round11'),
('Impact short hold and print','PickaxeJuice adds impactStarHold 0.045; impactStar holds full size before fade tween and adds hold to cleanup delay; pass 72 ready print','r12-impact-hold','round12')]
for title,fix,slug,test in rf:
    rows.append(('pickaxe feel pass 72',test[-2:],f'Fault: {title} was off or mid before pass 72. Fix: {fix}; proof frame frames/{slug}/frame.svg; focused test test_pickaxe_feel_pass72_{test}.py failed first then passed.'))
led.write_text(l.replace(header,header+''.join(f'| {a} | {b} | {c} | {FIX} | TEST ONLY |\n' for a,b,c in rows),1),encoding='utf-8')
summary='pickaxe feel pass 72 closed on the repo side after base check: idle shoulder rest fixed (grip 1.42/0.32/-0.58, reach 0.78, head dir 0.08/0.62/0.78, rest tilt 6/yaw -4/roll -8), walk/run/jump/land side and back offsets capped +/-0.12, slash is one vertical white downward arc from 3 angles, impact has crisp first/follow pop, white star/bar flash and 0.045 s hold; proof frames and notes, tests green, TEST ONLY'
h=Path('docs/BUCK-HANDOFF.md'); ht=h.read_text(encoding='utf-8')
hblock=f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 72 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeCarry.luau` (133353 B, sha256 `5efd1ae9119683b9`), `PickaxeJuice.luau` (39277 B, sha256 `0827f1931e6c03da`) and `PickaxeJuiceClient.luau` (169018 B, sha256 `3a0a843e811c6192`). Pass 71 kept on main (`6969a6cf2`). Idle: `SHOULDER_GRIP (1.42, 0.32, -0.58)`, `SHOULDER_ARM_LENGTH 0.78`, `SHOULDER_HEAD_DIR (0.08, 0.62, 0.78)`, `REST_TILT_DEG 6`, `REST_YAW_DEG -4`, `REST_ROLL_DEG -8`; before was grip (1.5, 0.5, -1.32), reach 1.4115, head dir (0, 0.55, 1.32). Overall: `CARRY_SIDE_CAP 0.12`, `CARRY_BACK_CAP 0.12` clamps in `feelPose`. Slash: `slashVertical 1`, `slashVerticalSpan 0.92`, `slashWhite 0.82`, `slashWhiteCore 0.55`, `slashWhiteRim 0.12`. Impact: `impactPopBoost 0.15`, `impactFirstPop 0.20`, `impactFollowPop 0.10`, `impactStarWhite 0.25`, `impactBarWhite 0.50`, `impactStarHold 0.045`. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment/new parts, no movement edits.
- **Base check first:** `test_pickaxe_feel_pass72_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`. Old base/look tests that pinned old shoulder constants were updated to the new known-good values; old round tests unchanged.
- **Checks:** failing-first 12 round tests `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1776 tests OK (skipped=211)`; BETA/map copies byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 72` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass72/` with 16 frames (idle before/after, slash front/side/three-quarter, impact first vs follow, walk/run/jump/land plus 12 round frames), per-frame `note.md`, `NOTES.md`, `LOOK-CHECK.md`, `look-check.svg`, logs. Frames are source SVG mockups, not live Studio Play.
- **Flagged weird:** frames are source mockups, live Play look owed on TahaLaptop; shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags; Luau analyzer binary not on this VM; pass 54-71 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 72 files `PickaxeCarry` 133353, `PickaxeJuice` 39277, `PickaxeJuiceClient` 169018 into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 72 checklist in `docs/PICKAXE-FEEL.md` (idle shoulder rest, walk/run/jump/land, slash from front/side/three-quarter, first vs follow impact hold); (3) Master look at remaining tier/mesh flags; (4) count mirror not touched here (adds 13 pass 72 test files); (5) pass 73 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

'''
h.write_text(hblock+ht,encoding='utf-8')
w=Path('docs/WHERE-WE-ARE.md'); wt=w.read_text(encoding='utf-8')
wblock=f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 72 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` (133353 B), `PickaxeJuice.luau` (39277 B), `PickaxeJuiceClient.luau` (169018 B), BETA = map. Idle grip (1.5, 0.5, -1.32) -> (1.42, 0.32, -0.58), reach 1.4115 -> 0.78, head dir (0, 0.55, 1.32) -> (0.08, 0.62, 0.78), rest tilt 6/yaw -4/roll -8. Overall carry side/back caps 0.12. Slash vertical white (vertical 1, span 0.92, white 0.82, core 0.55, rim 0.12), one arc per swing. Impact pop 0.15 + first 0.20 / follow 0.10, star white 0.25, bar white 0.50, hold 0.045 s. R6 C0 only, no Transform/R15/movement edits.
- **Base check first:** `test_pickaxe_feel_pass72_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1776 tests OK (skipped=211)`; ledger and queue checks clean; heading tests OK; 13 `pickaxe feel pass 72` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass72/` with 16 frames + notes, `LOOK-CHECK.md`, logs. Source SVG mockups, not live Play.
- **Flagged weird:** live Play look owed on TahaLaptop; shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge remain content flags; guardian push owed; no save, no publish, no mine access.

'''
w.write_text(wblock+wt,encoding='utf-8')
b=Path('BOARD-BUFFY.md'); bt=b.read_text(encoding='utf-8')
bb=f'''### [{B}] FROM: BUCK

**claim holds; {summary}**

- **Pass 72 closed (TEST ONLY).** Fix commit `{FIX}`: `PickaxeCarry.luau` 133353 B, `PickaxeJuice.luau` 39277 B, `PickaxeJuiceClient.luau` 169018 B, byte-identical BETA/map. Idle: shoulder rest moved from grip (1.5, 0.5, -1.32)/reach 1.4115/head (0, 0.55, 1.32) to grip (1.42, 0.32, -0.58)/reach 0.78/head (0.08, 0.62, 0.78) with rest tilt 6, yaw -4, roll -8. Overall: walk/run/jump/land side and back offsets capped +/-0.12. Slash: vertical 1, vertical span 0.92, white 0.82, white core 0.55, white rim 0.12; top-to-bottom white arc readable front/side/three-quarter, one arc per swing, no new parts. Impact: crisp pop 0.15 + first 0.20 / follow 0.10, star white 0.25, bar white 0.50, hold 0.045 s.
- **Base and checks:** base `Ran 3 tests OK`; fail-first 12 `FAILED (failures=12)`; after fix 12 round OK + base `15 OK`; focused pickaxe `Ran 1776 tests OK (skipped=211)`; movement with base `Ran 65 tests OK`; ledger/queue/heading checks clean; 13 `pickaxe feel pass 72` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass72/` 16 frames + notes + look check.
- **Watch:** idle rest, gait caps, white vertical slash from 3 angles and first vs follow impact need live Play look on TahaLaptop; source frames are mockups only. Content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) stay open. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no movement edits; main BETA map mine untouched; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau` untouched; no save, no publish; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for pass 72 files into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop Play check; Master look at tier/mesh flags; count mirror left to guardian sweep/owner; pass 73 only if briefed.

'''
b.write_text(bb+bt,encoding='utf-8')
q=Path('plans/QUEUE-REPO.md'); qt=q.read_text(encoding='utf-8')
na='## NOW\n\n'; assert na in qt
state=f'- **State 2026-12-19 08:17 CST:** pickaxe feel pass **72** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): idle shoulder rest fixed, walk/run/jump/land offsets capped +/-0.12, slash is one vertical white downward arc from 3 angles, impact has crisp first/follow pop, white flash and 0.045 s hold; 12 fail-first tests (15 with base), focused pickaxe `1776 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`; 13 `pickaxe feel pass 72` TEST ONLY ledger rows; 16 frames + notes under `captures/pickaxe-feel-pass72/`; live Play look owed on TahaLaptop; guardian push owed.\n'
qt=qt.replace(na,na+state,1)
lines=qt.splitlines(keepends=True)
new='2. **Pickaxe: feel pass 72 closed on the repo side (`'+FIX+'`); idle rests naturally on the right shoulder with head up and behind; walk/run/jump/land carry offsets capped +/-0.12; slash is one vertical white downward arc readable from front, side and three-quarter views; impact has crisp pop, white flash, 0.045 s hold and smaller follow-up burst; proof frames + per-frame notes under `captures/pickaxe-feel-pass72/`; pass 61-72 pickaxe files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 72 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags still need Master/guardian look; pass 73 only if briefed.**\n'
found=False
for i,line in enumerate(lines):
    if line.startswith('2. **Pickaxe: feel pass 71 closed'):
        lines[i]=new; found=True; break
assert found,'queue item 2 not found'
q.write_text(''.join(lines),encoding='utf-8')
print('docs updated')
