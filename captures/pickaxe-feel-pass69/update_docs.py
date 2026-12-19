"""Update pickaxe feel pass 69 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "05e2c162d"
STAMP = "2026-12-19 07:58 CST (Saturday)"
BOARD_STAMP = "2026-12-19 07:58"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 68 feel and look pass (19 Dec 2026)\n"
assert anchor in s
block = """## Pass 69 feel and look pass (19 Dec 2026)

Pass 69 answers the pass 68 watch items and adds one visible win: the breaking blow swing arc
now reads fuller in body as well as wider. It caps the follow joins, chip grow and breaking
row boosts so none can crowd, clump or flash, then thickens the breaking arc, fills its centre,
stretches the lead tip, tapers the tail, lifts the crest and trails the segments a touch
longer. Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass69_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 69 base -> `Ran 65 tests`, `OK`.

### Pass 68 watch items capped (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashFollowMax = 0.04`: caps `leadFollow` after `slashLeadFollow` (default 0.03), so the
  forward join cannot step out of line or crowd the arc.
- `slashTailFollowMax = 0.03`: caps `tailFollow` after `slashTailFollow` (default 0.02), so the
  back join cannot shorten or clump the arc.
- `firstSeamChipGrowCap = 1.7`: caps `chipGrow` after `firstSeamChipGrow` (default 1.55, old
  clamp 2.2), so the pitched chip stays a small flake. Life cap 0.55 s with 0.05 pad kept.
- `slashBreakWhiteMax = 0.035`: caps `breakWhite` after `slashBreakWhite` (default 0.03), so
  the breaking warm lift never reads as a flash.
- `slashBreakRimMax = 0.18`: caps `rimGlow` after `slashBreakRim` is added (default 0.17), so
  the breaking rim stays clean.
- `slashBreakSpanMax = 0.10`: caps `breakSpan` after `slashBreakSpan` (default 0.08), so the
  final arc never over-widens into a clump.

### Breaking blow arc reads fuller in body (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Only when `state.impactBreaking == true` in `slash`; normal hits and combo stages are identical
to pass 68. Each value is clamped and runs before the arc Size, CFrame or delay line it feeds.

- `slashBreakThick = 0.10`: `thin` multiplies by 1.10 after the taper line, so the whole arc
  reads fuller on the final hit.
- `slashBreakCenterWidth = 0.08`: adds a second centre Size line using `breakCenter`, clamped
  0.2; the base centre line is kept intact and `breakCenter` is 0 when not breaking.
- `slashBreakLeadFlare = 0.08`: stretches only the lead segment (`lead * breakLeadFlare`) after
  the `tipGrow` line, clamped 0.25.
- `slashBreakTailThin = 0.06`: adds 0.06 to `tailThin`, clamped 0.5, so the tail sharpens.
- `slashBreakCrest = 0.04`: lifts the crest by `bendBand * 0.04` after `centerLift`, clamped
  0.15, so ends stay put.
- `slashBreakStagger = 0.004`: adds 0.004 s to `stagger` when breaking, clamped 0.02, so the
  final arc trails out a touch longer.

New print: `[Juice] feel pass 69 ready: follow joins and breaking boosts are capped, breaking
blow arc body is thicker, fuller, longer at the tip, thinner at the tail and lifted at the
crest`.

### Captures and look check (`captures/pickaxe-feel-pass69/`)

- One proof frame per change: `frames/r01-lead-follow-cap/` .. `frames/r12-break-stagger/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the pass 68 watch items and the breaking blow arc.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: capped joins still look smooth and stage 3 arc is not too short; breaking
  arc body is not bloated or smeared at stage 3; longer lead tip and thinner tail stay joined;
  extra 0.004 s stagger does not feel slow; break warm lift and rim glow stay clean. Frames are
  source-based SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop.
  BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 69 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 69 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass69_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass69_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1731 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 69 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 69` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass69/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 69 by eye (owed on TahaLaptop)

1. Hit a seam once: check the pitched chip stays a small flake and clears before hit two.
2. Swing through stage 2 and 3: check the forward and back arc joins stay smooth and the arc is
   not short or clumped.
3. Break a seam on the last hit: check the arc body reads fuller and stronger than a normal hit
   (thicker, fuller centre, longer tip, sharper tail, lifted crest), still a clean crescent and
   not bloated, smeared or flashy. Check the slightly longer trail does not feel slow.
4. Use obsidian and uranium picks: check the chip dark hint stays a hint.
5. Re-check pass 64-68 watch items and the carried-forward content flags.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 69 fit notes (19 Dec 2026)

- **Pass 68 watch items capped.** Pass 68 gave follow joins, chip grow and breaking boosts wide
  clamps (0.15, 0.12, 2.2, 0.15, 0.4, 0.25) that could crowd the arc, grow the flake large or read
  flashy. Pass 69 adds `slashFollowMax = 0.04`, `slashTailFollowMax = 0.03`,
  `firstSeamChipGrowCap = 1.7`, `slashBreakWhiteMax = 0.035`, `slashBreakRimMax = 0.18` and
  `slashBreakSpanMax = 0.10`. Defaults stay as pass 68 and sit under each cap.
- **Next visible win: breaking arc body read wider but still thin in body.** Pass 68 widened and
  deepened the breaking blow arc; pass 69 fills the body only when `state.impactBreaking == true`:
  `slashBreakThick = 0.10`, `slashBreakCenterWidth = 0.08`, `slashBreakLeadFlare = 0.08`,
  `slashBreakTailThin = 0.06`, `slashBreakCrest = 0.04` and `slashBreakStagger = 0.004`. All are
  clamped; the base centre Size line is kept and normal hits are identical to pass 68. No new
  part, tween, Trail, Aura or Attachment.
- **Pass 67-68 watch items still hold.** Chip cap 0.55 s with pad clears before hit two; Ball
  restores for the weak spot; pitch 12 and twist 45 stay; crescent turn 8, lead reach 0.06 and
  tail draw 0.04 stay; hint 5% on dark tiers stays; stage 2/3 bow white 0.0345 stays under cap.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 69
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
("pickaxe feel pass 69 base", "0",
 "Fault: feel passes 54-68 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass69_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 69", "1",
 "Fault: lead follow could be set up to 0.15 and crowd the forward arc. Fix: PickaxeJuice adds slashFollowMax 0.04; slash caps leadFollow with math.min before the lead follow move; proof frame frames/r01-lead-follow-cap/frame.svg; focused test test_pickaxe_feel_pass69_round01.py failed first then passed."),
("pickaxe feel pass 69", "2",
 "Fault: tail follow could be set up to 0.12 and shorten the back arc. Fix: PickaxeJuice adds slashTailFollowMax 0.03; slash caps tailFollow with math.min before the tail follow move; proof frame frames/r02-tail-follow-cap/frame.svg; focused test test_pickaxe_feel_pass69_round02.py failed first then passed."),
("pickaxe feel pass 69", "3",
 "Fault: chip grow could be set up to 2.2x and the flake could read large. Fix: PickaxeJuice adds firstSeamChipGrowCap 1.7; weakSpot caps chipGrow with math.min before the chip tween; proof frame frames/r03-chip-grow-cap/frame.svg; focused test test_pickaxe_feel_pass69_round03.py failed first then passed."),
("pickaxe feel pass 69", "4",
 "Fault: breaking warm white could be set up to 0.15 and read as a flash. Fix: PickaxeJuice adds slashBreakWhiteMax 0.035; slash caps breakWhite with math.min before the warm colour mix; proof frame frames/r04-break-white-cap/frame.svg; focused test test_pickaxe_feel_pass69_round04.py failed first then passed."),
("pickaxe feel pass 69", "5",
 "Fault: breaking rim glow could reach 0.40 and look flashy. Fix: PickaxeJuice adds slashBreakRimMax 0.18; slash caps rimGlow with math.min after breakRim is added and before rim alpha; proof frame frames/r05-break-rim-cap/frame.svg; focused test test_pickaxe_feel_pass69_round05.py failed first then passed."),
("pickaxe feel pass 69", "6",
 "Fault: breaking span boost could reach 25% and clump the arc. Fix: PickaxeJuice adds slashBreakSpanMax 0.10; slash caps breakSpan with math.min before the span scale; proof frame frames/r06-break-span-cap/frame.svg; focused test test_pickaxe_feel_pass69_round06.py failed first then passed."),
("pickaxe feel pass 69", "7",
 "Fault: breaking arc read wider but still thin in body. Fix: PickaxeJuice adds slashBreakThick 0.10; slash multiplies thin by 1.10 when breaking before the arc Size lines; proof frame frames/r07-break-thick/frame.svg; focused test test_pickaxe_feel_pass69_round07.py failed first then passed."),
("pickaxe feel pass 69", "8",
 "Fault: breaking arc centre fill matched a normal hit. Fix: PickaxeJuice adds slashBreakCenterWidth 0.08; slash adds a breaking centre Size line using breakCenter after the base centre line; proof frame frames/r08-break-center-width/frame.svg; focused test test_pickaxe_feel_pass69_round08.py failed first then passed."),
("pickaxe feel pass 69", "9",
 "Fault: breaking lead tip stayed at normal tip length. Fix: PickaxeJuice adds slashBreakLeadFlare 0.08; slash stretches only the lead segment arc Size.X by lead * breakLeadFlare when breaking after tipGrow; proof frame frames/r09-break-lead-flare/frame.svg; focused test test_pickaxe_feel_pass69_round09.py failed first then passed."),
("pickaxe feel pass 69", "10",
 "Fault: breaking tail stayed as thick as a normal hit. Fix: PickaxeJuice adds slashBreakTailThin 0.06; slash adds 0.06 to tailThin when breaking, clamped 0.5, before the tail Size line; proof frame frames/r10-break-tail-thin/frame.svg; focused test test_pickaxe_feel_pass69_round10.py failed first then passed."),
("pickaxe feel pass 69", "11",
 "Fault: breaking arc crest did not lift above a normal hit. Fix: PickaxeJuice adds slashBreakCrest 0.04; slash adds bendBand * 0.04 upward when breaking after centerLift; proof frame frames/r11-break-crest/frame.svg; focused test test_pickaxe_feel_pass69_round11.py failed first then passed."),
("pickaxe feel pass 69", "12",
 "Fault: breaking arc segments trailed at normal stagger and printed no pass 69 line. Fix: PickaxeJuice adds slashBreakStagger 0.004; slash adds 0.004 to stagger when breaking before delay = order * stagger; pass 69 ready print added; proof frame frames/r12-break-stagger/frame.svg; focused test test_pickaxe_feel_pass69_round12.py failed first then passed."),
]
ledger_text = "".join(f"| {a} | {b} | {c} | {FIX} | TEST ONLY |\n" for a, b, c in rows)
ledger.write_text(l.replace(header, header + ledger_text, 1), encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 69 closed on the repo side after v794-base carry base check: breaking blow arc body reads fuller (thick, centre fill, lead tip, tail thin, crest lift, stagger); pass 68 watch items capped (follow joins, chip grow, break white/rim/span); proof frame per change and look check (TEST ONLY)

- **Pass 69 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37990 B, sha256 `f8d9131d787d9730`) and `PickaxeJuiceClient.luau` (158953 B, sha256 `23eaca8dcf498cd8`); `PickaxeCarry.luau` unchanged (131702 B). Pass 68 watch caps: `slashFollowMax = 0.04`, `slashTailFollowMax = 0.03`, `firstSeamChipGrowCap = 1.7`, `slashBreakWhiteMax = 0.035`, `slashBreakRimMax = 0.18`, `slashBreakSpanMax = 0.10`. New win: breaking blow arc only (`state.impactBreaking == true`) gets `slashBreakThick = 0.10`, `slashBreakCenterWidth = 0.08`, `slashBreakLeadFlare = 0.08`, `slashBreakTailThin = 0.06`, `slashBreakCrest = 0.04`, `slashBreakStagger = 0.004`, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass69_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1731 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 69` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass69/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play. Luau analyzer binary not on this VM.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge; new watch: capped joins still smooth and stage 3 arc not too short, breaking arc body not bloated or smeared at stage 3, longer lead tip and thinner tail stay joined, extra 0.004 s stagger does not feel slow, break warm lift and rim glow stay clean. Pass 64-68 watch items still hold.
- **Queued work written into this handoff:** (1) guardian push for pass 69 files `PickaxeJuice` 37990, `PickaxeJuiceClient` 158953 (and earlier pass 61-68 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 69 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-68; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 69 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 70 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 69 closed on the repo side after v794-base carry base check: breaking blow arc body reads fuller; pass 68 watch items capped (follow joins, chip grow, break white/rim/span); proof frame per change and look check (TEST ONLY)

- **Pass 69 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37990 B, sha256 `f8d9131d787d9730`) and `PickaxeJuiceClient.luau` (158953 B, sha256 `23eaca8dcf498cd8`); `PickaxeCarry.luau` unchanged (131702 B): pass 68 watch caps: lead follow max 0.04, tail follow max 0.03, chip grow cap 1.7, break white max 0.035, break rim max 0.18, break span max 0.10; new win: breaking blow arc only gets thick +10%, centre fill +0.08, lead tip +0.08, tail thin +0.06, crest lift 0.04, stagger +0.004 s, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass69_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1731 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 69` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass69/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: capped joins still smooth and stage 3 arc not too short, breaking arc body not bloated or smeared, lead tip and tail stay joined, extra stagger does not feel slow, break lift and rim stay clean. Pass 64-68 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 69 closed on the repo side after v794-base carry base check: breaking blow arc body reads fuller (thick, centre fill, lead tip, tail thin, crest lift, stagger); pass 68 watch items capped (follow joins, chip grow, break white/rim/span); proof frame per change and look check (TEST ONLY)**

- **Pass 69 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37990 B) and `PickaxeJuiceClient.luau` (158953 B); `PickaxeCarry.luau` unchanged (131702 B): lead follow max 0.04, tail follow max 0.03, chip grow cap 1.7, break white max 0.035, break rim max 0.18, break span max 0.10; breaking blow arc only: thick +10%, centre fill +0.08, lead tip +0.08, tail thin +0.06, crest lift 0.04, stagger +0.004 s, all clamped; normal hits unchanged. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, no movement changes.
- **Base check first:** `test_pickaxe_feel_pass69_base.py` `Ran 3 tests OK`; focused movement with base `Ran 65 tests OK`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3` intact; v794 baseline hashes unchanged.
- **Checks:** fail-first 12 `FAILED (failures=12)`; after fix 12 round OK, base + 12 `15 OK`; focused pickaxe `Ran 1731 tests OK (skipped=211)`; `cmp` BETA/map identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 13 `pickaxe feel pass 69` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass69/frames/r01..r12` with `note.md` each, `look-check.svg`, `LOOK-CHECK.md`, logs; source SVG mockups, not live Play.
- **Watch:** capped joins still smooth and stage 3 arc not too short, breaking arc body not bloated or smeared at stage 3, lead tip and tail stay joined, extra stagger does not feel slow, break lift and rim stay clean; earlier content flags (shared CC0 tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still open. Guardian push and TahaLaptop Play check owed; no save, no publish, no mine access; TEST ONLY, 0 Studio Play frames; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
- **Queued work:** guardian push for `PickaxeJuice` 37990 and `PickaxeJuiceClient` 158953 (and earlier pass 61-68 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 69 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 70 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.

"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 07:58 CST:** pickaxe feel pass **68** was closed and pass **69** is now closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): breaking blow arc body reads fuller (thick +10%, centre fill 0.08, lead tip 0.08, tail thin 0.06, crest lift 0.04, stagger +0.004 s, clamped, breaking only); pass 68 watch items capped (lead follow max 0.04, tail follow max 0.03, chip grow cap 1.7, break white max 0.035, break rim max 0.18, break span max 0.10); 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1731 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 69` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass69/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 69 closed on the repo side (`" + FIX + "`); pass 69 makes the breaking blow arc body read fuller (thick +10%, centre fill 0.08, lead tip 0.08, tail thin 0.06, crest lift 0.04, stagger +0.004 s, clamped, breaking only) and caps pass 68 watch items (lead follow max 0.04, tail follow max 0.03, chip grow cap 1.7, break white max 0.035, break rim max 0.18, break span max 0.10); proof frames + per-frame notes under `captures/pickaxe-feel-pass69/`; pass 61-69 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 69 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 70 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 68 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
