"""Update pickaxe feel pass 64 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "795ddc35b"
STAMP = "2026-12-18 17:18 CST (Friday)"
BOARD_STAMP = "2026-12-18 17:18"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 63 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 64 feel and look pass (18 Dec 2026)

Pass 64 adds 12 small feel/look changes on top of passes 54-63. It tunes the three items
flagged for a look at the end of pass 63: the ~14% tier mixes on obsidian (purple) and
uranium (grey), a seam hit right after an ore hit staying neutral, and the break holds not
smearing into a fast next swing. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (`PickaxeCarry.luau` is unchanged from
merged main). It keeps the known-good base hold, the v794-base carry build and the arm-follow
fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, and no movement
changes. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `795ddc35b`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass64_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 64 base -> `Ran 65 tests`, `OK`.

### Tier mixes calmed on obsidian and uranium (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Pass 63 raised the held tier hint to about 14% on the weak spot and break shade. Pass 64 adds
a guarded calm mix after each one so the hints stay faint and do not read too purple on
obsidian or too grey on uranium.

- `weakSpotTierCalm = 0.06`: after the pass 63 edge white, the weak-spot colour mixes 6% toward
  warm off-white `255,244,226` to temper strong tier colours while keeping a light hint.
- `breakShadeTierCalm = 0.08`: after the pass 63 shade tier boost and before the ore gold warm,
  the shade colour mixes 8% toward dark neutral `54,46,38`, so the break shadow stays dark
  grey-brown instead of purple or grey.
- `breakDustTierCalm = 0.04`: break dust mixes 4% back toward base dust `150,138,122` after the
  pass 63 tier tint, so break puffs stay rock-coloured with a small tier hint.

### Ore flag cleaned on hit start and tool swaps (PickaxeJuiceClient.luau)

- New helper `clearOreCue()` sets `state.impactOreHit = false`. `onImpact` calls it at the top,
  before CONFIG/argument validation and the duplicate check, so a seam hit right after an ore
  hit always starts with the flag false even if the previous call exited early. The literal
  end-of-hit clear after `floatNumber` and the `clearLook` clear are kept.
- `bindTool` clears `state.impactOreHit = false` at its start before ToolId checks, and
  `releaseTool` clears it before token bumps, so a tool swap cannot carry a stale ore cue.
- `seamBreakDustCalm = 0.04`: break dust has a seam-only branch when `state.impactOreHit ~= true`
  that mixes 4% back toward base dust `150,138,122`, keeping seam break puffs neutral after an
  ore break. The ore branch is separate.

### Dust calm and fast-swing caps (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `oreBreakDustCalm = 0.03`: ore break dust mixes 3% toward warm dust `188,166,130` after the
  tier calm when `state.impactOreHit == true`, so ore dust stays warm gold but looks like dust,
  not flat paint.
- `impactDustCalm = 0.03`: plain impact dust mixes 3% back toward base dust after the white
  lift, so it stays neutral rock dust on coloured tiers while keeping the ore warm cue.
- `breakShadeHoldMax = 0.02`: caps the pass 63 break shade hold share to 2% (about 0.004 s on
  the 0.20 s collapse); with the 0.05 cleanup pad total is about 0.254 s.
- `breakDustHoldMax = 0.05`: caps the pass 63 break dust hold share to 5% (about 0.021 s on the
  0.42 s fade); with the 0.05 cleanup pad total is about 0.491 s.
- `weakSpotHoldMax = 0.15`: caps the weak spot hold share to 15% (about 0.083 s at 0.55 s life).
- `weakSpotMaxLife = 0.62`: caps the weak spot hold delay to `max(0, spotMaxLife - seconds)`, so
  total life with the 0.05 cleanup pad is 0.67 s, under the fastest 0.703 s swing gap
  (`PickaxeLadder` gap for uranium).

All cues finish inside the fastest 0.703 s swing gap, so the holds do not smear into a fast
next swing. The shapes, colour mixes and hold order stay as in pass 63. New print:
`[Juice] feel pass 64 ready: tier calm mixes, hold caps and weak spot life cap, ore flag cleared
on hit start and tool swap, seam dust calm, ore dust calm`.

### Captures and look check (`captures/pickaxe-feel-pass64/`)

- One proof frame per visible change: `frames/r01-weak-spot-tier-calm/` ..
  `frames/r12-weak-spot-life-cap/`, each with `frame.svg` and `note.md` (what to look for and
  whether it looks right or is off); `NOTES.md` lists all 12. `look-check.svg` and
  `LOOK-CHECK.md` compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit).
- New watch items: confirm the calmed tier mixes still show a hint on obsidian and uranium and
  do not become plain white/grey; confirm a seam hit straight after an ore hit and after a tool
  swap stays neutral; confirm the shorter holds (shade about 0.004 s, dust about 0.021 s) still
  read as beats; confirm the capped weak spot life clears before a fast uranium swing.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 64 fit notes: calm mixes after strong tier tints
so cues do not read purple/grey on obsidian/uranium, one ore-flag clear helper at the top of
each hit plus clears at equip/unequip so a seam hit after ore stays neutral, seam and ore dust
calm mixes, and hold/life caps so break cues and weak spot fit inside the fastest 0.703 s
swing gap. The Forge/Metheria/ParticleFX and rock-break sources are the same ones cited in
passes 54-63; no new claim or URL was added.

### Tests run for pass 64 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 64 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass64_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass64_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1636 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 64 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 64` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass64/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 64 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock: check the weak spot and break shade still
   show a light tier hint but are not strongly purple or grey; check wood, gold and crystal
   still look right.
2. Hit an ore node to a break, then immediately hit a seam. Check the seam impact dust, break
   dust and break shade stay neutral (no leftover gold). Swap pickaxe right after an ore break
   and hit a seam; check the same.
3. On a break, check the dark shade still shows a tiny beat before it sinks and collapses, and
   the break puffs show a small beat before drifting; confirm the shorter holds (about 0.004 s
   shade, 0.021 s dust) read and do not stick into a fast next swing.
4. Hit a seam to show the weak spot, then hit fast: check the weak spot clears before the next
   hit lands (total life capped at 0.62 s plus cleanup).
5. Check ore break dust still reads warm gold but dustier, and plain impact dust stays
   rock-coloured.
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
## Pass 64 fit notes (18 Dec 2026)

- **Calm strong tier tints.** Pass 63 lifted the held tier hint to about 14% on the weak spot
  and break shade. On obsidian (purple glow) and uranium (white glow over flat Slate) that can
  read too purple or too grey. Pass 64 adds small calm mixes after the tint: weak spot 6%
  toward warm off-white, break shade 8% toward dark neutral before the ore gold warm, break
  dust 4% back toward base dust. The hint stays, the cast is softer.
- **Seam hit after an ore hit must start clean.** The ore flag (`state.impactOreHit`) is now
  cleared by a small `clearOreCue()` helper at the top of `onImpact`, before validation and
  duplicate checks, in addition to the end-of-hit clear and the `clearLook` clear. `bindTool`
  and `releaseTool` clear it at tool swaps. Seam break dust also returns 4% toward base dust so
  a seam break after an ore break stays neutral. Plain impact dust returns 3% to base dust and
  ore break dust returns 3% to warm dust so dusts stay dusty, not painted.
- **Fit holds inside the fastest swing gap.** Fastest swing gap is 0.703 s (`PickaxeLadder`
  uranium). Pass 63 holds extended cue life. Pass 64 caps the hold shares: break shade 2%
  (about 0.004 s, total about 0.254 s with pad), break dust 5% (about 0.021 s, total about
  0.491 s with pad), weak spot hold 15% (about 0.083 s), and weak spot total life 0.62 s
  (total 0.67 s with pad). Everything clears before the next fast contact.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0
  edge need model/texture or tier-look work in their own lanes.
- No new claim or URL is added here; pass 64 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass64/` are source-based SVG mockups. Live Play
  look is still owed on TahaLaptop.
"""
research.write_text(r, encoding="utf-8")
print("PICKAXE-FEEL-RESEARCH.md updated")

# ---- docs/PROOF-LEDGER.md
ledger = Path("docs/PROOF-LEDGER.md")
l = ledger.read_text(encoding="utf-8")
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert header in l
rows = [
("pickaxe feel pass 64 base", "0",
 "Fault: feel passes 54-63 added on top of the pickaxe without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass64_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base carry/shoulder hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 64", "1",
 "Fault: the ~14% weak-spot tier mix could read too purple on obsidian or too grey on uranium. Fix: PickaxeJuice adds weakSpotTierCalm 0.06; weakSpot mixes 6% toward Color3.fromRGB(255,244,226) after edgeWhite before part.Size; proof frame frames/r01-weak-spot-tier-calm/frame.svg; focused test test_pickaxe_feel_pass64_round01.py failed first then passed."),
("pickaxe feel pass 64", "2",
 "Fault: the ~14% break-shade tier mix could read too purple or grey on dark tiers. Fix: PickaxeJuice adds breakShadeTierCalm 0.08; breakShade mixes 8% toward Color3.fromRGB(54,46,38) after shadeTierBoost before oreWarm; proof frame frames/r02-break-shade-tier-calm/frame.svg; focused test test_pickaxe_feel_pass64_round02.py failed first then passed."),
("pickaxe feel pass 64", "3",
 "Fault: break dust tier tint could look lavender on obsidian. Fix: PickaxeJuice adds breakDustTierCalm 0.04; breakDust mixes 4% back toward base dust 150,138,122 after tier tint before the puff loop; proof frame frames/r03-break-dust-tier-calm/frame.svg; focused test test_pickaxe_feel_pass64_round03.py failed first then passed."),
("pickaxe feel pass 64", "4",
 "Fault: break shade hold share could make the shade linger into a fast next swing. Fix: PickaxeJuice adds breakShadeHoldMax 0.02; breakShade caps hold with hold = math.min(hold, shadeHoldMax) before recomputing holdDelay (max about 0.004 s, total about 0.254 s with pad); proof frame frames/r04-break-shade-hold-cap/frame.svg; focused test test_pickaxe_feel_pass64_round04.py failed first then passed."),
("pickaxe feel pass 64", "5",
 "Fault: break dust hold share could make puffs linger into a fast next swing. Fix: PickaxeJuice adds breakDustHoldMax 0.05; breakDust caps hold with hold = math.min(hold, dustHoldMax) before recomputing holdDelay (max about 0.021 s, total about 0.491 s with pad); proof frame frames/r05-break-dust-hold-cap/frame.svg; focused test test_pickaxe_feel_pass64_round05.py failed first then passed."),
("pickaxe feel pass 64", "6",
 "Fault: weak spot hold share could crowd the next fast hit. Fix: PickaxeJuice adds weakSpotHoldMax 0.15; weakSpot caps hold with hold = math.min(hold, spotHoldMax) before recomputing holdDelay (max about 0.083 s at 0.55 s life); proof frame frames/r06-weak-spot-hold-cap/frame.svg; focused test test_pickaxe_feel_pass64_round06.py failed first then passed."),
("pickaxe feel pass 64", "7",
 "Fault: a seam hit right after an ore hit could see a stale ore flag if the previous call exited before the end clear. Fix: PickaxeJuiceClient adds clearOreCue() setting state.impactOreHit = false and calls it at the top of onImpact before validation and duplicate checks; end clear after floatNumber kept; proof frame frames/r07-ore-flag-hit-start-clear/frame.svg; focused test test_pickaxe_feel_pass64_round07.py failed first then passed."),
("pickaxe feel pass 64", "8",
 "Fault: a tool swap could carry a stale ore flag across equip or unequip. Fix: PickaxeJuiceClient bindTool and releaseTool set state.impactOreHit = false at their start; clearLook still clears; proof frame frames/r08-ore-flag-tool-swap-clear/frame.svg; focused test test_pickaxe_feel_pass64_round08.py failed first then passed."),
("pickaxe feel pass 64", "9",
 "Fault: seam break dust could keep a warm tint and not look neutral after an ore break. Fix: PickaxeJuice adds seamBreakDustCalm 0.04; breakDust seam-only branch when state.impactOreHit ~= true mixes 4% toward base dust 150,138,122; proof frame frames/r09-seam-break-dust-calm/frame.svg; focused test test_pickaxe_feel_pass64_round09.py failed first then passed."),
("pickaxe feel pass 64", "10",
 "Fault: plain impact dust could look coloured on coloured tiers. Fix: PickaxeJuice adds impactDustCalm 0.03; impactDust mixes safeColour 3% back toward dustColour after the white lift before the puff loop; proof frame frames/r10-impact-dust-calm/frame.svg; focused test test_pickaxe_feel_pass64_round10.py failed first then passed."),
("pickaxe feel pass 64", "11",
 "Fault: ore break dust could saturate to flat gold paint. Fix: PickaxeJuice adds oreBreakDustCalm 0.03; breakDust ore branch mixes 3% toward warm dust 188,166,130 after tier calm before seam calm and the puff loop; proof frame frames/r11-ore-break-dust-calm/frame.svg; focused test test_pickaxe_feel_pass64_round11.py failed first then passed."),
("pickaxe feel pass 64", "12",
 "Fault: weak spot total life could run near the fastest 0.703 s swing gap. Fix: PickaxeJuice adds weakSpotMaxLife 0.62; weakSpot caps holdDelay with math.min(holdDelay, math.max(0, spotMaxLife - seconds)) before the tween (total 0.67 s with pad); adds the pass 64 ready print; proof frame frames/r12-weak-spot-life-cap/frame.svg; focused test test_pickaxe_feel_pass64_round12.py failed first then passed."),
]
clean_rows = [f"| {a} | {rn} | {txt} | {FIX} | TEST ONLY |" for a, rn, txt in rows]
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 64 closed on the repo side after v794-base carry base check: tier mixes calmed on obsidian/uranium, ore flag cleared on hit start and tool swaps, hold and life caps for fast swings, seam/ore dust calm; proof frame per change and look check (TEST ONLY)

- **Pass 64 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35822 B, sha256 `459be3c5d60126c3`) and `PickaxeJuiceClient.luau` (138842 B, `c18c54fdc9c19499`); `PickaxeCarry.luau` unchanged (130704 B, merged main). New config: `weakSpotTierCalm 0.06`, `breakShadeTierCalm 0.08`, `breakDustTierCalm 0.04`, `breakShadeHoldMax 0.02`, `breakDustHoldMax 0.05`, `weakSpotHoldMax 0.15`, `weakSpotMaxLife 0.62`, `seamBreakDustCalm 0.04`, `impactDustCalm 0.03`, `oreBreakDustCalm 0.03`. Tier calm: weak spot 6% toward 255,244,226 after edge white; break shade 8% toward 54,46,38 before ore gold; break dust 4% back toward base dust. Ore flag: new `clearOreCue()` called at top of `onImpact` before validation/dedupe; end clear after `floatNumber` and clearLook kept; bindTool/releaseTool clear at tool boundaries; seam-only break dust mixes 4% back toward base dust. Dust calm: plain impact dust 3% back toward base dust; ore break dust 3% toward warm dust 188,166,130. Fast-swing caps: break shade hold share 2% (about 0.004 s; total about 0.254 s with pad), break dust 5% (about 0.021 s; total about 0.491 s), weak spot hold 15% (about 0.083 s) and weak spot life 0.62 s (total 0.67 s with pad), all inside fastest 0.703 s swing gap. Pass 64 ready print added after kept pass 60-63 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass64_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement file hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; pickaxe position constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin; `HEAD` was `0ad55b4b5` ahead of stated `66878d485`; merged clean, no pickaxe source conflict.
- **Checks (TEST ONLY):** failing-first 12 pass 64 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; base + 12 `Ran 15 tests OK`; focused pickaxe suite `Ran 1636 tests OK (skipped=211)`; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 64` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass64/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass64/`, force-added past `.gitignore`):** `frames/r01-weak-spot-tier-calm/frame.svg` .. `frames/r12-weak-spot-life-cap/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass64.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** pass 63 watch items tuned: tier mixes calmed on obsidian/uranium (weak spot 6% off-white, shade 8% dark neutral, dust 4% base), ore flag cleared at hit start and tool swaps with seam-neutral break dust calm, hold/life caps fit the fastest 0.703 s swing gap. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes the cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: calmed tier hints must still show on obsidian/uranium; shorter holds (~0.004 s shade, ~0.021 s dust) must still read; capped weak spot life must clear before fast uranium swing.
- **Queued work written into this handoff:** (1) guardian push for pass 64 files `PickaxeJuice` 35822, `PickaxeJuiceClient` 138842 (and earlier pass 61-63 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 64 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-63; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 64 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 65 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 64 closed on the repo side after v794-base carry base check: tier mixes calmed on obsidian/uranium, ore flag cleared on hit start and tool swaps, hold and life caps for fast swings, seam/ore dust calm; proof frame per change and look check (TEST ONLY)

- **Pass 64 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35822 B) and `PickaxeJuiceClient.luau` (138842 B): weak-spot tier calm 0.06, break-shade tier calm 0.08, break-dust tier calm 0.04; `clearOreCue()` at top of `onImpact`, clears in `bindTool`/`releaseTool`, seam break dust calm 0.04; impact dust calm 0.03, ore break dust calm 0.03; caps `breakShadeHoldMax 0.02`, `breakDustHoldMax 0.05`, `weakSpotHoldMax 0.15`, `weakSpotMaxLife 0.62` so cues clear inside the fastest 0.703 s swing gap. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass64_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1636 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 64` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass64/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: calmed tier hints still show, shorter holds still read, weak spot life clears before fast uranium swing. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 64 closed on the repo side after v794-base carry base check: tier mixes calmed on obsidian/uranium, ore flag cleared on hit start and tool swaps, hold and life caps for fast swings, seam/ore dust calm; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass64_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 64 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau` (35822 B), `PickaxeJuiceClient.luau` (138842 B) (`PickaxeCarry` unchanged): weak-spot tier calm 0.06, break-shade tier calm 0.08, break-dust tier calm 0.04; `clearOreCue()` at top of `onImpact` before validation/dedupe, plus clears in `bindTool`/`releaseTool`, seam break dust calm 0.04; impact dust calm 0.03, ore break dust calm 0.03; caps `breakShadeHoldMax 0.02`, `breakDustHoldMax 0.05`, `weakSpotHoldMax 0.15`, `weakSpotMaxLife 0.62`; all cues clear inside fastest 0.703 s swing gap. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 64 tests failed (12/12) before the patch; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1636 tests OK (skipped=211)`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 64` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass64/frames/r01-weak-spot-tier-calm/frame.svg` .. `frames/r12-weak-spot-life-cap/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: calmed tier hints still show, shorter holds (~0.004 s shade, ~0.021 s dust) still read, weak spot life clears before fast uranium swing.
- **Queued work:** guardian push for `PickaxeJuice` 35822 and `PickaxeJuiceClient` 138842 (and earlier pass 61-63 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 64 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 65 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-18 17:18 CST:** pickaxe feel pass **64** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): tier mixes calmed on obsidian/uranium (weak spot 0.06 off-white, shade 0.08 dark neutral, dust 0.04 base); `clearOreCue()` at top of `onImpact` plus clears in `bindTool`/`releaseTool`, seam break dust calm 0.04; impact dust calm 0.03 and ore break dust calm 0.03; caps `breakShadeHoldMax 0.02`, `breakDustHoldMax 0.05`, `weakSpotHoldMax 0.15`, `weakSpotMaxLife 0.62` so cues clear inside fastest 0.703 s swing gap; 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1636 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 64` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass64/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 64 closed on the repo side (`" + FIX + "`); pass 64 tunes the pass 63 watch items: calmer tier mixes on obsidian/uranium, ore flag cleared at hit start and tool swaps with seam-neutral break dust, hold and weak spot life caps so cues clear inside the fastest 0.703 s swing gap, plain impact and ore break dust calm; proof frames + per-frame notes under `captures/pickaxe-feel-pass64/`; pass 61-64 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 64 checklist in `docs/PICKAXE-FEEL.md` is owed; remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 65 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 63 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
