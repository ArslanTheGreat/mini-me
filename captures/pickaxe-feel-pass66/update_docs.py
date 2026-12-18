"""Update pickaxe feel pass 66 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "5d2529685"
STAMP = "2026-12-19 07:35 CST (Saturday)"
BOARD_STAMP = "2026-12-19 07:35"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 65 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 66 feel and look pass (19 Dec 2026)

Pass 66 picks two visible feel wins on top of passes 54-65: the first hit on a seam now reads
stronger with a small warm chip, and the swing slash arc now bows into a curved crescent with a
lit centre. It also keeps the pass 64-65 watch items: subtle tier hints, readable short beats
and the weak spot clearing before a fast uranium swing. Changes are in byte-identical BETA and
map copies of `PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged
from merged main). Keeps the known-good base hold, v794-base carry build and arm-follow fix, R6
only, joint `C0` only, no `Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish. Fix commit `5d2529685`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass66_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 66 base -> `Ran 65 tests`, `OK`.

### First seam hit reads stronger (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Before pass 66, the `weakSpot` branch `if count < needHits then` hid the pooled part on hit
one, so the first hit on a seam had no seam cue of its own. Pass 66 shows a small warm chip on
that first seam hit and still starts the weak spot on hit two (`weakSpotHits = 2`).

- `firstSeamChipSeconds = 0.18`, `firstSeamChipSize = 0.19`: the first-hit chip is smaller
  than the weak spot (0.34) and fades over 0.18 s; total with pad 0.23 s, far under the fastest
  0.703 s swing gap, so it clears before a fast second hit.
- `firstSeamChipTint = 0.12`: chip colour mixes 12% toward the hit colour when it is a Color3.
- `firstSeamChipWhite = 0.30`: chip mixes 30% toward white so it reads on dark rock.
- `firstSeamChipDarkHint = 0.05`: on obsidian and uranium only (`isDarkTier()`), chip mixes 5%
  toward the tier glow after the white core. Other six tiers get no tier mix; the hint stays a
  hint and stays smaller than the weak spot.
- `firstSeamChipGrow = 1.55`: chip pops to 1.55x size while it fades, so it reads as a struck
  flake, not a static dot.
- `firstSeamChipLift = 0.06`: chip sits 0.06 studs above the hit point so it clears the seam face.
- `firstSeamChipAlpha = 0.06`: chip starts close to opaque, then fades to 1.
- `firstSeamChipPad = 0.05`, `firstSeamChipMaxLife = 0.55`: `chipSeconds = min(firstSeconds,
  max(0.04, chipMaxLife - chipPad))`; cleanup delays by `chipSeconds + chipPad`, cancels the
  tween and parks the part. Worst-case total 0.55 s leaves 0.153 s before the 0.703 s gap.
  The pooled weak spot part, token and count are reused, so no new pool or part is added.

### Swing arc reads as a curved crescent (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCrescentBow = 0.05`: after the arc CFrame is placed, each segment moves toward the
  camera by `sin(pi * t) * 0.05`, so the middle bows and the crescent reads curved, not flat.
  Ends stay on the original CFrame.
- `slashCrescentBelly = 0.06`: mid-arc Z depth grows by `1 + sin(pi * t) * 0.06`, so the bowed
  middle reads fuller without changing length, thickness or tip shape.
- `slashBowWhite = 0.03`: after the core white, the bowed centre mixes 3% toward warm white
  `255,248,232` (`bendBand`), so it catches a little light.
- `slashBowHeat = 0.04`: after the bow white, the bowed centre mixes 4% toward the hot hit
  colour, so the curved middle reads warm and lit. Slash seconds, span, stage tilts, tint and
  stagger are unchanged; no Trail, Aura or Attachment added.

New print: `[Juice] feel pass 66 ready: first seam hit chip reads stronger, slash crescent bows
and catches warm light at its centre`. Pass 64-65 watch items still hold: hints stay subtle,
beats stay 0.02 s shade / 0.03 s dust / 0.04 s weak spot hold, weak spot still clears 0.063 s
before the fastest uranium swing, and the chip clears before hit two.

### Captures and look check (`captures/pickaxe-feel-pass66/`)

- One proof frame per change: `frames/r01-first-seam-chip/` .. `frames/r12-slash-bow-heat/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64-65 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the first-hit chip must read as a stronger hit one and not as a second weak
  spot or stray dot; the chip must clear before a fast second hit; the bowed crescent must read
  curved and not warped from the side; the warm centre light must stay subtle on all stages and
  tiers; the chip dark hint must stay a hint on obsidian and uranium. Frames are source-based
  SVG mockups, not live Studio Play screenshots; live look is owed on TahaLaptop. BETA map
  mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 66 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 66 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass66_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass66_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1686 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 66 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 66` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass66/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 66 by eye (owed on TahaLaptop)

1. Hit a seam once, then again: check hit one shows a small warm chip with a short fade, and
   hit two shows the bigger tiered weak spot. The chip must not look like a second weak spot or
   a stray dot.
2. Mine fast on uranium: check hit one's chip is gone before hit two lands, and the weak spot
   still clears before the next fast swing (pass 64-65 watch).
3. Swing at a seam and check the slash arc bows in the middle toward the camera, reads as a
   curved crescent and not a flat bar, and the warm centre light stays subtle on stages 1-3.
4. Use obsidian and uranium picks: check the chip's 5% dark tier hint reads on dark rock and
   stays a hint; other six tiers stay warm with no tier mix.
5. Re-check pass 64-65 watch items: weak spot, break shade and break dust hints stay subtle;
   shade beat 0.02 s, dust beat 0.03 s and weak spot hold 0.04 s still read; no frozen feel.
6. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
   thin CC0 edge.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
print("PICKAXE-FEEL.md updated")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
research = Path("docs/PICKAXE-FEEL-RESEARCH.md")
r = research.read_text(encoding="utf-8")
if not r.endswith("\n"):
    r += "\n"
r += """
## Pass 66 fit notes (19 Dec 2026)

- **First hit on a seam was silent.** The pass 60 weak spot starts on hit two (`weakSpotHits =
  2`), so hit one had no seam cue of its own beyond the shared hit set. Pass 66 uses the same
  `if count < needHits then` branch to show a small warm chip on hit one: 0.19 size against the
  0.34 weak spot, 0.18 s fade, 12% hit colour, 30% white core, 5% dark tier hint on obsidian and
  uranium, 1.55x pop, 0.06 lift, 0.06 start transparency. Weak spot count, hits and movement
  stay unchanged, so the two hits read as a build: small chip then bigger tiered spot.
- **Chip fits the fastest swing gap.** `firstSeamChipPad = 0.05` and `firstSeamChipMaxLife =
  0.55` cap `chipSeconds = min(firstSeconds, max(0.04, chipMaxLife - chipPad))`; cleanup delays
  by `chipSeconds + chipPad`. Default total is 0.23 s, worst case 0.55 s, leaving 0.153 s before
  the fastest 0.703 s swing gap (`PickaxeLadder` uranium). The pooled weak spot part and token
  are reused; cleanup cancels the tween and parks the part.
- **Swing arc reads as a curved crescent.** `slashCrescentBow = 0.05` bows mid-arc segments
  toward the camera by `sin(pi * t)`, `slashCrescentBelly = 0.06` deepens mid-arc Z depth by 6%,
  and `slashBowWhite = 0.03` plus `slashBowHeat = 0.04` light and warm the bowed centre after
  the existing white and hot mixes. Ends, span, seconds, stage tilts and stagger stay as before;
  no Trail, Aura, Attachment or new part.
- **Pass 64-65 watch items still hold.** Dark tier hints stay subtle because only the chip adds
  a new 5% dark mix; beats stay 0.02 s shade, 0.03 s dust, 0.04 s weak spot hold; weak spot
  clears 0.063 s before the fastest swing; tier hint restore on weak spot, shade and break dust
  is untouched.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 66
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
("pickaxe feel pass 66 base", "0",
 "Fault: feel passes 54-65 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass66_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 66", "1",
 "Fault: the first hit on a seam had no seam cue because weakSpot hid the pooled part when count < needHits. Fix: PickaxeJuice adds firstSeamChipSeconds 0.18 and firstSeamChipSize 0.19; weakSpot count < needHits branch shows a small warm chip with tween fade and cleanup instead of hiding; weak spot still starts on hit 2; proof frame frames/r01-first-seam-chip/frame.svg; focused test test_pickaxe_feel_pass66_round01.py failed first then passed."),
("pickaxe feel pass 66", "2",
 "Fault: the first-hit chip could look flat without the hit colour. Fix: PickaxeJuice adds firstSeamChipTint 0.12; weakSpot chip mixes 12% toward colour when colour is a Color3 before the white core; proof frame frames/r02-chip-hit-tint/frame.svg; focused test test_pickaxe_feel_pass66_round02.py failed first then passed."),
("pickaxe feel pass 66", "3",
 "Fault: the first-hit chip could look dim on dark rock. Fix: PickaxeJuice adds firstSeamChipWhite 0.30; weakSpot chip mixes 30% toward white after hit tint; proof frame frames/r03-chip-white-core/frame.svg; focused test test_pickaxe_feel_pass66_round03.py failed first then passed."),
("pickaxe feel pass 66", "4",
 "Fault: a static first-hit chip would read as a dot, not a struck flake. Fix: PickaxeJuice adds firstSeamChipGrow 1.55; weakSpot chip tween grows Size from firstSize to firstSize * chipGrow while fading; proof frame frames/r04-chip-grow/frame.svg; focused test test_pickaxe_feel_pass66_round04.py failed first then passed."),
("pickaxe feel pass 66", "5",
 "Fault: a chip exactly at the hit point could sit inside the seam face. Fix: PickaxeJuice adds firstSeamChipLift 0.06; weakSpot chip CFrame is at + Vector3.new(0, chipLift, 0); proof frame frames/r05-chip-lift/frame.svg; focused test test_pickaxe_feel_pass66_round05.py failed first then passed."),
("pickaxe feel pass 66", "6",
 "Fault: a faint first-hit chip could vanish on dark rock. Fix: PickaxeJuice adds firstSeamChipAlpha 0.06; weakSpot chip sets part.Transparency = chipAlpha at start and fades to 1; proof frame frames/r06-chip-alpha/frame.svg; focused test test_pickaxe_feel_pass66_round06.py failed first then passed."),
("pickaxe feel pass 66", "7",
 "Fault: a long chip seconds value could leave the chip or cleanup running near the next fast hit. Fix: PickaxeJuice adds firstSeamChipPad 0.05 and firstSeamChipMaxLife 0.55; weakSpot caps chipSeconds = min(firstSeconds, max(0.04, chipMaxLife - chipPad)) and delays cleanup by chipSeconds + chipPad (default total 0.23 s, worst case 0.55 s, under fastest 0.703 s gap); cleanup cancels tween and parks part; proof frame frames/r07-chip-gap-cap/frame.svg; focused test test_pickaxe_feel_pass66_round07.py failed first then passed."),
("pickaxe feel pass 66", "8",
 "Fault: the first-hit chip could lose its warm read on obsidian and uranium. Fix: PickaxeJuice adds firstSeamChipDarkHint 0.05; weakSpot chip mixes 5% toward profileNow().glow after white only when isDarkTier() is true; proof frame frames/r08-chip-dark-hint/frame.svg; focused test test_pickaxe_feel_pass66_round08.py failed first then passed."),
("pickaxe feel pass 66", "9",
 "Fault: the slash crescent sat on one flat plane and could read as a flat bar. Fix: PickaxeJuice adds slashCrescentBow 0.05; slash moves each arc segment toward the camera by sin(pi * t) * slashCrescentBow after the arc CFrame placement so the middle bows; proof frame frames/r09-slash-crescent-bow/frame.svg; focused test test_pickaxe_feel_pass66_round09.py failed first then passed."),
("pickaxe feel pass 66", "10",
 "Fault: the bowed slash middle could still look thin and even. Fix: PickaxeJuice adds slashCrescentBelly 0.06; slash scales arc Z depth at mid-arc by 1 + sin(pi * t) * slashCrescentBelly after the bow; proof frame frames/r10-slash-crescent-belly/frame.svg; focused test test_pickaxe_feel_pass66_round10.py failed first then passed."),
("pickaxe feel pass 66", "11",
 "Fault: the bowed slash centre could lack a lit focus. Fix: PickaxeJuice adds slashBowWhite 0.03; slash mixes arc colour 3% toward 255,248,232 by bendBand * bowWhite after core white and before crest glint; proof frame frames/r11-slash-bow-white/frame.svg; focused test test_pickaxe_feel_pass66_round11.py failed first then passed."),
("pickaxe feel pass 66", "12",
 "Fault: the bowed slash centre could read cool white without the hit colour. Fix: PickaxeJuice adds slashBowHeat 0.04; slash mixes arc colour 4% toward hotColour by bendBand * bowHeat after bow white and before crest glint; adds the pass 66 ready print; proof frame frames/r12-slash-bow-heat/frame.svg; focused test test_pickaxe_feel_pass66_round12.py failed first then passed."),
]
clean_rows = [f"| {a} | {rn} | {txt} | {FIX} | TEST ONLY |" for a, rn, txt in rows]
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 66 closed on the repo side after v794-base carry base check: first seam hit shows a small warm chip, slash crescent bows toward camera with a deeper warm lit centre; pass 64-65 watch items still hold; proof frame per change and look check (TEST ONLY)

- **Pass 66 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (36680 B, sha256 `1c9f31c56646112d`) and `PickaxeJuiceClient.luau` (148919 B, `0e3a595817c69143`); `PickaxeCarry.luau` unchanged (131702 B). New config: `firstSeamChipSeconds 0.18`, `firstSeamChipSize 0.19`, `firstSeamChipTint 0.12`, `firstSeamChipWhite 0.30`, `firstSeamChipGrow 1.55`, `firstSeamChipLift 0.06`, `firstSeamChipAlpha 0.06`, `firstSeamChipPad 0.05`, `firstSeamChipMaxLife 0.55`, `firstSeamChipDarkHint 0.05`, `slashCrescentBow 0.05`, `slashCrescentBelly 0.06`, `slashBowWhite 0.03`, `slashBowHeat 0.04`. First seam hit: `weakSpot` `if count < needHits then` branch shows the small warm chip (0.19, 0.18 s fade, 12% hit tint, 30% white core, 5% dark tier hint on obsidian/uranium only, 1.55x pop, 0.06 lift, 0.06 start alpha), capped to `min(firstSeconds, max(0.04, chipMaxLife - chipPad))` with cleanup `chipSeconds + chipPad` (default 0.23 s, worst 0.55 s, 0.153 s before fastest 0.703 s swing); weak spot still starts on hit 2. Swing arc: slash mid-arc bows toward camera 0.05, mid Z depth +6%, bowed centre +3% warm white and +4% hot colour; ends/span/seconds/stage tilts unchanged; no Trail/Aura/Attachment/new part. Pass 66 ready print added after pass 60-65 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass66_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin; `HEAD` was `d8e7604d0` (already up to date, no new origin commits at start).
- **Checks (TEST ONLY):** failing-first 12 pass 66 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; base + 12 `Ran 15 tests OK`; focused pickaxe suite `Ran 1686 tests OK (skipped=211)`; focused pickaxe initially caught 6 old weakSpot pins because the chip block introduced an earlier `part.Size = Vector3.new` line; fixed by `chipDims = Vector3.new(...)` then `part.Size = chipDims`, all pass; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 66` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass66/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass66/`, force-added past `.gitignore`):** `frames/r01-first-seam-chip/frame.svg` .. `frames/r12-slash-bow-heat/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass66.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** pass 64-65 watch items still hold: dark tier hints stay subtle (chip adds only 5% dark glow), hold beats stay 0.02 s shade / 0.03 s dust / 0.04 s weak spot hold, weak spot still clears 0.063 s before fastest swing, chip clears before hit 2. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: chip must read as a stronger hit 1, not a second weak spot or stray dot; bowed crescent must read curved, not warped from the side; warm centre light subtle on all stages/tiers; chip dark hint stays a hint.
- **Queued work written into this handoff:** (1) guardian push for pass 66 files `PickaxeJuice` 36680, `PickaxeJuiceClient` 148919 (and earlier pass 61-65 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 66 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-65; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 66 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 67 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 66 closed on the repo side after v794-base carry base check: first seam hit shows a small warm chip, slash crescent bows toward camera with a deeper warm lit centre; pass 64-65 watch items still hold; proof frame per change and look check (TEST ONLY)

- **Pass 66 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (36680 B) and `PickaxeJuiceClient.luau` (148919 B): first seam hit chip 0.19 size, 0.18 s fade, 12% hit tint, 30% white core, 5% dark tier hint on obsidian/uranium only, 1.55x pop, 0.06 lift, 0.06 start alpha, max life 0.55 s with 0.05 pad (default total 0.23 s, 0.153 s before fastest 0.703 s gap); weak spot still starts on hit 2. Swing arc: `slashCrescentBow 0.05` toward camera, `slashCrescentBelly 0.06` mid depth, `slashBowWhite 0.03`, `slashBowHeat 0.04` at bowed centre. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass66_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1686 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 66` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass66/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: chip reads as stronger hit 1 not second weak spot, chip clears before hit 2, bowed crescent reads curved not warped, warm centre subtle, chip dark hint subtle. Pass 64-65 watch items still hold. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 66 closed on the repo side after v794-base carry base check: first seam hit shows a small warm chip, slash crescent bows toward camera with a deeper warm lit centre; pass 64-65 watch items still hold; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass66_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 66 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau` (36680 B), `PickaxeJuiceClient.luau` (148919 B) (`PickaxeCarry` unchanged, 131702 B): first seam hit chip (0.19 size, 0.18 s fade, 12% hit tint, 30% white core, 5% dark hint on obsidian/uranium only, 1.55x pop, 0.06 lift, 0.06 alpha, cap 0.55 s with 0.05 pad, default total 0.23 s); weak spot still starts on hit 2. Swing arc: crescent bows toward camera 0.05, mid Z depth +6%, bowed centre +3% warm white and +4% hot colour; ends/span/seconds unchanged; no new part. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 66 tests failed (12/12) before the patch; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1686 tests OK (skipped=211)` after fixing 6 old weakSpot pins with `chipDims`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 66` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass66/frames/r01-first-seam-chip/frame.svg` .. `frames/r12-slash-bow-heat/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: chip reads as stronger hit 1 not second weak spot or stray dot, chip clears before hit 2, bowed crescent reads curved not warped from the side, warm centre subtle on all stages/tiers, chip dark hint stays a hint; pass 64-65 watch items still hold.
- **Queued work:** guardian push for `PickaxeJuice` 36680 and `PickaxeJuiceClient` 148919 (and earlier pass 61-65 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 66 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 67 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 07:35 CST:** pickaxe feel pass **66** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): first seam hit shows a small warm chip (0.19 size, 0.18 s fade, 12% hit tint, 30% white core, 5% dark hint on obsidian/uranium only, 1.55x pop, 0.06 lift, 0.06 start alpha, cap 0.55 s with 0.05 pad; weak spot still starts on hit 2); swing arc crescent bows toward camera 0.05, mid Z depth +6%, bowed centre +3% warm white and +4% hot colour; pass 64-65 watch items still hold; 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1686 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 66` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass66/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 66 closed on the repo side (`" + FIX + "`); pass 66 adds a first seam hit chip (smaller than weak spot, clears before hit 2) and a bowed crescent slash with warm lit centre; pass 64-65 watch items still hold (subtle hints, readable beats, weak spot clears 0.063 s before fastest swing); proof frames + per-frame notes under `captures/pickaxe-feel-pass66/`; pass 61-66 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 66 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 67 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 65 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
