"""Update pickaxe feel pass 63 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "b30b0f6ca"
STAMP = "2026-12-18 17:13 CST (Friday)"
BOARD_STAMP = "2026-12-18 17:13"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 62 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 63 feel and look pass (18 Dec 2026)

Pass 63 adds 12 small feel/look changes on top of passes 54-62. It tunes the two items
flagged for a look at the end of pass 62: the 8%/10% held tier glow hints on dark flat Slate
tiers, and whether the short-lived `state.impactOreHit` flag covered the whole break flash.
Changes are in byte-identical BETA and map copies of `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau` (`PickaxeCarry.luau` is unchanged by pass 63). It keeps the
known-good base hold, the v794-base carry build and the arm-follow fix, R6 only, joint `C0`
only, no `Right Shoulder.Transform`, no R15, and no movement changes. TEST ONLY, 0 Studio
Play frames, no save, no publish. Fix commit `b30b0f6ca`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass63_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 63 base -> `Ran 65 tests`, `OK`.

### Tier hints on dark flat Slate tiers (PickaxeJuice.luau, PickaxeJuiceClient.luau)

Pass 62 added 8% / 10% held-tier glow mixes. On dark flat Slate obsidian/uranium those were
small, so pass 63 adds a second guarded mix and a white lift so the spot stays readable.

- `weakSpotTierBoost = 0.06`: a second mix toward `profileNow().glow` after the pass 62 8%
  weak-spot tier tint (about 14% total), so the obsidian purple hint shows on dark Slate.
  Uranium's glow is white, so it adds no tint.
- `weakSpotEdgeWhite = 0.04`: after the tier boost, the spot mixes 4% toward warm white
  `255,248,232`, so the stronger tier hint does not dull the white core.
- `breakShadeTierBoost = 0.04`: a second mix toward `profileNow().glow` after the pass 62 10%
  break-shade tier tint (about 14% total); the shade stays darker than the rock around it.
- `breakDustTierTint = 0.05`: break dust mixes 5% toward `profileNow().glow` after the warm
  white lift, so break puffs carry a small held-tier hint on dark tiers too.

### `state.impactOreHit` covers the whole impact flash (PickaxeJuiceClient.luau)

- Pass 62 set `state.impactOreHit = oreHit` after impact dust and cleared it right after the
  break block, so impact dust, the slash, sparks, impact frame, sound, shake and weak spot
  never saw the ore state. Pass 63 sets `state.impactOreHit = oreHit` right after
  `local oreHit = _tier == "ore"`, before the impact star and dust, and clears it only at the
  end of `onImpact` after `floatNumber`. `clearLook` still clears it on death or respawn.
- `oreImpactDustWarm = 0.08`: plain impact dust mixes 8% toward gold `255,214,120` while
  `state.impactOreHit` is true, so ore hits read warm from the first puff; seam dust stays
  neutral.
- `oreImpactFrameWarm = 0.06`: the impact frame colour mixes 6% toward gold while
  `state.impactOreHit` is true, after the existing frame warm and hot mix; the 3-per-second
  flash cap and frame lifetime are unchanged.
- `oreBreakShadeWarm = 0.10`: the break shade mixes 10% toward gold while `state.impactOreHit`
  is true (the break block runs while the flag is set), so an ore break shadow carries a warm
  cue; seam breaks stay neutral.

### Dust, slash and break readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `impactDustWhite = 0.05`: plain impact dust mixes 5% toward warm white `255,248,236` after
  the ore warm mix, so the plain puffs read on dark rock and flat Slate. It stays in
  `HG_HitDust` and separate from the `HG_BreakDust` pool.
- `slashTailWhite = 0.04`: the trailing slash tail mixes `(1 - t) * 0.04` toward warm white
  `255,248,232` after tail heat, so the lingering tail holds on dark rock. The arc is still
  `slashSeconds = 1.0`, one per swing, fades out, and adds no Trail, Aura or Attachment.
- `breakShadeHold = 0.15`: the dark shade holds at full size for 15% of its 0.20 s (about
  0.03 s) before the height-then-width collapse starts (TweenInfo delay time on the height
  tween); the width step and cleanup wait for `holdDelay` too. The 0.06 sink and 0.20 s
  collapse shape are kept; total life is about 0.23 s.
- `breakDustHold = 0.08`: break dust holds for 8% of its 0.42 s (about 0.034 s) before the
  drift and fade tween starts; cleanup and the reset to `PARK` wait for `holdDelay` too.
  Total life is about 0.454 s.

New print: `[Juice] feel pass 63 ready: weak spot tier boost/edge white, shade tier boost/ore
warm/hold, break dust tier tint/hold, ore flag full flash, impact dust warm/white, slash tail
white`.

### Captures and look check (`captures/pickaxe-feel-pass63/`)

- One proof frame per visible change: `frames/r01-weak-spot-tier-boost/` ..
  `frames/r12-break-dust-hold/`, each with `frame.svg` and `note.md` (what to look for and
  whether it looks right or is off); `NOTES.md` lists all 12. `look-check.svg` and
  `LOOK-CHECK.md` compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit).
- New watch items: the stronger tier mixes (about 14% on weak spot and break shade) may look
  too purple on obsidian or too grey on uranium; the ore flag now spans all of `onImpact`, so
  check a seam hit straight after an ore hit stays neutral; the break holds add about 0.03 s
  to shade and 0.034 s to dust, so check they do not smear into a fast next swing.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 63 fit notes: a second tier-glow mix plus a
warm white edge for dark flat Slate tiers, an ore flag that spans the whole impact effect
sequence, slight warm gold lifts on ore impact dust/frame/shade, warm white lifts on plain
impact dust and slash tail, and short holds before the break shade collapse and break dust
drift. The Forge/Metheria/ParticleFX and rock-break sources are the same ones cited in passes
54-62; no new claim or URL was added.

### Tests run for pass 63 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 63 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass63_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass63_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1621 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 63 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 63` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass63/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 63 by eye (owed on TahaLaptop)

1. Hold obsidian and uranium picks on dark rock: check the weak spot shows a faint tier hint
   but still reads near white, and the break shade shows a hint of tier colour while staying
   dark shadow. Re-check on wood, gold and crystal too.
2. On an ore node, watch the whole hit: impact dust warms gold, the screen flash leans warm
   gold, weak spot and sparks read warm, then break dust and break shade read warm gold. Hit
   a seam straight after and check nothing stays warm.
3. On any hit, check the plain impact dust puffs read a little brighter on dark rock and the
   slash tail reads as it lingers and fades.
4. On a break, check the dark shade holds a blink before it sinks and collapses height then
   width, and the break puffs hold a blink before drifting out. Confirm neither smears into a
   fast next swing.
5. Re-check the carried-forward flags: shared tier silhouette, flat Slate on obsidian/uranium,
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
## Pass 63 fit notes (18 Dec 2026)

- **Tier hints on dark flat Slate need a second mix.** Pass 62's 8% weak-spot and 10%
  break-shade tier mixes read faint on dark obsidian/uranium Slate. Pass 63 adds a second
  guarded mix (weak spot +6%, break shade +4%, break dust 5%) and a 4% warm white edge after
  the weak-spot boost so the spot keeps a white core. Obsidian purple now shows a hint; the
  uranium glow is white, so its spot stays white. These are small contrast/tint lifts, not
  new assets or flashier effects.
- **One ore flag for the whole impact sequence.** In pass 62 `state.impactOreHit` was set
  after impact dust and cleared right after the break block. Pass 63 sets it right after
  `local oreHit = _tier == "ore"` and clears it only at the end of `onImpact`, with
  `clearLook` still clearing it. That lets the impact dust, impact frame and break shade read
  the ore state: 8% gold dust, 6% gold frame, 10% gold break shade, while seam cues stay
  neutral.
- **Readability lifts and short holds.** Plain impact dust gets 5% warm white; the slash tail
  gets 4% warm white after tail heat; the break shade holds 15% of its 0.20 s and break dust
  holds 8% of its 0.42 s before their existing collapse/drift work, using TweenInfo delay
  time so cleanup and pooled resets wait for the hold.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers,
  flat `Slate` with no `SurfaceAppearance` on obsidian/uranium, and the thin 0.285 stud CC0
  edge need model/texture or tier-look work in their own lanes.
- No new claim or URL is added here; pass 63 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass63/` are source-based SVG mockups. Live Play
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
("pickaxe feel pass 63 base", "0",
 "Fault: feel passes 54-62 added on top of the pickaxe without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass63_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base carry/shoulder hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 63", "1",
 "Fault: the 8% weak-spot tier hint was faint on dark flat Slate tiers. Fix: PickaxeJuice adds weakSpotTierBoost 0.06; weakSpot adds a second guarded mix spotColour:Lerp(profileNow().glow, tierBoost) after the pass 62 tier tint; proof frame frames/r01-weak-spot-tier-boost/frame.svg; focused test test_pickaxe_feel_pass63_round01.py failed first then passed."),
("pickaxe feel pass 63", "2",
 "Fault: the stronger weak-spot tier mix could dull the white core on coloured tiers. Fix: PickaxeJuice adds weakSpotEdgeWhite 0.04; weakSpot mixes 4% toward Color3.fromRGB(255,248,232) after the tier boost before part.Size/Color; proof frame frames/r02-weak-spot-edge-white/frame.svg; focused test test_pickaxe_feel_pass63_round02.py failed first then passed."),
("pickaxe feel pass 63", "3",
 "Fault: the 10% break-shade tier hint was faint on dark rock. Fix: PickaxeJuice adds breakShadeTierBoost 0.04; breakShade adds a second guarded mix to profileNow().glow after the pass 62 tier tint before part.Color; proof frame frames/r03-break-shade-tier-boost/frame.svg; focused test test_pickaxe_feel_pass63_round03.py failed first then passed."),
("pickaxe feel pass 63", "4",
 "Fault: break dust ignored the held tier glow and did not read with dark tiers. Fix: PickaxeJuice adds breakDustTierTint 0.05; breakDust mixes dustColour 5% toward profileNow().glow after the warm white mix before the puff loop; proof frame frames/r04-break-dust-tier-tint/frame.svg; focused test test_pickaxe_feel_pass63_round04.py failed first then passed."),
("pickaxe feel pass 63", "5",
 "Fault: ore break shade had no gold cue and looked the same as a seam break. Fix: PickaxeJuice adds oreBreakShadeWarm 0.10; breakShade checks state.impactOreHit and mixes 10% toward Color3.fromRGB(255,214,120) before part.Color; proof frame frames/r05-ore-break-shade-warm/frame.svg; focused test test_pickaxe_feel_pass63_round05.py failed first then passed."),
("pickaxe feel pass 63", "6",
 "Fault: the ore impact frame stayed the same as a seam hit. Fix: PickaxeJuice adds oreImpactFrameWarm 0.06; impactFrameFlash mixes impactFrame.BackgroundColor3 6% toward gold while state.impactOreHit is true after the frame warm mix; proof frame frames/r06-ore-impact-frame-warm/frame.svg; focused test test_pickaxe_feel_pass63_round06.py failed first then passed."),
("pickaxe feel pass 63", "7",
 "Fault: state.impactOreHit was set after impact dust and cleared after the break block, so the rest of the break flash never saw the ore state. Fix: onImpact sets state.impactOreHit = oreHit right after local oreHit and clears it only after floatNumber at the end (clearLook still clears it); proof frame frames/r07-ore-flag-full-flash/frame.svg; focused test test_pickaxe_feel_pass63_round07.py failed first then passed."),
("pickaxe feel pass 63", "8",
 "Fault: plain impact dust stayed neutral grey on ore hits. Fix: PickaxeJuice adds oreImpactDustWarm 0.08; impactDust mixes safeColour 8% toward gold while state.impactOreHit is true before the puff loop; proof frame frames/r08-ore-impact-dust-warm/frame.svg; focused test test_pickaxe_feel_pass63_round08.py failed first then passed."),
("pickaxe feel pass 63", "9",
 "Fault: plain impact dust could sit close to dark rock. Fix: PickaxeJuice adds impactDustWhite 0.05; impactDust mixes safeColour 5% toward Color3.fromRGB(255,248,236) after the ore warm mix before the puff loop; proof frame frames/r09-impact-dust-white/frame.svg; focused test test_pickaxe_feel_pass63_round09.py failed first then passed."),
("pickaxe feel pass 63", "10",
 "Fault: the trailing slash tail faded without a white lift and could dim on dark rock. Fix: PickaxeJuice adds slashTailWhite 0.04; slash mixes the tail (1 - t) * 0.04 toward Color3.fromRGB(255,248,232) after the tail heat mix before arc.Transparency; proof frame frames/r10-slash-tail-white/frame.svg; focused test test_pickaxe_feel_pass63_round10.py failed first then passed."),
("pickaxe feel pass 63", "11",
 "Fault: the dark break shade started its collapse at once and read only briefly. Fix: PickaxeJuice adds breakShadeHold 0.15; breakShade delays the height tween with TweenInfo delayTime seconds * hold and delays the width step and cleanup by holdDelay; proof frame frames/r11-break-shade-hold/frame.svg; focused test test_pickaxe_feel_pass63_round11.py failed first then passed."),
("pickaxe feel pass 63", "12",
 "Fault: break puffs started drifting at once and read only briefly. Fix: PickaxeJuice adds breakDustHold 0.08; breakDust delays its drift/fade tween with TweenInfo delayTime seconds * hold and delays cleanup/reset by holdDelay; adds the pass 63 ready print; proof frame frames/r12-break-dust-hold/frame.svg; focused test test_pickaxe_feel_pass63_round12.py failed first then passed."),
]
clean_rows = [f"| {a} | {rn} | {txt} | {FIX} | TEST ONLY |" for a, rn, txt in rows]
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 63 closed on the repo side after v794-base carry base check: stronger tier hints on dark tiers, ore flag covers whole impact flash, ore-warm dust/frame/shade, impact dust and slash tail white, break holds; proof frame per change and look check (TEST ONLY)

- **Pass 63 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35437 B, sha256 `0bdc1166a14129a9`) and `PickaxeJuiceClient.luau` (135297 B, `ce5dde5acadf98e2`); `PickaxeCarry.luau` unchanged by pass 63 (130704 B on merged main after origin pickaxe audit pass 55 guards). New config: `weakSpotTierBoost 0.06`, `weakSpotEdgeWhite 0.04`, `breakShadeTierBoost 0.04`, `breakDustTierTint 0.05`, `oreBreakShadeWarm 0.10`, `oreImpactFrameWarm 0.06`, `oreImpactDustWarm 0.08`, `impactDustWhite 0.05`, `slashTailWhite 0.04`, `breakShadeHold 0.15`, `breakDustHold 0.08`. Tier hints on dark flat Slate: weak spot second mix +6% (about 14% total) then 4% warm white edge; break shade second mix +4% (about 14%); break dust 5% tier glow. Ore flag: `state.impactOreHit = oreHit` now set right after `local oreHit = _tier == "ore"` before star/dust and cleared only after `floatNumber` at end of `onImpact` (clearLook still clears), so impact dust (8% gold), impact frame (6% gold), break shade (10% gold) and every later cue see the ore state; seams stay neutral. Plain impact dust 5% warm white; slash tail 4% warm white after tail heat; break shade holds 15% of 0.20 s (about 0.03 s) before height-then-width collapse (life about 0.23 s); break dust holds 8% of 0.42 s (about 0.034 s) before drift (life about 0.454 s); cleanup/reset delays include hold. Pass 63 ready print added after kept pass 60/61/62 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass63_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement file hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; pickaxe position constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin; `HEAD` was a merge at `34bca1f9e` ahead of stated `b39e6ced9`; merged clean, no pickaxe source conflict; origin pickaxe audit pass 55 guard tests kept.
- **Checks (TEST ONLY):** failing-first 12 pass 63 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; base + 12 `Ran 15 tests OK`; focused pickaxe suite `Ran 1621 tests OK (skipped=211)`; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 63` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass63/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass63/`, force-added past `.gitignore`):** `frames/r01-weak-spot-tier-boost/frame.svg` .. `frames/r12-break-dust-hold/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass63.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** watch items from pass 62 tuned: tier hints boosted on dark flat Slate tiers with white edge to keep weak spot near white; ore flag now covers the whole impact flash and clears at the end. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes the cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: about 14% tier mixes may look too purple on obsidian or too grey on uranium; seam hit right after ore hit must stay neutral; break holds add about 0.03 s / 0.034 s and must not smear into a fast next swing.
- **Queued work written into this handoff:** (1) guardian push for pass 63 files `PickaxeJuice` 35437, `PickaxeJuiceClient` 135297 (and any earlier pass 61/62 files not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 63 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-62; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 63 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 64 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 63 closed on the repo side after v794-base carry base check: stronger tier hints on dark tiers, ore flag full flash, ore-warm dust/frame/shade, impact dust and slash tail white, break holds; proof frame per change and look check (TEST ONLY)

- **Pass 63 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35437 B) and `PickaxeJuiceClient.luau` (135297 B): weak-spot tier boost +6% and 4% white edge, break-shade tier boost +4%, break-dust tier tint 5%; `state.impactOreHit` moved to start of impact and cleared after `floatNumber` so the whole flash sees ore; ore impact dust 8% gold, impact frame 6% gold, break shade 10% gold; impact dust 5% white and slash tail 4% white; break shade hold 15% and break dust hold 8% using TweenInfo delay time. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass63_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1621 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 63` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass63/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: stronger ~14% tier mixes may tint obsidian/uranium strongly, seam after ore must stay neutral, break holds add ~0.03 s / 0.034 s. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 63 closed on the repo side after v794-base carry base check: stronger tier hints on dark tiers, ore flag covers whole impact flash, ore-warm dust/frame/shade, impact dust and slash tail white, break holds; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass63_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 63 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau` (35437 B), `PickaxeJuiceClient.luau` (135297 B) (`PickaxeCarry` unchanged by pass 63): weak-spot tier boost 0.06 + edge white 0.04, break-shade tier boost 0.04, break-dust tier tint 0.05; `state.impactOreHit` set right after oreHit and cleared only after `floatNumber` (covers whole impact, clearLook still clears); ore impact dust 0.08 gold, impact frame 0.06 gold, break shade 0.10 gold; impact dust white 0.05; slash tail white 0.04; break shade hold 0.15 and break dust hold 0.08 with cleanup/reset delay. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 63 tests failed (12/12) before the patch; after fix 12 round tests OK, base + 12 `15 OK`; focused pickaxe `Ran 1621 tests OK (skipped=211)`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 63` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass63/frames/r01-weak-spot-tier-boost/frame.svg` .. `frames/r12-break-dust-hold/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: ~14% tier mixes may look strong on obsidian/uranium, seam after ore must stay neutral, break holds add ~0.03 s / 0.034 s.
- **Queued work:** guardian push for `PickaxeJuice` 35437 and `PickaxeJuiceClient` 135297 (and earlier pass 61/62 files if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 63 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 64 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-18 17:13 CST:** pickaxe feel pass **63** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): stronger tier hints on dark tiers (weak-spot tier boost 0.06 + edge white 0.04, break-shade tier boost 0.04, break-dust tier tint 0.05); `state.impactOreHit` set after oreHit and cleared after `floatNumber`, so the whole impact flash sees ore; ore impact dust 0.08 gold, impact frame 0.06 gold, break shade 0.10 gold; impact dust white 0.05; slash tail white 0.04; break shade hold 0.15 and break dust hold 0.08; 12 fail-first tests (12 round OK, 15 with base), focused pickaxe `1621 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 63` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass63/`; remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 63 closed on the repo side (`" + FIX + "`); pass 63 tunes the pass 62 watch items: stronger tier hints on dark flat Slate tiers with a white edge, `state.impactOreHit` now spans the whole impact flash, ore impact dust/frame/break shade warm gold, impact dust and slash tail white, short holds on break shade and break dust; proof frames + per-frame notes under `captures/pickaxe-feel-pass63/`; pass 61/62/63 pickaxe feel files need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 63 checklist in `docs/PICKAXE-FEEL.md` is owed; shape Option A copies and remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 64 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 62 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
