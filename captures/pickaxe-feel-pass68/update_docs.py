"""Update pickaxe feel pass 68 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "50e052a64"
STAMP = "2026-12-19 07:48 CST (Saturday)"
BOARD_STAMP = "2026-12-19 07:48"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 67 feel and look pass (19 Dec 2026)\n"
assert anchor in s
block = """## Pass 68 feel and look pass (19 Dec 2026)

Pass 68 answers the pass 67 watch items and adds one visible win: the breaking blow swing arc
now reads stronger than a normal hit (a little wider, fuller and brighter). The first-hit chip
pitches off plane so the twist reads as a struck flake, the crescent lead and tail followed
segments keep the arc joined, and the glint, stage bow light and dark tier chip hint are capped.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass68_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 68 base -> `Ran 65 tests`, `OK`.

### Pass 67 watch items tightened (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `firstSeamChipPitch = 12`: after the 20 degree tilt, the first-hit chip pitches 12 degrees off
  plane (`CFrame.Angles(rad(chipPitch), 0, 0)`), so the 45 degree twist shows the flake face and
  thickness and does not read as a square turning flat. Block shape, flake size, warm edge and
  hit-two Ball restore are unchanged.
- `slashLeadFollow = 0.03`: the segment after the lead follows the 0.06 outward lead reach, so
  the forward arc stays one smooth curve.
- `slashTailFollow = 0.02`: the segment before the tail follows the 0.04 inward tail draw, so
  the back arc tapers as one curve.
- `slashBowGlintCap = 0.03`: caps the centre glint after `slashBowGlint` (default 0.02).
- `slashBowWhiteMax = 0.045`: caps `bowWhite` after the stage 2/3 1.15x lift (default 0.0345),
  so later combo hits stay subtle.
- `firstSeamChipDarkCap = 0.06`: caps the dark tier chip hint after the 0.2 config clamp. Default
  stays 5% on obsidian and uranium only; the six other tiers get no tier mix.

### Breaking blow swing arc reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Only when `state.impactBreaking == true` in `slash`; normal hits and combo stages are identical
to pass 67. Each value is clamped and runs before the existing colour and transparency lines.

- `slashBreakSpan = 0.08`: arc span multiplies by 1.08 after `hitStreakSpan`, clamped 0.25.
- `slashBreakBow = 0.03`: `slashCrescentBow` multiplies by 1.03, clamped 0.2, before the bow step.
- `slashBreakLead = 0.03`: `leadReach` adds 0.03, clamped 0.25, before the lead radial move.
- `slashBreakTail = 0.02`: `tailDraw` adds 0.02, clamped 0.2, before the tail radial move.
- `slashBreakWhite = 0.03`: arc colour mixes 3% toward warm white `255,248,232` by `bendBand`
  after `bowSoft` and before core transparency.
- `slashBreakRim = 0.03`: `rimGlow` adds 0.03, clamped 0.4, before rim heat and rim alpha.

New print: `[Juice] feel pass 68 ready: chip pitches off plane, crescent joins follow lead and
tail, glint and stage light stay capped, breaking blow arc reads stronger`.

### Captures and look check (`captures/pickaxe-feel-pass68/`)

- One proof frame per change: `frames/r01-chip-pitch/` .. `frames/r12-break-rim/`, each with
  `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists all 12.
  `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`, the
  pass 67 watch items and the breaking blow arc.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: pitched chip still reads as a small flake and clears before hit two;
  follow joins do not make the arc look short or clumped; glint cap 0.03 and bow white cap
  0.045 keep stage 2/3 gentle; dark chip hint cap 0.06 stays a hint; breaking blow arc reads a
  little wider, fuller and brighter than a normal hit without a flash. Frames are source-based
  SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop. BETA map mine,
  seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 68 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 68 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass68_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass68_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1716 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 68 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 68` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass68/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 68 by eye (owed on TahaLaptop)

1. Hit a seam once: check the chip still reads as a small tilted flake with a struck twist, not
   a spinning square. Hit it again: check the weak spot is still the round tiered bloom.
2. Swing at a seam from the front and the side: check the forward arc stays joined at the lead
   and the back arc tapers without a notch. Check stage 2/3 centre light stays gentle.
3. Break a seam on the last hit: check the breaking blow arc reads a little wider, fuller and
   brighter than a normal hit, without a flash. Compare a normal hit on the same seam.
4. Use obsidian and uranium picks: check the chip dark hint stays a hint (5%, capped 6%).
5. Re-check pass 64-67 watch items and the carried-forward content flags.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 68 fit notes (19 Dec 2026)

- **Pass 67 watch items answered.** The chip could still read as a square turning flat, so
  pass 68 adds `firstSeamChipPitch = 12` after the 20 degree tilt (off-plane flake). The crescent
  lead reach and tail draw could leave a small notch at each end, so `slashLeadFollow = 0.03`
  and `slashTailFollow = 0.02` move the next segments with them. The centre glint and stage bow
  light had wide config clamps (0.1 and 0.2), so `slashBowGlintCap = 0.03` and
  `slashBowWhiteMax = 0.045` keep them subtle. The dark tier chip hint had a 0.2 clamp, so
  `firstSeamChipDarkCap = 0.06` keeps it a hint (5% default on obsidian/uranium only).
- **Next visible win: the breaking blow swing arc read the same as a normal hit.** Pass 68 adds
  breaking-only arc lifts in `slash`: `slashBreakSpan = 0.08`, `slashBreakBow = 0.03`,
  `slashBreakLead = 0.03`, `slashBreakTail = 0.02`, `slashBreakWhite = 0.03` and
  `slashBreakRim = 0.03`. They run only when `state.impactBreaking == true`, are clamped and run
  before the existing colour and transparency lines. No new part, tween, Trail, Aura or
  Attachment; normal hits are identical to pass 67.
- **Pass 67 watch items still hold.** Chip cap 0.55 s with pad clears before hit two; Ball
  restores for the weak spot; crescent turn 8 stays; hint 5% stays; stage 2/3 lift stays at 1.15x
  and is now capped.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 68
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
("pickaxe feel pass 68 base", "0",
 "Fault: feel passes 54-67 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass68_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 68", "1",
 "Fault: the first-hit block flake spun flat in plane and could read as a spinning square. Fix: PickaxeJuice adds firstSeamChipPitch 12; weakSpot adds CFrame.Angles(rad(chipPitch), 0, 0) after the 20 deg tilt before chipColour; proof frame frames/r01-chip-pitch/frame.svg; focused test test_pickaxe_feel_pass68_round01.py failed first then passed."),
("pickaxe feel pass 68", "2",
 "Fault: only the lead segment reached outward, leaving a notch at the forward arc. Fix: PickaxeJuice adds slashLeadFollow 0.03; slash moves the leadOrder == 1 segment radial * 0.03 after lead reach; proof frame frames/r02-lead-follow/frame.svg; focused test test_pickaxe_feel_pass68_round02.py failed first then passed."),
("pickaxe feel pass 68", "3",
 "Fault: only the tail segment pulled inward, leaving a notch at the back arc. Fix: PickaxeJuice adds slashTailFollow 0.02; slash moves the leadOrder == count - 2 segment radial * 0.02 after tail draw; proof frame frames/r03-tail-follow/frame.svg; focused test test_pickaxe_feel_pass68_round03.py failed first then passed."),
("pickaxe feel pass 68", "4",
 "Fault: the bowed centre glint could be set as high as 0.10 and read as a flash. Fix: PickaxeJuice adds slashBowGlintCap 0.03; slash caps bowGlint with math.min after CONFIG.slashBowGlint; proof frame frames/r04-bow-glint-cap/frame.svg; focused test test_pickaxe_feel_pass68_round04.py failed first then passed."),
("pickaxe feel pass 68", "5",
 "Fault: stage 2/3 bow white could be set as high as 0.20 and wash the centre white. Fix: PickaxeJuice adds slashBowWhiteMax 0.045; slash caps bowWhite after the stage 1.15x scale before the colour mix; proof frame frames/r05-bow-white-max/frame.svg; focused test test_pickaxe_feel_pass68_round05.py failed first then passed."),
("pickaxe feel pass 68", "6",
 "Fault: the dark tier chip hint could be set as high as 0.20 and drift from the weak spot palette. Fix: PickaxeJuice adds firstSeamChipDarkCap 0.06; weakSpot caps darkHint with math.min before chipColour lerp on dark tiers only; proof frame frames/r06-chip-dark-cap/frame.svg; focused test test_pickaxe_feel_pass68_round06.py failed first then passed."),
("pickaxe feel pass 68", "7",
 "Fault: the breaking blow swing arc looked the same as a normal hit. Fix: PickaxeJuice adds slashBreakSpan 0.08; slash multiplies span by 1.08 when state.impactBreaking == true after hitStreakSpan; proof frame frames/r07-break-span/frame.svg; focused test test_pickaxe_feel_pass68_round07.py failed first then passed."),
("pickaxe feel pass 68", "8",
 "Fault: the breaking blow crescent did not bow deeper than a normal hit. Fix: PickaxeJuice adds slashBreakBow 0.03; slash scales slashCrescentBow by 1.03 when breaking, clamped 0.2, before the bow step; proof frame frames/r08-break-bow/frame.svg; focused test test_pickaxe_feel_pass68_round08.py failed first then passed."),
("pickaxe feel pass 68", "9",
 "Fault: the breaking blow lead tip stopped at normal reach. Fix: PickaxeJuice adds slashBreakLead 0.03; slash adds 0.03 to leadReach when breaking, clamped 0.25, before the lead radial move; proof frame frames/r09-break-lead/frame.svg; focused test test_pickaxe_feel_pass68_round09.py failed first then passed."),
("pickaxe feel pass 68", "10",
 "Fault: the breaking blow bowed centre did not lift warm white. Fix: PickaxeJuice adds slashBreakWhite 0.03; slash mixes arc colour toward 255,248,232 by bendBand * 0.03 when breaking after bowSoft; proof frame frames/r10-break-white/frame.svg; focused test test_pickaxe_feel_pass68_round10.py failed first then passed."),
("pickaxe feel pass 68", "11",
 "Fault: the breaking blow tail draw matched a normal hit. Fix: PickaxeJuice adds slashBreakTail 0.02; slash adds 0.02 to tailDraw when breaking, clamped 0.2, before the tail radial move; proof frame frames/r11-break-tail/frame.svg; focused test test_pickaxe_feel_pass68_round11.py failed first then passed."),
("pickaxe feel pass 68", "12",
 "Fault: the breaking blow rim glint matched a normal hit and printed no pass 68 ready line. Fix: PickaxeJuice adds slashBreakRim 0.03; slash adds 0.03 to rimGlow when breaking, clamped 0.4, before rim heat and rim alpha; pass 68 ready print added; proof frame frames/r12-break-rim/frame.svg; focused test test_pickaxe_feel_pass68_round12.py failed first then passed."),
]
new_rows = "\n".join(f"| {a} | {b} | {c} | {FIX} | {d} |" for a, b, c, d in rows) + "\n"
# rows include the frame/test proof in text; keep 5 columns: area, round, fault and fix, commit, proof
ledger_text = ""
for a, b, c in rows:
    ledger_text += f"| {a} | {b} | {c} | {FIX} | source mockup + test pin (see docs/PICKAXE-FEEL.md) |\n"
l = l.replace(header, header + ledger_text, 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 68 closed on the repo side after v794-base carry base check: breaking blow swing arc reads stronger (wider, deeper bow, lead/tail, warm lift, rim glint); chip pitch and capped glint/stage light/dark hint answer pass 67 watch items; proof frame per change and look check (TEST ONLY)

- **Pass 68 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37547 B, sha256 `f34c893514223410`) and `PickaxeJuiceClient.luau` (155520 B, sha256 `e415562d7ea8e95b`); `PickaxeCarry.luau` unchanged (131702 B). Pass 67 watch items: chip pitch `firstSeamChipPitch = 12` off plane; `slashLeadFollow = 0.03` and `slashTailFollow = 0.02` join the arc ends; `slashBowGlintCap = 0.03`, `slashBowWhiteMax = 0.045`, `firstSeamChipDarkCap = 0.06` keep centre light and dark hint subtle. New win: breaking blow arc only (`state.impactBreaking == true`) gets `slashBreakSpan = 0.08`, `slashBreakBow = 0.03`, `slashBreakLead = 0.03`, `slashBreakTail = 0.02`, `slashBreakWhite = 0.03`, `slashBreakRim = 0.03`, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass68_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1716 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 68` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass68/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play. Luau analyzer binary not on this VM.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge; new watch: pitched chip still small flake and clears before hit two, follow joins do not shorten or clump arc, glint cap 0.03 and bow white cap 0.045 keep stage 2/3 gentle, dark chip hint cap 0.06 stays hint, breaking blow arc reads a little wider/fuller/brighter than a normal hit without a flash. Pass 64-67 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 68 files `PickaxeJuice` 37547, `PickaxeJuiceClient` 155520 (and earlier pass 61-67 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 68 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-67; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 68 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 69 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 68 closed on the repo side after v794-base carry base check: breaking blow swing arc reads stronger; pass 67 watch items tightened (chip pitch, arc joins, glint/stage/dark caps); proof frame per change and look check (TEST ONLY)

- **Pass 68 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37547 B, sha256 `f34c893514223410`) and `PickaxeJuiceClient.luau` (155520 B, sha256 `e415562d7ea8e95b`); `PickaxeCarry.luau` unchanged (131702 B): pass 67 watch items: chip pitch 12 deg off plane, lead follow 0.03, tail follow 0.02, bow glint cap 0.03, bow white max 0.045, dark chip hint cap 0.06; new win: breaking blow arc only gets span +8%, bow +3%, lead +0.03, tail +0.02, warm white +0.03, rim glow +0.03, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass68_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1716 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 68` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass68/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: pitched chip still small flake and clears before hit two, follow joins do not shorten or clump arc, glint/bow white caps keep stage 2/3 gentle, dark chip hint stays hint, breaking blow arc reads stronger without a flash. Pass 64-67 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 68 closed on the repo side after v794-base carry base check: breaking blow swing arc reads stronger; pass 67 watch items tightened (chip pitch, arc joins, glint/stage/dark caps); proof frame per change and look check (TEST ONLY)**

- **Pass 68 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37547 B) and `PickaxeJuiceClient.luau` (155520 B); `PickaxeCarry.luau` unchanged (131702 B): chip pitch 12 deg off plane, lead follow 0.03, tail follow 0.02, glint cap 0.03, bow white max 0.045, chip dark hint cap 0.06; breaking blow arc only: span +8%, bow +3%, lead +0.03, tail +0.02, warm white +0.03, rim glow +0.03, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass68_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3` intact; v794 baseline hashes unchanged.
- **Checks:** fail-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1716 tests OK (skipped=211)`; `cmp` BETA/map identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 68` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass68/frames/r01..r12` with `note.md` each, `look-check.svg`, `LOOK-CHECK.md`, logs; source SVG mockups, not live Play.
- **Watch:** pitched chip still small flake and clears before hit 2, follow joins do not shorten or clump arc, caps keep stage 2/3 and dark hint subtle, breaking blow arc reads wider/fuller/brighter than a normal hit without a flash; earlier content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still open. Guardian push and TahaLaptop Play check owed; no save, no publish, no mine access; TEST ONLY, 0 Studio Play frames; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for `PickaxeJuice` 37547 and `PickaxeJuiceClient` 155520 (and earlier pass 61-67 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 68 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 69 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.

"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 07:48 CST:** pickaxe feel pass **67** was closed and pass **68** is now closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): breaking blow swing arc reads stronger (span +8%, bow +3%, lead +0.03, tail +0.02, warm white +0.03, rim glow +0.03, all clamped, breaking only); pass 67 watch items tightened (chip pitch 12, lead follow 0.03, tail follow 0.02, glint cap 0.03, bow white max 0.045, chip dark hint cap 0.06); 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1716 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 68` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass68/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 68 closed on the repo side (`" + FIX + "`); pass 68 makes the breaking blow swing arc read stronger (span +8%, bow +3%, lead +0.03, tail +0.02, warm white +0.03, rim glow +0.03, clamped, breaking only) and tightens pass 67 watch items (chip pitch 12, lead follow 0.03, tail follow 0.02, glint cap 0.03, bow white max 0.045, chip dark hint cap 0.06); proof frames + per-frame notes under `captures/pickaxe-feel-pass68/`; pass 61-68 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 68 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 69 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 67 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
