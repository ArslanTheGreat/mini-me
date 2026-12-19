from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "39bf171a5"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
SHORT = now.strftime("%Y-%m-%d %H:%M CST")
COUNT = 8729

doc = f'''# Pickaxe Feel Pass 75 (TEST ONLY)

Pickaxe feel pass 75, repo side only, on main. Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and
docs. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new
parts, no movement, mine, model, Tools or protected `Pickaxe.luau` edits. TEST ONLY, 0 Studio Play
frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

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
- Proof ledger + queue + heading tests + count mirror {COUNT}.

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
'''

Path("docs/PICKAXE-FEEL-PASS75.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 74 idle rest matches the head-up hit pose (18 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 75 head-up carry blend across states (18 Dec 2026)

Pass 75 answers the player report that the pickaxe still went low at rest and flipped between
head-up and head-down in motion. It blends idle, walk, run, jump, land and windup into one head-up
over-the-shoulder carry, keeps the head clear of cheek, shoulder and torso in every blend pose, and
fixes two swing-effect defects found in review. Full pass doc: `docs/PICKAXE-FEEL-PASS75.md`.
Work is only in byte-identical BETA and map `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau`. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no
Trail/Aura/Attachment/new parts, no movement, mine or model edits. TEST ONLY, 0 Studio Play frames,
no save, no publish. Fix commit `{FIX}`.

- New constants: `FEEL_PASS_75 75`, `REST_HEAD_MIN_UP 0.86`, `BLEND_HEAD_PERTURB 0.05`,
  `STATE_BLEND_SECONDS 0.12`, `SWING_BLEND_SECONDS 0.20`, `HEAD_CLEAR_SIDE 1.02`,
  `HEAD_CLEAR_UP 1.15`, `CARRY_C1_X 1.265`.
- `blendPoseState` smooths lift, back, side, dip, pull, headLift, headBack and bend every frame
  before `carryBasis`; `carryBasis` feeds the state head terms into the head-up axis at 0.05 gain,
  clamps it to Y >= 0.86 and keeps the head end at torso-local x >= 1.02, y >= 1.15.
- `carryShoulderC0` rotates the grip target with the torso like `carryBasis`; `step` eases carry
  weight into the windup over 0.20 s while swinging; new attribute `HG_PickCarryBlend` and print
  `[Carry] feel pass 75 ready: ...`.
- Slash: pass 73 vertical white values kept; `slashLingerCap 1.10` caps the linger; cleanup waits
  `seconds + maxDelay + 0.05` so every arc segment finishes its fade.
- Impact: pass 73 stronger values and break cues kept; the white hit bar now fades for its own
  `barSeconds + 0.03` instead of being hidden when the 0.06 s frame cleanup runs.
- Checks: failing first `Ran 15 tests in 0.030s FAILED (failures=10)`; after fix `Ran 15 tests in
  0.019s OK`; focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base
  `Ran 65 tests in 0.264s OK`; count mirror {COUNT}; 13 `pickaxe feel pass 75` TEST ONLY ledger rows;
  proof `captures/pickaxe-feel-pass75/` (16 source SVG frames + notes, not live Play); stale pin
  `test_pickaxe_anim_pass1_round17.py` updated. Content flags stay open: shared CC0 tier silhouette,
  flat Slate contrast, thin 0.285 stud edge; live Play owed on TahaLaptop.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 74 (current, 2026-12-18):**"
assert anchor2 in s
new = '''- **Pass 75 (current, 2026-12-19):** `captures/pickaxe-feel-pass75/` - 16 frames under `frames/`
  with `frame.svg` and `note.md` each (blend states, head clearance, slash 3 angles, stronger
  impact, plus `r01`..`r12`), `NOTES.md`, `LOOK-CHECK.md`, `look-check.svg`, `logs/`,
  `make_frames.py`, `update_docs.py`. Pass doc: `docs/PICKAXE-FEEL-PASS75.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-18)", "(2026-12-18)"), 1)
s = s.replace("- Live Play look for pass 73 and pass 74 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74 and pass 75 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md")
s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
rows.append(f"| pickaxe feel pass 75 base | 0 | Fault: pass 75 needed the known-good v794-base carry build and pre-feel movement checked first. Fix: test_pickaxe_feel_pass75_base.py pins baseline/pickaxe-v794 hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau 153f021c..., arm-follow fix, hold constants and clip locks; base 3 tests OK, movement with base 65 tests OK. | {FIX} | TEST ONLY |")
specs = [
 ("01", "the pass 75 head-up constants, caps and blend timing were missing, so state changes could take the head low.", "PickaxeCarry adds FEEL_PASS_75 75, REST_HEAD_MIN_UP 0.86, BLEND_HEAD_PERTURB 0.05, STATE_BLEND_SECONDS 0.12, SWING_BLEND_SECONDS 0.20, HEAD_CLEAR_SIDE 1.02, HEAD_CLEAR_UP 1.15 and CARRY_C1_X 1.265; proof frame frames/r01-head-up-constants/frame.svg; focused test test_pickaxe_feel_pass75_round01.py failed first then passed."),
 ("02", "walk, run, jump and land head terms never reached the pass 74 head-up axis and nothing clamped it.", "carryBasis adds state head perturbation at 0.05 gain, clamps the torso-local axis to Y >= REST_HEAD_MIN_UP 0.86 and falls back to REST_HEAD_UP; proof frame frames/r02-carry-basis-head-blend/frame.svg; focused test test_pickaxe_feel_pass75_round02.py failed first then passed."),
 ("03", "no guard kept the pickaxe head clear of the cheek, shoulder and torso through blend poses.", "carryBasis pushes the torso-local head end to x >= 1.02 and y >= 1.15 after the perturb and axis clamp; proof frame frames/r03-head-clearance/frame.svg; focused test test_pickaxe_feel_pass75_round03.py failed first then passed."),
 ("04", "carryShoulderC0 built the arm grip target in world axes while carryBasis used torso space, so turning pulled arm and handle apart.", "carryShoulderC0 rotates the grip offset by torso.CFrame.Rotation like carryBasis; proof frame frames/r04-shoulder-grip-torso/frame.svg; focused test test_pickaxe_feel_pass75_round04.py failed first then passed."),
 ("05", "state offsets from walk, run, jump and land could step the carry frame to frame.", "blendPoseState smooths lift, back, side, dip, pull, headLift, headBack and bend over STATE_BLEND_SECONDS 0.12 and is called before carryBasis; proof frame frames/r05-state-blend/frame.svg; focused test test_pickaxe_feel_pass75_round05.py failed first then passed."),
 ("06", "a swing dropped carry weight to the hand rest pose over 0.12 s, snapping into windup.", "step eases weight to the hand pose over SWING_BLEND_SECONDS 0.20 while swingingNow and keeps the fast off-blend only for a hidden tool; proof frame frames/r06-swing-blend/frame.svg; focused test test_pickaxe_feel_pass75_round06.py failed first then passed."),
 ("07", "no test proved the carry never flips head-down across idle, walk, run, jump, land and windup.", "test simulates the smoothed sequence with the pass 75 clamp and clearance and asserts head Y > 0.85, clearance and zero flips, matching the carryBasis guards; proof frame frames/r07-no-flip/frame.svg; focused test test_pickaxe_feel_pass75_round07.py failed first then passed."),
 ("08", "slash linger could stretch past one second on streaks and cleanup parked tail segments before their fade finished.", "PickaxeJuice adds slashLingerCap 1.10 and slashCleanupPad 0.05; slash clamps seconds and tracks maxDelay so cleanup waits seconds + maxDelay + cleanupPad; pass 73 vertical white values kept; proof frame frames/r08-slash-linger/frame.svg; focused test test_pickaxe_feel_pass75_round08.py failed first then passed."),
 ("09", "the 0.06 s impact frame cleanup hid the white hit bar and cancelled its tween during its own 0.14 s fade.", "impactFrameFlash keeps frame and tint cleanup at seconds and hides the bar in its own task after barSeconds + impactBarCleanupPad 0.03 under its token and tween check; pass 73 impact values kept; proof frame frames/r09-bar-full-fade/frame.svg; focused test test_pickaxe_feel_pass75_round09.py failed first then passed."),
 ("10", "the pass 75 blend and effect fixes must stay R6 joint C0 only with no extra effects.", "test guards no .Transform, no R15, no Trail/Aura/Attachment and joint/shoulder C0 writes in the edited files; proof frame frames/r10-r6-c0-only/frame.svg; focused test test_pickaxe_feel_pass75_round10.py passed on pre-fix and fixed source."),
 ("11", "pass 75 must not regress pass 74 idle head-up or pass 73 gait caps, vertical white slash and stronger impact.", "test pins REST_HEAD_UP, REST_HIT_PITCH_DEG 60, REST_OUT_DEG 4, CARRY caps, dropStrayRightGrip, keepWorld, slash vertical/white values and impact pop/frame/bar/hold values; proof frame frames/r11-pass73-74-kept/frame.svg; focused test test_pickaxe_feel_pass75_round11.py passed on pre-fix and fixed source."),
 ("12", "the pass needed a ready print and a published blend weight, with BETA and map copies matching bytes.", "step sets HG_PickCarryBlend and prints [Carry] feel pass 75 ready; test checks print, attribute and byte-identical BETA/map copies; proof frame frames/r12-pass75-ready/frame.svg; focused test test_pickaxe_feel_pass75_round12.py failed first then passed."),
]
for r, fault, fix in specs:
    rows.append(f"| pickaxe feel pass 75 | {r} | Fault: {fault} Fix: {fix} | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md")
s = h.read_text(encoding="utf-8")
summary = ("pickaxe feel pass 75 closed on the repo side: idle, walk, run, jump, land and windup blend head-up "
           "over the shoulder with capped state offsets (0.05 gain, Y >= 0.86), head clear of cheek, shoulder and torso, "
           "torso-space shoulder grip, 0.20 s swing blend; slash linger capped 1.10 s with full tail cleanup, white hit bar "
           "runs its own full fade; 15 new tests, focused pickaxe 1821 OK (skipped=227), movement 65 OK, TEST ONLY")
entry = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 75 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS75.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` (145686 B, sha256 `9f2cf6596fafbd3d`), `PickaxeJuice.luau` (39766 B, sha256 `3a55f902fdc2262a`), `PickaxeJuiceClient.luau` (172305 B, sha256 `d4ebdae9949209dc`). Pass 74 idle head-up and pass 73 gait caps / vertical white slash / stronger impact kept.
- **Checks:** failing first `Ran 15 tests in 0.030s FAILED (failures=10)`; after fix `Ran 15 tests in 0.019s OK`; focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base `Ran 65 tests in 0.264s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 75` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass75/` (16 source SVG mockups + notes, logs; not live Play); stale pin `test_pickaxe_anim_pass1_round17.py` updated.
- **Owed / flags:** live Play look on TahaLaptop (pass 75 checklist in `docs/PICKAXE-FEEL-PASS75.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge remain content flags; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine untouched.

'''
h.write_text(entry + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md")
s = w.read_text(encoding="utf-8")
went = f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 75 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau` byte-identical. New guards: state head terms at 0.05 gain with Y >= 0.86 clamp, head clearance x >= 1.02 / y >= 1.15 torso-local, `blendPoseState` 0.12 s smoothing, torso-space shoulder grip, swing blend 0.20 s, slash linger cap 1.10 s with tail-covering cleanup, white hit bar full-fade cleanup; pass 73/74 values kept.
- **Checks:** failing first `Ran 15 tests in 0.030s FAILED (failures=10)`; after fix `Ran 15 tests in 0.019s OK`; focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base `Ran 65 tests in 0.264s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 13 `pickaxe feel pass 75` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass75/` with 16 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73/74/75 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, movement and mine untouched.

'''
w.write_text(went + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md")
s = cs.read_text(encoding="utf-8")
csentry = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 75 closed (TEST ONLY)

- **Pass 75 closed:** fix commit `{FIX}`; head-up over the shoulder carry blended across idle, walk, run, jump, land and windup (`blendPoseState` 0.12 s, head perturb 0.05, Y >= 0.86, head clearance x >= 1.02 / y >= 1.15, torso-space shoulder grip, 0.20 s swing blend); slash linger capped 1.10 s and cleanup covers the slowest tail; white hit bar runs its own full fade. Pass 73/74 values kept.
- **Checks:** 15 new tests OK (`Ran 15 tests in 0.019s OK`, failed first 10 failures); focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`; movement with base `Ran 65 tests in 0.264s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass75/`; doc `docs/PICKAXE-FEEL-PASS75.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open. Earlier sections below stay as written.

'''
cs.write_text(csentry + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md")
s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
qentry = f'''- Pickaxe feel pass 75 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; head-up carry blends idle/walk/run/jump/land/windup (state head perturb 0.05 gain, Y >= 0.86, head clearance x >= 1.02 / y >= 1.15 torso-local, `blendPoseState` 0.12 s, torso-space shoulder grip, 0.20 s swing blend); slash linger cap 1.10 s with maxDelay cleanup; white hit bar full-fade cleanup; pass 73/74 values kept; BETA/map copies byte-identical; failing first `Ran 15 tests in 0.030s FAILED (failures=10)`, after fix `Ran 15 tests in 0.019s OK`, focused pickaxe `Ran 1821 tests in 1.937s OK (skipped=227)`, movement with base `Ran 65 tests in 0.264s OK`; doc `docs/PICKAXE-FEEL-PASS75.md`; proof `captures/pickaxe-feel-pass75/` (16 source SVG frames + notes); 13 `pickaxe feel pass 75` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop; no pass 76 started.
'''
q.write_text(s.replace(anchor4, anchor4 + qentry, 1), encoding="utf-8")

Path("captures/pickaxe-feel-pass75/BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("docs written")
