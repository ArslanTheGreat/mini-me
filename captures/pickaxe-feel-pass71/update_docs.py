"""Update pickaxe feel pass 71 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "0cfed7d6f"
STAMP = "2026-12-19 08:10 CST (Saturday)"
BOARD_STAMP = "2026-12-19 08:10"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 70 feel and look pass (19 Dec 2026)\n"
assert anchor in s
block = """## Pass 71 feel and look pass (19 Dec 2026)

Pass 71 answers the pass 70 watch items and adds one visible win: the swing-start slash at
stage 2 and 3 now starts further to its swing side, a little higher and a little further
forward, so each diagonal hit reads wider. It also caps spark reach, white, heat and life, adds
a total stagger ceil, applies the span floor only from stage 2 and holds stage 3 breaking arc
body caps a touch tighter. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged
main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint
`C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play
frames, no save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass71_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 71 base -> `Ran 65 tests`, `OK`. Ran on merged origin
  `269e38bd9` (already up to date).

### Pass 70 watch items answered (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashSpanFloorStage = 2`: sets `spanFloor = 0` when `stage < 2` before the span floor max,
  so stage 1 arcs keep their own width and only stage 2/3 use the 0.94 floor.
- `slashBreakStaggerCeil = 0.016`: caps total `stagger` with `math.min` after the breakStagger
  add, so the breaking arc always stays snappy (default 0.012 + 0.004 = 0.016).
- `breakSparkReachMax = 0.35`: caps `breakSparkReach` after `breakSparkReach` (0.30), so the
  shower never looks messy.
- `breakSparkWhiteMax = 0.12`: caps `breakSparkWhite` after `breakSparkWhite` (0.08), so the
  spark core never blows out.
- `breakSparkHotMax = 0.12`: caps `breakSparkHot` after `breakSparkHot` (0.10), so the shower
  never turns orange.
- `breakSparkLifeMax = 0.45`: caps total spark `seconds` after the breakSparkLife multiply
  (0.38 * 1.12 = 0.426 s), so sparks always fade before a fast next swing.
- `slashBreakCenterStage = 0.09` and `slashBreakThickStage = 0.12`: when `stage >= 3`, hold the
  breaking centre fill and thick boost under these caps after the pass 70 caps, so the stage 3
  break arc stays clean.

### Stage 2/3 swing-start slash shifts with the diagonal (PickaxeJuice.luau, PickaxeJuiceClient.luau)

In `pickaxeHeadPoint`; stage 1 and normal hits are identical to pass 70. No new part or tween.

- `swingSlashSideStage = 0.04`: adds 0.04 to `swingSide` when stage >= 2, so stage 2 left and
  stage 3 right starts sit further to their swing side.
- `swingSlashSideCap = 0.38`: caps total `swingSide` with `math.min` after the stage shift, so
  the start slash stays in the swing lane (default 0.28 + 0.04 = 0.32; stage 1 stays 0.28).
- `swingSlashLiftStage = 0.03`: adds 0.03 to `swingLift` when stage >= 2 (0.10 to 0.13), so
  later starts sit a touch higher.
- `swingSlashForwardStage = 0.04`: adds 0.04 to `swingForward` when stage >= 2 (0.18 to 0.22),
  so later starts sit a touch closer to the target.

New print: `[Juice] feel pass 71 ready: spark reach, white, hot and life are capped, span floor
starts at stage 2, stage 3 arc body caps tighter, and stage 2/3 swing-start slash shifts to the
swing side`.

### Captures and look check (`captures/pickaxe-feel-pass71/`)

- One proof frame per change: `frames/r01-span-floor-stage/` .. `frames/r12-break-thick-stage/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the pass 70 watch items and the stage 2/3 swing-start slash shift.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: stage 2/3 swing-start slashes sit clearly to the swing side, higher and
  forward without looking detached from the body; 0.38 side cap keeps them in the swing lane;
  stage 3 break arc stays clean; spark caps keep the break shower warm and tidy and clear
  before the next fast swing. Frames are source-based SVG mockups, not live Studio Play
  screenshots; live look is owed on TahaLaptop. BETA map mine, seams, mine lighting, mine mouth
  and seam colours not touched.

### Tests run for pass 71 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 71 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass71_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass71_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1761 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 71 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 71` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass71/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 71 by eye (owed on TahaLaptop)

1. Swing through stages 1, 2 and 3: check stage 2 and 3 swing-start slashes sit clearly to
   their swing side, a little higher and forward, without looking detached from the body.
2. Break a seam on stage 3: check the arc body and centre stay clean and snappy.
3. Break a seam fast: check the spark shower stays warm and tidy, not orange, and sparks fade
   before the next fast swing.
4. Hit a seam once: check the chip is still a small pitched flake and clears before hit two.
5. Re-check pass 64-70 watch items and the carried-forward content flags.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 71 fit notes (19 Dec 2026)

- **Pass 70 watch items answered.** The break spark shower could still look messy or orange or
  outstay a fast swing, so pass 71 caps `breakSparkReachMax = 0.35`,
  `breakSparkWhiteMax = 0.12`, `breakSparkHotMax = 0.12` and `breakSparkLifeMax = 0.45`. The
  span floor now applies only from stage 2 (`slashSpanFloorStage = 2`), total stagger is capped
  at `slashBreakStaggerCeil = 0.016`, and stage 3 break body caps are held at
  `slashBreakCenterStage = 0.09` and `slashBreakThickStage = 0.12`.
- **Next visible win: stage 2 and 3 swing-start slash read too close to stage 1.** Pass 54 moved
  the swing-start slash to its swing side (0.28) for stage 2/3, but the offset, lift and forward
  start stayed fixed. Pass 71 adds `swingSlashSideStage = 0.04`, `swingSlashSideCap = 0.38`,
  `swingSlashLiftStage = 0.03` and `swingSlashForwardStage = 0.04` in `pickaxeHeadPoint`, so
  stage 2/3 starts sit further to their side (0.32), higher (0.13) and forward (0.22). Stage 1
  and normal hits are identical to pass 70.
- **Pass 67-70 watch items still hold.** Chip stays a small pitched flake and clears before hit
  two; Ball restores for the weak spot; follow joins stay capped; glint, stage light and dark
  hint caps stay; breaking arc and spark row stay under caps.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 71
  is repo-side `TEST ONLY`, 0 Studio Play frames. Live Play look is still owed on TahaLaptop.
"""
research.write_text(r, encoding="utf-8")
print("PICKAXE-FEEL-RESEARCH.md updated")

# ---- docs/PROOF-LEDGER.md
ledger = Path("docs/PROOF-LEDGER.md")
l = ledger.read_text(encoding="utf-8")
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert header in l
rows = [
("pickaxe feel pass 71 base", "0",
 "Fault: feel passes 54-70 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass71_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 71", "1",
 "Fault: the span floor applied to every stage and could widen low-stage arcs. Fix: PickaxeJuice adds slashSpanFloorStage 2; slash sets spanFloor 0 when stage < 2 before the floor max; proof frame frames/r01-span-floor-stage/frame.svg; focused test test_pickaxe_feel_pass71_round01.py failed first then passed."),
("pickaxe feel pass 71", "2",
 "Fault: total stagger could pass the snappy feel on breaking arcs. Fix: PickaxeJuice adds slashBreakStaggerCeil 0.016; slash caps stagger with math.min after breakStagger is added and before order/delay; proof frame frames/r02-stagger-ceil/frame.svg; focused test test_pickaxe_feel_pass71_round02.py failed first then passed."),
("pickaxe feel pass 71", "3",
 "Fault: break spark reach could be set up to 0.50 and look messy. Fix: PickaxeJuice adds breakSparkReachMax 0.35; sparks caps breakSparkReach with math.min before the reach multiply; proof frame frames/r03-spark-reach-max/frame.svg; focused test test_pickaxe_feel_pass71_round03.py failed first then passed."),
("pickaxe feel pass 71", "4",
 "Fault: break spark white could be set up to 0.25 and blow out. Fix: PickaxeJuice adds breakSparkWhiteMax 0.12; sparks caps breakSparkWhite with math.min before the white colour lerp; proof frame frames/r04-spark-white-max/frame.svg; focused test test_pickaxe_feel_pass71_round04.py failed first then passed."),
("pickaxe feel pass 71", "5",
 "Fault: break spark heat could be set up to 0.30 and turn orange. Fix: PickaxeJuice adds breakSparkHotMax 0.12; sparks caps breakSparkHot with math.min before the hot colour lerp; proof frame frames/r05-spark-hot-max/frame.svg; focused test test_pickaxe_feel_pass71_round05.py failed first then passed."),
("pickaxe feel pass 71", "6",
 "Fault: break spark life could be set up to 0.70 s and outstay a fast next swing. Fix: PickaxeJuice adds breakSparkLifeMax 0.45; sparks caps seconds with math.min after the breakSparkLife multiply and before safeColour; proof frame frames/r06-spark-life-max/frame.svg; focused test test_pickaxe_feel_pass71_round06.py failed first then passed."),
("pickaxe feel pass 71", "7",
 "Fault: stage 2 and 3 swing-start slashes sat at the same side offset as stage 1. Fix: PickaxeJuice adds swingSlashSideStage 0.04; pickaxeHeadPoint adds it to swingSide when stage >= 2 before the RightVector offset; proof frame frames/r07-swing-side-stage/frame.svg; focused test test_pickaxe_feel_pass71_round07.py failed first then passed."),
("pickaxe feel pass 71", "8",
 "Fault: stage 2 and 3 swing-start slashes sat at the same height as stage 1. Fix: PickaxeJuice adds swingSlashLiftStage 0.03; pickaxeHeadPoint adds it to swingLift when stage >= 2 before the UpVector offset; proof frame frames/r08-swing-lift-stage/frame.svg; focused test test_pickaxe_feel_pass71_round08.py failed first then passed."),
("pickaxe feel pass 71", "9",
 "Fault: stage 2 and 3 swing-start slashes started at the same forward distance as stage 1. Fix: PickaxeJuice adds swingSlashForwardStage 0.04; pickaxeHeadPoint adds it to swingForward when stage >= 2 before the LookVector offset; proof frame frames/r09-swing-forward-stage/frame.svg; focused test test_pickaxe_feel_pass71_round09.py failed first then passed."),
("pickaxe feel pass 71", "10",
 "Fault: total swing-start side offset could drift out of the swing lane. Fix: PickaxeJuice adds swingSlashSideCap 0.38; pickaxeHeadPoint caps swingSide with math.min after the stage shift and before the RightVector offset; proof frame frames/r10-swing-side-cap/frame.svg; focused test test_pickaxe_feel_pass71_round10.py failed first then passed."),
("pickaxe feel pass 71", "11",
 "Fault: stage 3 break centre fill could reach the pass 70 cap of 0.10. Fix: PickaxeJuice adds slashBreakCenterStage 0.09; slash caps breakCenter with math.min when stage >= 3 after slashBreakCenterMax and before the centre Size line; proof frame frames/r11-break-center-stage/frame.svg; focused test test_pickaxe_feel_pass71_round11.py failed first then passed."),
("pickaxe feel pass 71", "12",
 "Fault: stage 3 break thick boost could reach the pass 70 cap of 0.14 and printed no pass 71 line. Fix: PickaxeJuice adds slashBreakThickStage 0.12; slash caps breakThick with math.min when stage >= 3 after slashBreakThickMax and before thin multiply; pass 71 ready print added; proof frame frames/r12-break-thick-stage/frame.svg; focused test test_pickaxe_feel_pass71_round12.py failed first then passed."),
]
ledger_text = "".join(f"| {a} | {b} | {c} | {FIX} | TEST ONLY |\n" for a, b, c in rows)
ledger.write_text(l.replace(header, header + ledger_text, 1), encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 71 closed on the repo side after v794-base carry base check: stage 2/3 swing-start slash shifts to the swing side, higher and forward; pass 70 watch items answered (spark reach/white/hot/life caps, stagger ceil, span floor stage, stage 3 arc caps); proof frame per change and look check (TEST ONLY)

- **Pass 71 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38912 B, sha256 `361da8b89c643316`) and `PickaxeJuiceClient.luau` (165669 B, sha256 `a791e0886cce96f1`); `PickaxeCarry.luau` unchanged (131702 B). Pass 70 watch items: `slashSpanFloorStage = 2`, `slashBreakStaggerCeil = 0.016`, `breakSparkReachMax = 0.35`, `breakSparkWhiteMax = 0.12`, `breakSparkHotMax = 0.12`, `breakSparkLifeMax = 0.45`, `slashBreakCenterStage = 0.09`, `slashBreakThickStage = 0.12`. New win: `swingSlashSideStage = 0.04`, `swingSlashSideCap = 0.38`, `swingSlashLiftStage = 0.03`, `swingSlashForwardStage = 0.04` in `pickaxeHeadPoint` for stage 2/3 starts; stage 1 and normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass71_base.py` `Ran 3 tests OK` on `269e38bd9` (already up to date; v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1761 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 71` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass71/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play. Luau analyzer binary not on this VM.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge; new watch: stage 2/3 swing-start slashes sit clearly to their side, higher and forward without detaching from the body, 0.38 side cap keeps them in lane, stage 3 break arc stays clean, spark caps keep shower warm/tidy and it clears before the next fast swing. Pass 64-70 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 71 files `PickaxeJuice` 38912, `PickaxeJuiceClient` 165669 (and earlier pass 61-70 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 71 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-70; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 71 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 72 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 71 closed on the repo side after v794-base carry base check: stage 2/3 swing-start slash shifts to the swing side, higher and forward; pass 70 watch items answered (spark reach/white/hot/life caps, stagger ceil, span floor stage, stage 3 arc caps); proof frame per change and look check (TEST ONLY)

- **Pass 71 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38912 B, sha256 `361da8b89c643316`) and `PickaxeJuiceClient.luau` (165669 B, sha256 `a791e0886cce96f1`); `PickaxeCarry.luau` unchanged (131702 B): pass 70 watch items: span floor from stage 2, stagger ceil 0.016, spark reach max 0.35, white max 0.12, hot max 0.12, life max 0.45, stage 3 centre cap 0.09, thick cap 0.12; new win: stage 2/3 swing-start slash side +0.04 (cap 0.38), lift +0.03, forward +0.04; stage 1 and normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass71_base.py` `Ran 3 tests OK` on `269e38bd9` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1761 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 71` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass71/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: stage 2/3 swing-start slash shifts read clean and stay attached, side cap keeps them in lane, stage 3 break arc stays clean, spark caps keep shower warm and tidy and it clears before next fast swing. Pass 64-70 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 71 closed on the repo side after v794-base carry base check: stage 2/3 swing-start slash shifts to the swing side, higher and forward; pass 70 watch items answered (spark reach/white/hot/life caps, stagger ceil, span floor stage, stage 3 arc caps); proof frame per change and look check (TEST ONLY)**

- **Pass 71 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38912 B) and `PickaxeJuiceClient.luau` (165669 B); `PickaxeCarry.luau` unchanged (131702 B): span floor from stage 2, stagger ceil 0.016, spark reach max 0.35, white max 0.12, hot max 0.12, life max 0.45, stage 3 centre cap 0.09, thick cap 0.12; stage 2/3 swing-start slash side +0.04 (cap 0.38), lift +0.03, forward +0.04; stage 1 and normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass71_base.py` `Ran 3 tests OK` on `269e38bd9`; focused movement with base `Ran 65 tests OK`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3` intact; v794 baseline hashes unchanged.
- **Checks:** fail-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1761 tests OK (skipped=211)`; `cmp` BETA/map identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 71` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass71/frames/r01..r12` with `note.md` each, `look-check.svg`, `LOOK-CHECK.md`, logs; source SVG mockups, not live Play.
- **Watch:** stage 2/3 swing-start slash shifts read clean and stay attached, side cap keeps them in lane, stage 3 break arc stays clean, spark caps keep shower warm and tidy and it clears before next fast swing; earlier content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still open. Guardian push and TahaLaptop Play check owed; no save, no publish, no mine access; TEST ONLY, 0 Studio Play frames; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for `PickaxeJuice` 38912 and `PickaxeJuiceClient` 165669 (and earlier pass 61-70 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 71 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 72 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.

"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 08:10 CST:** pickaxe feel pass **70** was closed and pass **71** is now closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): stage 2/3 swing-start slash shifts to the swing side (+0.04, cap 0.38), lift (+0.03), forward (+0.04); pass 70 watch items answered (span floor from stage 2, stagger ceil 0.016, spark reach max 0.35, white max 0.12, hot max 0.12, life max 0.45, stage 3 centre cap 0.09, thick cap 0.12); 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1761 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 71` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass71/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 71 closed on the repo side (`" + FIX + "`); pass 71 shifts stage 2/3 swing-start slash to the swing side (+0.04, cap 0.38), higher (+0.03) and forward (+0.04), and answers pass 70 watch items (span floor from stage 2, stagger ceil 0.016, spark reach max 0.35, white max 0.12, hot max 0.12, life max 0.45, stage 3 centre cap 0.09, thick cap 0.12); proof frames + per-frame notes under `captures/pickaxe-feel-pass71/`; pass 61-71 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 71 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 72 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 70 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
