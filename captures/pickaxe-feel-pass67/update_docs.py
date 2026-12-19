"""Update pickaxe feel pass 67 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "f89fbbd0b"
STAMP = "2026-12-19 07:41 CST (Saturday)"
BOARD_STAMP = "2026-12-19 07:41"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 66 feel and look pass (19 Dec 2026)\n"
assert anchor in s
block = """## Pass 67 feel and look pass (19 Dec 2026)

Pass 67 picks up the pass 66 watch items and makes two visible feel wins: the first-hit chip
now reads as a tilted spinning block flake (not a round stray dot), and the slash crescent now
turns with its bow slope, tapers with lead reach and tail draw, and keeps a subtle lit centre.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish. Fix commit `f89fbbd0b`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass67_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 67 base -> `Ran 65 tests`, `OK`.

### First-hit chip reads as a struck flake, not a stray dot (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `part.Shape = Enum.PartType.Block` in the first-hit chip branch: the pooled weak spot part was
  a Ball, so the chip read as a round dot. After the branch, `part.Shape = Enum.PartType.Ball`
  restores the ball for the hit-two weak spot; no new pool or part.
- `firstSeamChipWide = 1.25`: chip flake X size is 1.25x base (about 0.2375), wider than tall.
- `firstSeamChipFlat = 0.55`: chip flake Z depth is 0.55x base (about 0.1045), so the thin face
  turns toward the player.
- `firstSeamChipTilt = 20`: chip CFrame tilts 20 degrees so it reads angled and struck.
- `firstSeamChipEdge = 0.04`: chip mixes 4% toward warm off-white `255,244,226` after the 30%
  white core and before the dark tier hint, matching the weak spot edge palette.
- `firstSeamChipSpin = 45`: chip tween adds a 45 degree CFrame twist while it fades, so the
  flake reads struck and moving, not a static dot. The size pop, alpha, cleanup cap and gap
  clearance from pass 66 are unchanged: default total 0.23 s, worst case 0.55 s, clearing before
  a fast second hit. Dark hint stays 5% on obsidian/uranium only.

### Slash crescent reads curved from the side and keeps a subtle warm centre (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCrescentTurn = 8`: after bow and belly, each arc segment turns around local Y by
  `rad(8 * cos(pi * t))`, following the bow slope so the curve reads smooth from the side and
  not skewed flat pieces.
- `slashLeadReach = 0.06`: leading segment moves 0.06 outward along its radial so the swing
  reads eager.
- `slashTailDraw = 0.04`: trailing segments pull 0.04 inward along radial so the crescent
  tapers into its tail.
- `slashBowSoft = 0.03`: after the 3% white and 4% hot bow mixes, the bowed centre pulls 3% back
  toward base colour so the warm centre stays subtle on strong hit streaks.
- `slashBowGlint = 0.02`: bowed centre transparency lowers by `bendBand * 0.02` after crest
  glint, so the curve reads clean without a flash.
- `slashBowStage = 0.15`: `bowWhite` scales 1.15x on stage 2 and 3 before clamping back to 0.2,
  so later combo hits catch a touch more bow light. Ends/knots/span/seconds/stage tilts stay
  unchanged; no Trail, Aura, Attachment or new part.

New print: `[Juice] feel pass 67 ready: first seam chip reads as a tilted spinning flake,
crescent follows its curve with lead reach, tail draw and soft centre`. Pass 66 watch items
still hold: chip reads stronger and not a stray dot, chip clears before a fast hit two, crescent
not side-warped, warm centre subtle, chip dark hint stays a hint; pass 64-65 hint and beat
items and the weak spot gap stay as before.

### Captures and look check (`captures/pickaxe-feel-pass67/`)

- One proof frame per change: `frames/r01-chip-block-shape/` .. `frames/r12-bow-stage/`, each
  with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md` lists
  all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against `docs/PICKAXE-SHAPE.md`
  and the pass 66 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the chip must read as a small tilted flake and hit-two weak spot as a round
  bloom again (ball restored); flake twist must read as a struck chip, not a spinning square;
  crescent must look smooth from side and front and lead/tail reach must not break the arc;
  centre glint and stage boost must stay subtle; chip dark hint must stay a hint. Frames are
  source-based SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop.
  BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 67 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 67 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass67_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass67_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1701 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 67 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 67` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass67/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 67 by eye (owed on TahaLaptop)

1. Hit a seam once: check the chip reads as a small tilted flat flake that twists a little as
   it fades, not a round stray dot. Hit the seam again: check the weak spot is a round tiered
   bloom again (ball shape restored).
2. Mine fast on uranium: check the chip still clears before hit two and the weak spot still
   clears 0.063 s before the next fast swing.
3. Swing at a seam from the front and the side: check the crescent curve reads smooth, not
   skewed or warped; check the leading tip reaches out and the tail draws in without breaking
   the arc.
4. Check the bowed centre glint is subtle on stage 1, and stage 2/3 bow white is a touch
   brighter but still subtle on strong streaks.
5. Use obsidian and uranium picks: check the chip's 5% dark hint stays a hint, and other six
   tiers stay warm with no tier mix.
6. Re-check pass 64-66 watch items: hints subtle, shade beat 0.02 s, dust beat 0.03 s, weak spot
   hold 0.04 s, and the carried-forward content flags.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 67 fit notes (19 Dec 2026)

- **First-hit chip read as a round dot.** Pass 66 showed the chip on the pooled weak spot part,
  which is a Ball, so it could look like a stray dot. Pass 67 switches the part to Block only in
  the chip branch (`part.Shape = Enum.PartType.Block`), widens the flake 1.25x, flattens depth
  to 0.55x, tilts it 20 degrees, twists it 45 degrees while fading, and adds a 4% warm off-white
  edge. After the branch `part.Shape = Enum.PartType.Ball` restores the round weak spot for hit
  two. The same pooled part, token, cap (0.55 s with pad) and dark hint (5%) stay.
- **Crescent could look side-warped.** Pass 66 bowed segments in Z without turning them, so from
  the side flat pieces followed a curve. Pass 67 turns each segment around local Y by
  `8 * cos(pi * t)` degrees (`slashCrescentTurn`) to follow the bow slope, reaches the lead tip
  0.06 outward (`slashLeadReach`), draws the tail 0.04 inward (`slashTailDraw`) and adds a 0.02
  centre glint (`slashBowGlint`).
- **Warm centre stays subtle.** `slashBowSoft = 0.03` pulls the centre 3% back toward base
  colour after the 3% white and 4% hot mixes; `slashBowStage = 0.15` lifts bow white only 15%
  on stage 2 and 3, clamped to 0.2. No flash or bloom is added.
- **Pass 66 watch items still hold.** Chip clears before hit two (0.23 s default, 0.55 s worst
  case, 0.153 s before the fastest 0.703 s gap), dark hint stays 5% on obsidian/uranium only,
  warm centre stays subtle, crescent reads curved, and the pass 64-65 hint/beat/weak spot
  clearances are untouched.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 67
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
("pickaxe feel pass 67 base", "0",
 "Fault: feel passes 54-66 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass67_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 67", "1",
 "Fault: the first seam chip used the Ball weak spot part and could read as a round stray dot. Fix: PickaxeJuiceClient weakSpot chip branch sets part.Shape = Enum.PartType.Block; after the branch part.Shape = Enum.PartType.Ball restores the ball for hit-two weak spot; proof frame frames/r01-chip-block-shape/frame.svg; focused test test_pickaxe_feel_pass67_round01.py failed first then passed."),
("pickaxe feel pass 67", "2",
 "Fault: a square block chip still read too small and even. Fix: PickaxeJuice adds firstSeamChipWide 1.25; weakSpot builds chipFlake with X = chipDims.X * 1.25 and assigns part.Size = chipFlake; proof frame frames/r02-chip-wide/frame.svg; focused test test_pickaxe_feel_pass67_round02.py failed first then passed."),
("pickaxe feel pass 67", "3",
 "Fault: a thick block chip looked cube-like, not a flake. Fix: PickaxeJuice adds firstSeamChipFlat 0.55; weakSpot sets chipFlake.Z = chipDims.Z * 0.55 so the thin face turns to the player; proof frame frames/r03-chip-flat/frame.svg; focused test test_pickaxe_feel_pass67_round03.py failed first then passed."),
("pickaxe feel pass 67", "4",
 "Fault: an axis-aligned flake looked stamped, not struck. Fix: PickaxeJuice adds firstSeamChipTilt 20; weakSpot rotates chip CFrame by CFrame.Angles(0, 0, rad(chipTilt)) after lift; proof frame frames/r04-chip-tilt/frame.svg; focused test test_pickaxe_feel_pass67_round04.py failed first then passed."),
("pickaxe feel pass 67", "5",
 "Fault: the chip white core could look plain next to the weak spot palette. Fix: PickaxeJuice adds firstSeamChipEdge 0.04; weakSpot mixes chip colour 4% toward 255,244,226 after white core and before dark tier hint; proof frame frames/r05-chip-warm-edge/frame.svg; focused test test_pickaxe_feel_pass67_round05.py failed first then passed."),
("pickaxe feel pass 67", "6",
 "Fault: a static tilted flake could still feel like a sticker instead of a struck chip. Fix: PickaxeJuice adds firstSeamChipSpin 45; weakSpot chip tween adds CFrame = part.CFrame * CFrame.Angles(0, 0, rad(chipSpin)) alongside grow and fade; proof frame frames/r06-chip-spin/frame.svg; focused test test_pickaxe_feel_pass67_round06.py failed first then passed."),
("pickaxe feel pass 67", "7",
 "Fault: bowed slash segments stayed flat on the arc plane and could look warped from the side. Fix: PickaxeJuice adds slashCrescentTurn 8; slash turns each segment by CFrame.Angles(0, rad(8 * cos(pi * t)), 0) after bow and belly so it follows the slope; proof frame frames/r07-crescent-turn/frame.svg; focused test test_pickaxe_feel_pass67_round07.py failed first then passed."),
("pickaxe feel pass 67", "8",
 "Fault: the warm bowed centre could push too warm on strong hit streaks. Fix: PickaxeJuice adds slashBowSoft 0.03; slash mixes arc colour 3% back toward safeColour by bendBand * bowSoft after bowHeat, keeping the centre subtle; proof frame frames/r08-bow-soft/frame.svg; focused test test_pickaxe_feel_pass67_round08.py failed first then passed."),
("pickaxe feel pass 67", "9",
 "Fault: the leading slash tip stopped at the arc radius and did not read eager. Fix: PickaxeJuice adds slashLeadReach 0.06; slash adds radial * (lead * leadReach) after crescent turn so the leading segment reaches outward; proof frame frames/r09-lead-reach/frame.svg; focused test test_pickaxe_feel_pass67_round09.py failed first then passed."),
("pickaxe feel pass 67", "10",
 "Fault: the trailing slash tail kept full radius and did not taper. Fix: PickaxeJuice adds slashTailDraw 0.04; slash subtracts radial * ((1 - t) * tailDraw) so trailing segments pull inward and the crescent tapers; proof frame frames/r10-tail-draw/frame.svg; focused test test_pickaxe_feel_pass67_round10.py failed first then passed."),
("pickaxe feel pass 67", "11",
 "Fault: the bowed centre had no alpha focus and could read flat. Fix: PickaxeJuice adds slashBowGlint 0.02; slash lowers transparency by bendBand * bowGlint after crestGlint (floor 0.02), a small clean glint without flash; proof frame frames/r11-bow-glint/frame.svg; focused test test_pickaxe_feel_pass67_round11.py failed first then passed."),
("pickaxe feel pass 67", "12",
 "Fault: later combo stages did not catch any extra bow light. Fix: PickaxeJuice adds slashBowStage 0.15; slash scales bowWhite by 1.15x on stage 2 and 3 before clamping to 0.2 and before the bowWhite mix; adds the pass 67 ready print; proof frame frames/r12-bow-stage/frame.svg; focused test test_pickaxe_feel_pass67_round12.py failed first then passed."),
]
clean_rows = [f"| {a} | {rn} | {txt} | {FIX} | TEST ONLY |" for a, rn, txt in rows]
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 67 closed on the repo side after v794-base carry base check: first-hit chip reads as tilted spinning block flake (ball restored for weak spot), crescent turns with bow slope, lead reaches, tail draws, centre soft and subtle; pass 66 watch items still hold; proof frame per change and look check (TEST ONLY)

- **Pass 67 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37081 B, sha256 `9f55f26f1faf635b`) and `PickaxeJuiceClient.luau` (152248 B, `c4001e29b361c6c0`); `PickaxeCarry.luau` unchanged (131702 B). New config: `firstSeamChipWide 1.25`, `firstSeamChipFlat 0.55`, `firstSeamChipTilt 20`, `firstSeamChipEdge 0.04`, `firstSeamChipSpin 45`, `slashCrescentTurn 8`, `slashBowSoft 0.03`, `slashLeadReach 0.06`, `slashTailDraw 0.04`, `slashBowGlint 0.02`, `slashBowStage 0.15`. Chip: Block shape in `if count < needHits then` branch, Ball restored after branch for hit-two weak spot; wider X 1.25, flat Z 0.55, tilt 20 deg, edge 4% toward 255,244,226 before dark hint, tween spin 45 deg; size pop, alpha, cap 0.55 s and dark hint 5% unchanged. Crescent: segment turn 8 deg * cos(pi*t) after bow/belly, lead reach +0.06 radial, tail draw -0.04 radial, bow soft 3% back toward safeColour, bow glint 0.02 alpha, stage 2/3 bowWhite +15% capped 0.2. Pass 67 ready print added after pass 60-66 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass67_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin; `HEAD` was `8975ec38c` (already up to date, no new origin commits at start).
- **Checks (TEST ONLY):** failing-first 12 pass 67 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; base + 12 `Ran 15 tests OK`; focused pickaxe suite `Ran 1701 tests OK (skipped=211)`; focused pickaxe first caught 6 old weakSpot pins because the chip size line reintroduced `part.Size = Vector3.new`; fixed by `local chipFlake = Vector3.new(...)` then `part.Size = chipFlake`, all pass; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 67` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass67/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass67/`, force-added past `.gitignore`):** `frames/r01-chip-block-shape/frame.svg` .. `frames/r12-bow-stage/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass67.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** pass 66 watch items hold: chip reads as flake not stray dot, clears before hit 2 (0.23 s default, 0.55 s worst), crescent curved from side via tangent turn, warm centre soft (3%+4%-3% plus stage +15% capped), chip dark hint 5% on obsidian/uranium only. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: chip flake vs bloom hit-two shape; twist reads struck not square; crescent smooth side/front and reach does not break arc; glint/stage boost subtle.
- **Queued work written into this handoff:** (1) guardian push for pass 67 files `PickaxeJuice` 37081, `PickaxeJuiceClient` 152248 (and earlier pass 61-66 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 67 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-66; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 67 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 68 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 67 closed on the repo side after v794-base carry base check: first-hit chip reads as tilted spinning block flake (ball restored for weak spot), crescent turns with bow slope, lead reaches, tail draws, centre soft and subtle; pass 66 watch items still hold; proof frame per change and look check (TEST ONLY)

- **Pass 67 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (37081 B) and `PickaxeJuiceClient.luau` (152248 B): first-hit chip Block flake 1.25 wide, 0.55 flat, tilt 20 deg, 4% warm edge, 45 deg spin on fade (Ball restored for hit-two weak spot; cap 0.55 s and dark hint 5% kept); crescent turn 8 deg * cos(pi*t), lead reach 0.06, tail draw 0.04, bow soft 3%, bow glint 0.02, stage 2/3 bowWhite +15% capped. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass67_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1701 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 67` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass67/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: flake vs bloom shape, twist reads struck not square, crescent smooth side/front and reach does not break arc, glint/stage boost subtle, chip dark hint subtle. Pass 64-66 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 67 closed on the repo side after v794-base carry base check: first-hit chip reads as tilted spinning block flake (ball restored for weak spot), crescent turns with bow slope, lead reaches, tail draws, centre soft and subtle; pass 66 watch items still hold; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass67_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 67 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau` (37081 B), `PickaxeJuiceClient.luau` (152248 B) (`PickaxeCarry` unchanged, 131702 B): chip Block shape flake (wide 1.25, flat 0.55, tilt 20, warm edge 4%, spin 45), Ball restored after branch for hit-two weak spot; cap 0.55 s and 5% dark hint kept. Crescent: turn 8 deg * cos(pi*t), lead reach 0.06, tail draw 0.04, bow soft 3%, bow glint 0.02, stage 2/3 bowWhite +15% capped 0.2. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 67 tests failed (12/12) before the patch; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1701 tests OK (skipped=211)` after fixing 6 old weakSpot pins with `chipFlake`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 67` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass67/frames/r01-chip-block-shape/frame.svg` .. `frames/r12-bow-stage/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: flake reads struck not square, hit-two weak spot round again, crescent smooth from side/front and reach does not break arc, glint and stage boost subtle, chip dark hint subtle; pass 66 watch items still hold.
- **Queued work:** guardian push for `PickaxeJuice` 37081 and `PickaxeJuiceClient` 152248 (and earlier pass 61-66 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 67 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 68 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 07:41 CST:** pickaxe feel pass **67** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): first-hit chip reads as tilted spinning block flake (wide 1.25, flat 0.55, tilt 20, warm edge 4%, spin 45; Ball restored for hit-two weak spot; cap 0.55 s and dark hint 5% kept); crescent turn 8 deg * cos(pi*t), lead reach 0.06, tail draw 0.04, bow soft 3%, bow glint 0.02, stage 2/3 bowWhite +15% capped; pass 66 watch items still hold; 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1701 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 67` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass67/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 67 closed on the repo side (`" + FIX + "`); pass 67 makes the first-hit chip a tilted spinning block flake (Ball restored for weak spot) and turns the slash crescent with its bow slope plus lead reach, tail draw, soft centre and subtle glint/stage boost; pass 66 watch items still hold (chip not a stray dot, clears before hit 2, crescent not side-warped, subtle centre, 5% dark hint); proof frames + per-frame notes under `captures/pickaxe-feel-pass67/`; pass 61-67 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 67 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 68 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 66 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
