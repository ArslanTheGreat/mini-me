"""Update pickaxe feel pass 70 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "8bd53fe11"
STAMP = "2026-12-19 08:08 CST (Saturday)"
BOARD_STAMP = "2026-12-19 08:08"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 69 feel and look pass (19 Dec 2026)\n"
assert anchor in s
block = """## Pass 70 feel and look pass (19 Dec 2026)

Pass 70 answers the pass 69 watch items and adds one visible win: the breaking blow now throws a
short spark shower that lifts higher, reaches wider, runs bigger, warmer, whiter and lasts a
little longer than a normal hit. It also adds a stage span floor, break join follows and caps
on the breaking thick, centre fill and extra trail. Changes are in byte-identical BETA and map
copies of `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from
merged main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6
only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass70_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 70 base -> `Ran 65 tests`, `OK`. Ran on merged origin
  `892d6c0f6` which did not touch the pickaxe files.

### Pass 69 watch items answered (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashBreakFollow = 0.015`: when breaking and `leadFollow > 0`, adds 0.015 to `leadFollow`
  before the 0.04 cap, so the wider lead tip stays joined.
- `slashBreakTailFollow = 0.01`: when breaking and `tailFollow > 0`, adds 0.01 to `tailFollow`
  before the 0.03 cap, so the drawn tail stays joined.
- `slashSpanFloor = 0.94`: keeps `span` at least `rad(slashSpanDeg) * 0.94` after all span
  modifiers, so fast stage 3 arcs never read too short.
- `slashBreakThickMax = 0.14`: caps `breakThick` after `slashBreakThick` (0.10) so stage 3
  breaking arcs never look bloated.
- `slashBreakCenterMax = 0.10`: caps `breakCenter` after `slashBreakCenterWidth` (0.08) so the
  arc never smears wide.
- `slashBreakStaggerMax = 0.005`: caps `breakStagger` after `slashBreakStagger` (0.004) so the
  extra trail never feels slow.

### Breaking blow spark shower reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

In `sparks`; only when `state.impactBreaking == true`, normal hits identical to pass 69. Uses
the same pooled sparks, no new part.

- `breakSparkUp = 0.12`: `up` adds 0.12 after `hitStreakSparkUp`, clamped 1.7, so sparks lift
  higher on the final hit.
- `breakSparkReach = 0.30`: `reach` multiplies by 1.30 after `hitStreakReach`, clamped 6, so the
  shower spreads wider.
- `breakSparkSize = 0.12`: `scale` multiplies by 1.12 after `hitStreakSize` and before
  `spark.Size`, so sparks read a touch bolder.
- `breakSparkHot = 0.10`: spark colour mixes 10% toward `hotColour` after the heat lerp, so the
  shower runs a little warmer.
- `breakSparkWhite = 0.08`: spark colour mixes 8% toward warm white `255,248,232` after the hot
  lift and before transparency 0, so sparks read on dark rock.
- `breakSparkLife = 0.12`: `seconds` multiplies by 1.12 after the seconds check (0.38 s to
  0.426 s), so the shower lingers just enough without feeling slow.

New print: `[Juice] feel pass 70 ready: break joins follow, span floor and break caps keep the
arc clean, breaking blow sparks lift higher, reach wider, run bigger, warmer, whiter and last
a little longer`.

### Captures and look check (`captures/pickaxe-feel-pass70/`)

- One proof frame per change: `frames/r01-break-lead-follow/` .. `frames/r12-spark-life/`, each
  with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists
  all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`,
  the pass 69 watch items and the breaking blow spark shower.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: breaking spark shower reads stronger than normal hits but not messy or
  orange; sparks still fade before a fast next swing; span floor does not make low-stage arcs
  too wide; extra trail cap keeps the final arc snappy; thick and centre caps keep the arc clean
  at stage 3. Frames are source-based SVG mockups, not live Studio Play screenshots; live look
  is owed on TahaLaptop. BETA map mine, seams, mine lighting, mine mouth and seam colours not
  touched.

### Tests run for pass 70 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 70 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass70_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass70_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1746 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 70 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 70` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass70/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 70 by eye (owed on TahaLaptop)

1. Break a seam on the last hit: check the spark shower lifts higher, spreads wider, runs
   bigger, warmer and brighter than a normal hit, without looking messy or orange. Check sparks
   fade before the next fast swing.
2. Swing fast through stage 3 on normal hits: check the arc does not look too short or wide.
3. Break a seam at stage 3: check the breaking arc body stays clean, not bloated or smeared,
   and the final sweep still feels snappy.
4. Hit a seam once: check the chip is still a small pitched flake and clears before hit two.
5. Re-check pass 64-69 watch items and the carried-forward content flags.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 70 fit notes (19 Dec 2026)

- **Pass 69 watch items answered.** Breaking arc joins needed to track the wider tip and drawn
  tail, so `slashBreakFollow = 0.015` and `slashBreakTailFollow = 0.01` add to the joins under
  the pass 69 caps. A `slashSpanFloor = 0.94` keeps stage 3 arcs from reading short. Caps
  `slashBreakThickMax = 0.14`, `slashBreakCenterMax = 0.10` and `slashBreakStaggerMax = 0.005`
  stop the breaking arc body bloating and the extra trail feeling slow.
- **Next visible win: breaking hit shower read the same as a normal hit.** Pass 68-69 made the
  breaking slash arc stronger; the sparks still matched a normal hit. Pass 70 adds breaking-only
  spark lifts in `sparks`: `breakSparkUp = 0.12`, `breakSparkReach = 0.30`,
  `breakSparkSize = 0.12`, `breakSparkHot = 0.10`, `breakSparkWhite = 0.08`,
  `breakSparkLife = 0.12`. Same pooled sparks, no new part, all clamped; normal hits identical
  to pass 69.
- **Pass 67-69 watch items still hold.** Chip stays a small pitched flake and clears before hit
  two; Ball restores for the weak spot; follow joins stay capped; glint, stage light and dark
  hint caps stay; breaking arc span, bow, lead, tail, white and rim stay under caps.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 70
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
("pickaxe feel pass 70 base", "0",
 "Fault: feel passes 54-69 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass70_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 70", "1",
 "Fault: breaking blow lead tip reached further than the next segment followed. Fix: PickaxeJuice adds slashBreakFollow 0.015; slash adds 0.015 to leadFollow when breaking and leadFollow > 0 before slashFollowMax cap; proof frame frames/r01-break-lead-follow/frame.svg; focused test test_pickaxe_feel_pass70_round01.py failed first then passed."),
("pickaxe feel pass 70", "2",
 "Fault: breaking blow drawn tail moved further in than the next segment followed. Fix: PickaxeJuice adds slashBreakTailFollow 0.01; slash adds 0.01 to tailFollow when breaking and tailFollow > 0 before slashTailFollowMax cap; proof frame frames/r02-break-tail-follow/frame.svg; focused test test_pickaxe_feel_pass70_round02.py failed first then passed."),
("pickaxe feel pass 70", "3",
 "Fault: stage 3 swing span could read too short. Fix: PickaxeJuice adds slashSpanFloor 0.94; slash keeps span at least rad(slashSpanDeg) * 0.94 after span modifiers and before tiltDeg; proof frame frames/r03-span-floor/frame.svg; focused test test_pickaxe_feel_pass70_round03.py failed first then passed."),
("pickaxe feel pass 70", "4",
 "Fault: breaking thick boost could be set up to 0.30 and look bloated at stage 3. Fix: PickaxeJuice adds slashBreakThickMax 0.14; slash caps breakThick with math.min before thin multiply; proof frame frames/r04-thick-cap/frame.svg; focused test test_pickaxe_feel_pass70_round04.py failed first then passed."),
("pickaxe feel pass 70", "5",
 "Fault: breaking centre fill could be set up to 0.20 and smear wide. Fix: PickaxeJuice adds slashBreakCenterMax 0.10; slash caps breakCenter with math.min before the breaking centre Size line; proof frame frames/r05-center-cap/frame.svg; focused test test_pickaxe_feel_pass70_round05.py failed first then passed."),
("pickaxe feel pass 70", "6",
 "Fault: breaking extra trail could be set up to 0.02 s and feel slow. Fix: PickaxeJuice adds slashBreakStaggerMax 0.005; slash caps breakStagger with math.min before stagger add; proof frame frames/r06-stagger-cap/frame.svg; focused test test_pickaxe_feel_pass70_round06.py failed first then passed."),
("pickaxe feel pass 70", "7",
 "Fault: breaking blow sparks rose no higher than a normal hit. Fix: PickaxeJuice adds breakSparkUp 0.12; sparks adds 0.12 to up when breaking after hitStreakSparkUp, clamped 1.7; proof frame frames/r07-spark-up/frame.svg; focused test test_pickaxe_feel_pass70_round07.py failed first then passed."),
("pickaxe feel pass 70", "8",
 "Fault: breaking blow sparks spread no wider than a normal hit. Fix: PickaxeJuice adds breakSparkReach 0.30; sparks multiplies reach by 1.30 when breaking after hitStreakReach, clamped 6; proof frame frames/r08-spark-reach/frame.svg; focused test test_pickaxe_feel_pass70_round08.py failed first then passed."),
("pickaxe feel pass 70", "9",
 "Fault: breaking blow sparks stayed the same size as a normal hit. Fix: PickaxeJuice adds breakSparkSize 0.12; sparks multiplies scale by 1.12 when breaking after hitStreakSize and before spark.Size; proof frame frames/r09-spark-size/frame.svg; focused test test_pickaxe_feel_pass70_round09.py failed first then passed."),
("pickaxe feel pass 70", "10",
 "Fault: breaking blow sparks stayed as cool as a normal hit. Fix: PickaxeJuice adds breakSparkHot 0.10; sparks mixes spark colour 10% toward hotColour when breaking after the heat lerp; proof frame frames/r10-spark-hot/frame.svg; focused test test_pickaxe_feel_pass70_round10.py failed first then passed."),
("pickaxe feel pass 70", "11",
 "Fault: breaking blow sparks had no warm white core to read on dark rock. Fix: PickaxeJuice adds breakSparkWhite 0.08; sparks mixes spark colour 8% toward 255,248,232 when breaking after breakSparkHot and before transparency 0; proof frame frames/r11-spark-white/frame.svg; focused test test_pickaxe_feel_pass70_round11.py failed first then passed."),
("pickaxe feel pass 70", "12",
 "Fault: breaking blow sparks faded as fast as a normal hit and printed no pass 70 line. Fix: PickaxeJuice adds breakSparkLife 0.12; sparks multiplies seconds by 1.12 when breaking after the seconds check; pass 70 ready print added; proof frame frames/r12-spark-life/frame.svg; focused test test_pickaxe_feel_pass70_round12.py failed first then passed."),
]
ledger_text = "".join(f"| {a} | {b} | {c} | {FIX} | TEST ONLY |\n" for a, b, c in rows)
ledger.write_text(l.replace(header, header + ledger_text, 1), encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 70 closed on the repo side after v794-base carry base check: breaking blow spark shower reads stronger (higher, wider, bigger, warmer, whiter, longer); pass 69 watch items answered (break joins, span floor, thick/centre/stagger caps); proof frame per change and look check (TEST ONLY)

- **Pass 70 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38416 B, sha256 `cbac77084963190f`) and `PickaxeJuiceClient.luau` (162263 B, sha256 `e8c42b69069c182d`); `PickaxeCarry.luau` unchanged (131702 B). Pass 69 watch items: `slashBreakFollow = 0.015`, `slashBreakTailFollow = 0.01`, `slashSpanFloor = 0.94`, `slashBreakThickMax = 0.14`, `slashBreakCenterMax = 0.10`, `slashBreakStaggerMax = 0.005`. New win: breaking blow sparks only (`state.impactBreaking == true`) get `breakSparkUp = 0.12`, `breakSparkReach = 0.30`, `breakSparkSize = 0.12`, `breakSparkHot = 0.10`, `breakSparkWhite = 0.08`, `breakSparkLife = 0.12`, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass70_base.py` `Ran 3 tests OK` on merged origin `892d6c0f6` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1746 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 70` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass70/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play. Luau analyzer binary not on this VM.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge; new watch: break spark shower reads stronger but not messy or orange, sparks fade before a fast next swing, span floor does not make low-stage arcs too wide, extra trail cap keeps final arc snappy, thick and centre caps keep arc clean at stage 3. Pass 64-69 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 70 files `PickaxeJuice` 38416, `PickaxeJuiceClient` 162263 (and earlier pass 61-69 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 70 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-69; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 70 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 71 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 70 closed on the repo side after v794-base carry base check: breaking blow spark shower reads stronger; pass 69 watch items answered (break joins, span floor, thick/centre/stagger caps); proof frame per change and look check (TEST ONLY)

- **Pass 70 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38416 B, sha256 `cbac77084963190f`) and `PickaxeJuiceClient.luau` (162263 B, sha256 `e8c42b69069c182d`); `PickaxeCarry.luau` unchanged (131702 B): pass 69 watch items: break lead follow +0.015, break tail follow +0.01, span floor 0.94, thick cap 0.14, centre cap 0.10, stagger cap 0.005; new win: breaking blow sparks only get up +0.12, reach x1.30, size x1.12, hot +0.10, white +0.08, life x1.12, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass70_base.py` `Ran 3 tests OK` on merged origin `892d6c0f6` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1746 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 70` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass70/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: break spark shower reads stronger but not messy or orange, sparks fade before a fast next swing, span floor does not make low-stage arcs too wide, extra trail cap keeps final arc snappy, thick and centre caps keep arc clean at stage 3. Pass 64-69 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 70 closed on the repo side after v794-base carry base check: breaking blow spark shower reads stronger (higher, wider, bigger, warmer, whiter, longer); pass 69 watch items answered (break joins, span floor, thick/centre/stagger caps); proof frame per change and look check (TEST ONLY)**

- **Pass 70 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (38416 B) and `PickaxeJuiceClient.luau` (162263 B); `PickaxeCarry.luau` unchanged (131702 B): break lead follow +0.015, break tail follow +0.01, span floor 0.94, thick cap 0.14, centre cap 0.10, stagger cap 0.005; breaking blow sparks only: up +0.12, reach x1.30, size x1.12, hot +0.10, white +0.08, life x1.12, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass70_base.py` `Ran 3 tests OK` on merged origin `892d6c0f6`; focused movement with base `Ran 65 tests OK`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3` intact; v794 baseline hashes unchanged.
- **Checks:** fail-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1746 tests OK (skipped=211)`; `cmp` BETA/map identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 70` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass70/frames/r01..r12` with `note.md` each, `look-check.svg`, `LOOK-CHECK.md`, logs; source SVG mockups, not live Play.
- **Watch:** break spark shower reads stronger but not messy or orange, sparks fade before a fast next swing, span floor does not make low-stage arcs too wide, extra trail cap keeps final arc snappy, thick and centre caps keep arc clean at stage 3; earlier content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still open. Guardian push and TahaLaptop Play check owed; no save, no publish, no mine access; TEST ONLY, 0 Studio Play frames; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for `PickaxeJuice` 38416 and `PickaxeJuiceClient` 162263 (and earlier pass 61-69 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 70 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 71 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.

"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 08:08 CST:** pickaxe feel pass **69** was closed and pass **70** is now closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): breaking blow spark shower reads stronger (up +0.12, reach x1.30, size x1.12, hot +0.10, white +0.08, life x1.12, clamped, breaking only); pass 69 watch items answered (break lead follow +0.015, break tail follow +0.01, span floor 0.94, thick cap 0.14, centre cap 0.10, stagger cap 0.005); 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1746 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 70` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass70/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 70 closed on the repo side (`" + FIX + "`); pass 70 adds a breaking blow spark shower (up +0.12, reach x1.30, size x1.12, hot +0.10, white +0.08, life x1.12, clamped, breaking only) and answers pass 69 watch items (break lead follow +0.015, break tail follow +0.01, span floor 0.94, thick cap 0.14, centre cap 0.10, stagger cap 0.005); proof frames + per-frame notes under `captures/pickaxe-feel-pass70/`; pass 61-70 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 70 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 71 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 69 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
