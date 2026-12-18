"""Update pickaxe feel pass 65 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "a5d418652"
STAMP = "2026-12-19 07:29 CST (Saturday)"
BOARD_STAMP = "2026-12-19 07:29"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 64 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 65 feel and look pass (18 Dec 2026)

Pass 65 checks and tunes the three pass 64 watch items on top of passes 54-64: the calmed
tier hints on obsidian and uranium, the shorter break holds after the fast-swing caps, and
the capped weak spot life before a fast uranium swing. It also ties the hit cues to the held
tier. Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` unchanged from merged main). Keeps the
known-good base hold, v794-base carry build and arm-follow fix, R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no movement changes. TEST ONLY, 0 Studio Play frames, no
save, no publish. Fix commit `a5d418652`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass65_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  six `baseline/pickaxe-v794` script hashes unchanged and `PickaxeCarry` still absent from v794
  as its README says; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau`
  unchanged (`153f021c...`, 18367 bytes, BETA=map); arm-follow fix `2d14acdb3` intact; hold
  constants and 20-frame/contact-7/three-swing clip unchanged; BETA and map copies of the three
  pickaxe feel files byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 65 base -> `Ran 65 tests`, `OK`.

### Dark tier hint restore on obsidian and uranium (PickaxeJuiceClient.luau)

Pass 64 calmed the ~14% tier mixes and could leave dark-tier cues close to plain white or grey.
Pass 65 adds a small tier glow mix back only for the two dark flat Slate tiers, after the
pass 64 calm mixes, so the hint still reads there and the other six tiers keep the pass 64 look.

- `isDarkTier()` helper: returns true only when `profileNow().key` is `"obsidian"` or
  `"uranium"`; placed after `profileNow()` and shared by the three dark hint restores.
- `weakSpotDarkHint = 0.06`: after `weakSpotTierCalm`, dark tiers mix `spotColour` 6% toward
  `profileNow().glow`, so obsidian reads faintly violet and uranium faintly pearly, not flat
  white or grey.
- `breakShadeDarkHint = 0.05`: after `breakShadeTierCalm` and before `oreBreakShadeWarm`, dark
  tiers mix `shadeColour` 5% toward tier glow; the shade stays a dark shadow with a hint.
- `breakDustDarkHint = 0.03`: after the ore/seam dust calm branches, dark tiers mix
  `dustColour` 3% toward tier glow; break dust stays mostly rock dust with a small hint.

### Short holds still read as beats (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `breakShadeBeat = 0.02`: after the pass 64 `breakShadeHoldMax` cap, break shade hold lifts
  to at least `min(0.02, seconds * 0.25)` (about 0.02 s; about 1.2 frames at 60 fps). Total
  with height, width and 0.05 pad is about 0.27 s, under the fastest 0.703 s swing gap.
- `breakDustBeat = 0.03`: after the pass 64 `breakDustHoldMax` cap, break dust hold lifts to
  at least `min(0.03, seconds * 0.1)` (about 0.03 s; about 1.8 frames at 60 fps). Total with
  fade and 0.05 pad is about 0.50 s, under the fastest 0.703 s gap.

### Weak spot clears before a fast uranium swing (PickaxeJuiceClient.luau)

- `weakSpotGapMargin = 0.03`: after the pass 64 `weakSpotMaxLife` cap, `holdDelay` also caps
  to `max(0, spotMaxLife - seconds - gapMargin)`. With defaults, hold is about 0.04 s and total
  life with the 0.05 cleanup pad is 0.64 s, leaving 0.063 s clearance before the fastest
  0.703 s swing gap (up from 0.033 s).
- `weakSpotBeatMin = 0.03`: after the gap margin, `holdDelay` lifts to at least
  `min(0.03, max(0, spotMaxLife - seconds - gapMargin))`, so the spot keeps a short beat and
  never pushes past the safe gap cap.

### Hit cues carry a small tier hint together (PickaxeJuiceClient.luau)

- `impactStarTierTint = 0.04`: after the star white core, each bar mixes 4% toward tier glow.
- `impactRingTierTint = 0.04`: after the ring white mix, the ring mixes 4% toward tier glow.
- `impactCrackTierTint = 0.03`: after the ore warm branch, the crack mixes 3% toward tier glow
  so ore gold stays dominant.
- `impactDustTierTint = 0.03`: after `impactDustCalm`, plain impact dust mixes 3% toward tier
  glow so it matches the other hit cues while staying mostly rock dust.

New print: `[Juice] feel pass 65 ready: dark tier hint restored on obsidian and uranium, short
hold beats read, weak spot clears before fast swing, star ring crack and impact dust carry tier
hint`. Shapes, hold order, pools, cleanup pads and gameplay data are unchanged.

### Captures and look check (`captures/pickaxe-feel-pass65/`)

- One proof frame per change: `frames/r01-dark-tier-guard/` .. `frames/r12-impact-dust-tier/`,
  each with `frame.svg` and `note.md` (what to look for plus looks right or off); `NOTES.md`
  lists all 12. `look-check.svg` and `LOOK-CHECK.md` check each change against
  `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64 watch items.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian and
  uranium use `flat = true` and remove cloned `SurfaceAppearance`; CC0 mesh thin from the edge
  (0.285 studs fitted).
- New watch items: the dark tier hint restore must read as a hint and not bring back the pass 64
  purple/grey cast; the 0.02 s shade beat, 0.03 s dust beat and 0.04 s weak spot hold must read
  as beats and not feel frozen; fast uranium swings must always clear the prior weak spot; the
  star, ring, crack and impact dust tier hints must stay subtle and ore gold must stay dominant.
  Frames are source-based SVG mockups, not live Studio Play screenshots; live look is owed on
  TahaLaptop. BETA map mine, seams, mine lighting, mine mouth and seam colours not touched.

### Tests run for pass 65 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 65 tests before the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass65_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass65_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1651 tests`, `OK (skipped=211)`.
- Pre-feel movement tests with the pass 65 base: `Ran 65 tests`, `OK`.
- `cmp` shows three BETA/map pairs byte-identical; 13 `pickaxe feel pass 65` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass65/`. Luau binary was not on this VM, so no analyzer run.

### Play check for pass 65 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock and hit a seam twice: check the weak spot shows
   a faint tier hint (violet on obsidian, pearly on uranium) and is not plain white or grey;
   check wood, gold and crystal picks keep the calmer pass 64 look.
2. Break a seam on obsidian and uranium: check the break shade stays a dark shadow with a hint,
   and break dust stays mostly rock dust with a hint, not a return of the pass 64 cast.
3. Break a seam on a fast hit: check the shade holds about 0.02 s and the dust holds about
   0.03 s as short beats, then clears before the next fast swing; nothing feels frozen.
4. Repeat fast uranium swings: check the weak spot clears with a clear gap (about 0.063 s
   before the next hit) and never overlaps the next hit.
5. Check star, ring, crack and plain impact dust on obsidian and uranium show a small tier hint,
   and ore hits still read warm gold first.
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
## Pass 65 fit notes (19 Dec 2026)

- **Dark-tier hint restore on obsidian and uranium.** Pass 64 calm mixes reduced effective tier
  hints to roughly 12-13% and could leave dark flat Slate cues near plain white or grey. Pass 65
  gates a small tier glow restore to `profileNow().key == "obsidian"` or `"uranium"` with
  `isDarkTier()`: weak spot 6% after tier calm, break shade 5% after shade calm and before ore
  warm, break dust 3% after ore/seam calm. Other tiers keep the pass 64 look. This is the same
  idea as pass 63 (boost the hint on dark flat Slate) but balanced after the pass 64 calm and
  limited to two tiers so it does not reintroduce purple/grey cast on other tiers.
- **Short hold beat floors.** Pass 64 caps brought break shade hold to 0.004 s and break dust
  hold to 0.021 s, under about 1.3 frames at 60 fps. Pass 65 adds beat floors after the caps:
  `breakShadeBeat = 0.02` s (cap room `seconds * 0.25`) and `breakDustBeat = 0.03` s (cap room
  `seconds * 0.1`). Totals with pad are 0.27 s and 0.50 s, still well inside the fastest
  0.703 s swing gap (`PickaxeLadder` uranium). The cue reads as a short beat without sticking.
- **Weak spot clearance and beat.** `weakSpotGapMargin = 0.03` s trims the 0.62 s life cap so
  total life with pad is 0.64 s, leaving 0.063 s before the fastest 0.703 s swing. Hold is
  0.04 s. `weakSpotBeatMin = 0.03` s keeps a minimum hold inside the same cap room, so a tight
  life config cannot zero the hold or break the gap.
- **Hit cues share a small tier hint.** Star 4%, ring 4%, crack 3% after ore warm, plain impact
  dust 3% after dust calm. Each runs after its white/core/ore cue so white and ore gold stay
  primary; the tier hint only ties the hit set together on dark tiers.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0 edge
  need model/texture or tier-look work in their own lanes. No new claim or URL is added; pass 65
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
("pickaxe feel pass 65 base", "0",
 "Fault: feel passes 54-64 added without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass65_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 65", "1",
 "Fault: pass 64 needed one shared way to tell whether the held tier is a dark flat Slate tier. Fix: PickaxeJuiceClient adds isDarkTier() after profileNow(), true only for key obsidian or uranium; proof frame frames/r01-dark-tier-guard/frame.svg; focused test test_pickaxe_feel_pass65_round01.py failed first then passed."),
("pickaxe feel pass 65", "2",
 "Fault: the calmed weak spot tier hint could read plain white or grey on obsidian and uranium. Fix: PickaxeJuice adds weakSpotDarkHint 0.06; weakSpot adds a 6% tier glow mix after weakSpotTierCalm only when isDarkTier() is true; proof frame frames/r02-weak-spot-dark-hint/frame.svg; focused test test_pickaxe_feel_pass65_round02.py failed first then passed."),
("pickaxe feel pass 65", "3",
 "Fault: the calmed break shade tier hint could be too faint on obsidian and uranium. Fix: PickaxeJuice adds breakShadeDarkHint 0.05; breakShade adds a 5% tier glow mix after breakShadeTierCalm and before oreBreakShadeWarm only when isDarkTier() is true; proof frame frames/r03-break-shade-dark-hint/frame.svg; focused test test_pickaxe_feel_pass65_round03.py failed first then passed."),
("pickaxe feel pass 65", "4",
 "Fault: the calmed break dust tier hint could be too faint on obsidian and uranium. Fix: PickaxeJuice adds breakDustDarkHint 0.03; breakDust adds a 3% tier glow mix after the ore/seam calm branches only when isDarkTier() is true; proof frame frames/r04-break-dust-dark-hint/frame.svg; focused test test_pickaxe_feel_pass65_round04.py failed first then passed."),
("pickaxe feel pass 65", "5",
 "Fault: the 0.004 s capped break shade hold was under one frame and could stop reading as a beat. Fix: PickaxeJuice adds breakShadeBeat 0.02; breakShade lifts holdDelay to math.max(holdDelay, math.min(shadeBeat, seconds * 0.25)) after the cap; total with pad 0.27 s, under 0.703 s; proof frame frames/r05-break-shade-beat/frame.svg; focused test test_pickaxe_feel_pass65_round05.py failed first then passed."),
("pickaxe feel pass 65", "6",
 "Fault: the 0.021 s capped break dust hold was short of a clear beat. Fix: PickaxeJuice adds breakDustBeat 0.03; breakDust lifts holdDelay to math.max(holdDelay, math.min(dustBeat, seconds * 0.1)) after the cap; total with pad 0.50 s, under 0.703 s; proof frame frames/r06-break-dust-beat/frame.svg; focused test test_pickaxe_feel_pass65_round06.py failed first then passed."),
("pickaxe feel pass 65", "7",
 "Fault: capped weak spot total life 0.67 s left only 0.033 s before the fastest 0.703 s swing and could still be near a fast uranium hit. Fix: PickaxeJuice adds weakSpotGapMargin 0.03; weakSpot also caps holdDelay to math.max(0, spotMaxLife - seconds - gapMargin); hold 0.04 s, total with pad 0.64 s, clearance 0.063 s; proof frame frames/r07-weak-spot-gap-margin/frame.svg; focused test test_pickaxe_feel_pass65_round07.py failed first then passed."),
("pickaxe feel pass 65", "8",
 "Fault: tight weak spot life caps could remove the hold beat entirely. Fix: PickaxeJuice adds weakSpotBeatMin 0.03; weakSpot lifts holdDelay to math.max(holdDelay, math.min(spotBeat, math.max(0, spotMaxLife - seconds - gapMargin))) so the beat stays and never passes the gap cap; proof frame frames/r08-weak-spot-beat/frame.svg; focused test test_pickaxe_feel_pass65_round08.py failed first then passed."),
("pickaxe feel pass 65", "9",
 "Fault: impact star kept a white core but no held tier hint on dark tiers. Fix: PickaxeJuice adds impactStarTierTint 0.04; impactStar mixes each bar 4% toward profileNow().glow after the starCore white mix; proof frame frames/r09-impact-star-tier/frame.svg; focused test test_pickaxe_feel_pass65_round09.py failed first then passed."),
("pickaxe feel pass 65", "10",
 "Fault: impact ring kept a white mix but no held tier hint on dark tiers. Fix: PickaxeJuice adds impactRingTierTint 0.04; impactRing mixes ringColour 4% toward profileNow().glow after ringWhite; proof frame frames/r10-impact-ring-tier/frame.svg; focused test test_pickaxe_feel_pass65_round10.py failed first then passed."),
("pickaxe feel pass 65", "11",
 "Fault: impact crack kept white and ore warm but no held tier hint on dark tiers. Fix: PickaxeJuice adds impactCrackTierTint 0.03; impactCrack mixes crackColour 3% toward profileNow().glow after the ore warm branch and before break scale; proof frame frames/r11-impact-crack-tier/frame.svg; focused test test_pickaxe_feel_pass65_round11.py failed first then passed."),
("pickaxe feel pass 65", "12",
 "Fault: plain impact dust had no held tier hint to match the other hit cues. Fix: PickaxeJuice adds impactDustTierTint 0.03; impactDust mixes safeColour 3% toward profileNow().glow after dustCalm before the puff loop; adds the pass 65 ready print; proof frame frames/r12-impact-dust-tier/frame.svg; focused test test_pickaxe_feel_pass65_round12.py failed first then passed."),
]
clean_rows = [f"| {a} | {rn} | {txt} | {FIX} | TEST ONLY |" for a, rn, txt in rows]
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 65 closed on the repo side after v794-base carry base check: dark tier hint restored on obsidian/uranium, short hold beat floors, weak spot clearance and beat floor, star ring crack and impact dust tier hint; proof frame per change and look check (TEST ONLY)

- **Pass 65 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (36221 B, sha256 `7709bf1a4041594e`) and `PickaxeJuiceClient.luau` (142338 B, `55887ccf75fc9763`); `PickaxeCarry.luau` unchanged (130704 B). New config: `weakSpotDarkHint 0.06`, `breakShadeDarkHint 0.05`, `breakDustDarkHint 0.03`, `breakShadeBeat 0.02`, `breakDustBeat 0.03`, `weakSpotGapMargin 0.03`, `weakSpotBeatMin 0.03`, `impactStarTierTint 0.04`, `impactRingTierTint 0.04`, `impactCrackTierTint 0.03`, `impactDustTierTint 0.03`; new `isDarkTier()` helper after `profileNow()`, true only for obsidian and uranium. Dark tier restore runs after pass 64 calm mixes so hints read on obsidian/uranium and other tiers keep pass 64 look. Beat floors raise capped holds: shade 0.02 s (total with pad 0.27 s), dust 0.03 s (total 0.50 s). Weak spot: gap margin 0.03 s trims hold to 0.04 s, total 0.64 s with pad, 0.063 s before fastest 0.703 s swing; beat floor 0.03 s keeps hold inside the cap. Star 4%, ring 4%, crack 3% (after ore warm), plain impact dust 3% (after dust calm). Pass 65 ready print added after pass 60-64 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass65_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin; `HEAD` was `2e47bdb1a` (origin moved past stated `043ea9909`); merged clean, no pickaxe source conflict.
- **Checks (TEST ONLY):** failing-first 12 pass 65 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; base + 12 `Ran 15 tests OK`; focused pickaxe suite `Ran 1651 tests OK (skipped=211)`; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 65` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass65/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass65/`, force-added past `.gitignore`):** `frames/r01-dark-tier-guard/frame.svg` .. `frames/r12-impact-dust-tier/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass65.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** pass 64 watch items tuned: dark tier hint read restore (weak spot 6%, shade 5%, dust 3% only on obsidian/uranium), hold beat floors (shade 0.02 s, dust 0.03 s), weak spot gap 0.063 s before fastest swing plus beat floor, tier hint on star/ring/crack/impact dust. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: hint restore must stay a hint; short beats must read, not freeze; fast uranium swing must always clear prior weak spot; hit cue tier hints subtle with ore gold first.
- **Queued work written into this handoff:** (1) guardian push for pass 65 files `PickaxeJuice` 36221, `PickaxeJuiceClient` 142338 (and earlier pass 61-64 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 65 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-64; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 65 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 66 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 65 closed on the repo side after v794-base carry base check: dark tier hint restored on obsidian/uranium, short hold beat floors, weak spot clearance and beat floor, star ring crack and impact dust tier hint; proof frame per change and look check (TEST ONLY)

- **Pass 65 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (36221 B) and `PickaxeJuiceClient.luau` (142338 B): `isDarkTier()` gates dark-tier hint restore on obsidian/uranium only (weak spot 6%, break shade 5%, break dust 3% after pass 64 calm); beat floors after the caps (shade 0.02 s, dust 0.03 s); weak spot gap margin 0.03 s (total 0.64 s with pad, clearance 0.063 s before fastest 0.703 s swing) plus beat floor 0.03 s; star 4%, ring 4%, crack 3%, plain impact dust 3% tier hint after their white/ore cues. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass65_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1651 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 65` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass65/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: dark tier hint restore stays a hint, short beats read and do not feel frozen, fast uranium swing clears prior weak spot, hit cue tier hints stay subtle with ore gold first. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 65 closed on the repo side after v794-base carry base check: dark tier hint restored on obsidian/uranium, short hold beat floors, weak spot clearance and beat floor, star ring crack and impact dust tier hint; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass65_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 65 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau` (36221 B), `PickaxeJuiceClient.luau` (142338 B) (`PickaxeCarry` unchanged): `isDarkTier()` after `profileNow()` gates dark-tier hint restore on obsidian/uranium only; weak spot +6% glow, break shade +5% glow, break dust +3% glow after pass 64 calm; beat floors `breakShadeBeat 0.02` s (total 0.27 s with pad) and `breakDustBeat 0.03` s (total 0.50 s) after caps; `weakSpotGapMargin 0.03` s trims hold to 0.04 s, total 0.64 s with pad, 0.063 s before fastest 0.703 s swing; `weakSpotBeatMin 0.03` s protects hold inside cap; star 4%, ring 4%, crack 3% after ore warm, plain impact dust 3% after dust calm. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 65 tests failed (12/12) before the patch; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1651 tests OK (skipped=211)`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 65` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass65/frames/r01-dark-tier-guard/frame.svg` .. `frames/r12-impact-dust-tier/frame.svg` (one per change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: hint restore stays a hint, short beats (~0.02 s shade, ~0.03 s dust, ~0.04 s weak spot) read and do not freeze, fast uranium swing clears prior weak spot, hit cue tier hints subtle with ore gold first.
- **Queued work:** guardian push for `PickaxeJuice` 36221 and `PickaxeJuiceClient` 142338 (and earlier pass 61-64 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 65 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 66 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-19 07:29 CST:** pickaxe feel pass **65** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): `isDarkTier()` restores a small tier hint on obsidian/uranium only (weak spot 6%, break shade 5%, break dust 3% after pass 64 calm); beat floors for capped holds (shade 0.02 s, dust 0.03 s); weak spot gap margin 0.03 s (total 0.64 s with pad, 0.063 s before fastest 0.703 s swing) and beat floor 0.03 s; star 4%, ring 4%, crack 3%, plain impact dust 3% tier hint; 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1651 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 65` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass65/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 65 closed on the repo side (`" + FIX + "`); pass 65 tunes pass 64 watch items: dark tier hint restore on obsidian/uranium only (weak spot 6%, break shade 5%, break dust 3%), short hold beat floors (shade 0.02 s, dust 0.03 s), weak spot gap margin 0.03 s (total 0.64 s, clearance 0.063 s before fastest swing) plus beat floor 0.03 s, small tier hint on star/ring/crack/impact dust; proof frames + per-frame notes under `captures/pickaxe-feel-pass65/`; pass 61-65 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 65 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 66 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 64 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
