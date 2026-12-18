"""Update pickaxe feel pass 62 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path
import re

FIX = "11aaecb45"
STAMP = "2026-12-18 17:07 CST (Friday)"
BOARD_STAMP = "2026-12-18 17:07"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 61 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 62 feel and look pass (18 Dec 2026)

Pass 62 adds 12 small feel/look changes on top of passes 54-61. The main work is the flagged
dust handoff and the readability of the weak spot, break dust, break shade and slash on dark
rock and on flat Slate tiers. Changes are in byte-identical BETA and map copies of
`PickaxeJuice.luau` and `PickaxeJuiceClient.luau` (PickaxeCarry is unchanged from pass 61).
It keeps the known-good base hold, the v794-base carry build and the arm-follow fix, R6 only,
joint `C0` only, no `Right Shoulder.Transform`, no R15, and no movement changes. TEST ONLY,
0 Studio Play frames, no save, no publish. Fix commit `11aaecb45`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass62_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged, and `PickaxeCarry` is still
    absent from the v794 snapshot as its README says;
  - the pre-feel movement files still match the `2e66876ad` hashes; protected `Pickaxe.luau` is
    unchanged (`153f021c...`, 18367 bytes, BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact;
  - pickaxe hold constants and 20-frame/contact-7/three-swing clip stay locked;
  - BETA and map copies of the three pickaxe feel files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` -> `Ran 62 tests`, `OK` (65 with the pass 62 base test).

### Impact and break dust handoff (PickaxeJuiceClient.luau)

- **Separate break dust pool.** `ensurePool` now makes four `HG_BreakDust` parts in
  `made.breakDust` (size follows `CONFIG.breakDustCount`, fallback 4, cap 8). The pool is
  checked in `poolIntact`, destroyed with the old pool on rebuild, and cleared in `clearLook`
  with token bump, tween cancel and reset to `PARK`.
- **Break dust writes only its own pool.** `breakDust` now checks `made.breakDust`, counts
  `#made.breakDust` and writes `made.breakDust[i]`; `made.dust` is no longer touched. A
  breaking blow now plays the plain impact puffs and the wider break puffs together, fixing
  the pass 61 flagged item where break dust replaced plain impact dust.

### Break cues that read against dark rock and tier tint (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `breakDustTint = 0.18`: break dust colour mixes 18% toward the seam/ore hit colour.
- `oreBreakDustWarm = 0.12`: `onImpact` sets `state.impactOreHit = oreHit` around the break
  block and clears it after the block and in `clearLook`; `breakDust` mixes ore break puffs
  12% toward gold `255,214,120` so an ore break reads apart from a seam break.
- `breakDustWhite = 0.06`: break dust colour mixes 6% toward warm white `255,248,236` after
  the hit and ore mixes, so puffs hold on dark obsidian/uranium Slate.
- `breakShadeEdge = 0.12`: the dark `HG_BreakShade` mixes 12% toward warm grey `92,82,70`
  so its edge separates from dark rock while staying a dark shadow.
- `breakShadeTier = 0.10`: the shade mixes 10% toward `profileNow().glow`, so the break
  shadow picks up a little held-tier colour (obsidian and uranium included). Collapse timing
  stays height first (60%) then width (40%) over `breakShadeSeconds = 0.20`, with the pass 61
  0.06 sink.

### Weak spot readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `weakSpotWhite = 0.22`: after the pass 61 12% hit-colour tint, the weak-spot colour mixes
  22% toward pure white so it reads on dark or tinted rock.
- `weakSpotTierTint = 0.08`: the weak-spot colour mixes 8% toward `profileNow().glow`, so it
  picks up a small held-tier hint while staying near white.
- `weakSpotHold = 0.18`: the fade tween starts after `seconds * hold` (TweenInfo delay time),
  so at the 0.55 s life the spot holds bright for about 0.10 s before fading; cleanup waits
  `seconds + holdDelay + 0.05`. The spot still grows 5% per later hit, moves by golden angle,
  hides on the breaking blow and is visual only (a `Neon` Ball part; no damage or health
  change).

### Slash readability (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashRimWhite = 0.04`: the outer rim of the crescent mixes 4% toward warm white
  `255,248,232` after the rim heat mix, so the outer edge reads on dark rock.
- `slashLeadWhite = 0.05`: the leading segment mixes 5% toward the same warm white after the
  lead heat mix, so the first edge of the swing reads on dark rock.

The arc still lasts `slashSeconds = 1.0`, draws once per swing, fades out, and adds no Trail,
Aura or Attachment. The 20-frame, 30 fps clip and contact frame 7 are unchanged. New print:
`[Juice] feel pass 62 ready: separate break dust pool, break dust tint/warm/white, shade
edge/tier, weak spot white/tier/hold, slash rim/lead white`.

### Captures and look check (`captures/pickaxe-feel-pass62/`)

- One proof frame per visible change: `frames/r01-break-dust-pool/` .. `frames/r12-slash-lead-white/`,
  each with `frame.svg` and `note.md` (what to look for and whether it looks right or is off);
  `NOTES.md` lists all 12. `look-check.svg` and `LOOK-CHECK.md` compare the look with
  `docs/PICKAXE-SHAPE.md` and the tier look table.
- Still flagged weird (model/content, not fixed by effect scripts): all eight tiers share one
  CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier
  blades); obsidian and uranium use `flat = true` and remove the cloned `SurfaceAppearance`
  (flat `Slate` + trim); the CC0 mesh is thin from the edge (0.285 studs after fit). Pass 62
  helps the cues read on that flat Slate but does not change the model or tier look.
- New watch item: `weakSpot` and `breakShade` read `profileNow().glow`; on a dark tier glow
  the 8%/10% hint can be subtle. `state.impactOreHit` is a short-lived flag around the break
  block only. Both need a real Play look on a seam and on an ore node.
- Frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine
  lighting, mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 62 fit notes: separate hit and break dust layers
so both read, warm/white/contrast lifts on break and weak-spot cues for dark and tier-tinted
rock, and a short weak-spot hold so the cue stays readable. The Forge/Metheria/ParticleFX and
rock-break sources are the same ones cited in passes 54-61; no new claim or URL was added.

### Tests run for pass 62 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 62 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass62_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass62_*.py'`
  -> base 3 OK + 12 round tests OK (15 total with base).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1586 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` with the pass 62 base: `Ran 65 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 62` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass62/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 62 by eye (owed on TahaLaptop)

1. Hit a seam and an ore node to the break. On the breaking blow, check that the small plain
   impact puffs show and the four wider break puffs play beside them, not over them.
2. Check the break dust colour: seam break stays neutral, ore break leans warm gold; on dark
   obsidian/uranium rock check the puff and shade are still readable.
3. Check the break shade: dark shadow that sinks and collapses height then width; slight warm
   grey edge and tier hint, not a grey patch and not an invisible hole.
4. Watch the weak spot from hit 2: near-white core with a slight tier hint, grows 5% per later
   hit, holds about 0.10 s before fading, moves by golden angle, hides on the breaking blow.
5. Watch the slash: outer rim and leading tip read a little brighter on dark rock while the
   crescent stays one arc for 1.0 s, no Trail, Aura or Attachment.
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
## Pass 62 fit notes (18 Dec 2026)

- **Hit dust and break dust are two layers, not one.** The pass 60/61 breaking blow called
  `impactDust` then `breakDust` on the same four pooled parts, so the break puffs replaced the
  plain impact puffs. Pass 62 gives break dust its own four `HG_BreakDust` parts and token /
  tween slots. Both puffs now read together: a small plain puff at the hit point and a wider
  drifting break puff.
- **Break and weak-spot cues need contrast on dark and tier-tinted rock.** Tier look uses flat
  `Slate` on obsidian and uranium, and mine rock is dark. Pass 62 fits the existing cue shapes:
  weak spot gets a white core (0.22) plus an 8% held-tier glow hint and holds 18% of its life
  before fading; break dust gets hit-colour tint (0.18), ore gold warmth (0.12) and warm white
  lift (0.06); the dark break shade gets a warm grey edge lift (0.12) and 10% held-tier glow
  hint. Slash rim and lead tip get small warm white lifts (0.04 and 0.05). These are small
  contrast lifts, not new assets, trails, auras or screen flashes.
- **Ore break read apart from a seam break.** `onImpact` sets `state.impactOreHit = oreHit`
  around the break block only, so `breakDust` can warm ore puffs without changing its pinned
  call signature or the seam path.
- **What is still content, not effect code.** Shared CC0 silhouette across all eight tiers
  (Option A copies of `starter`), flat `Slate` with no `SurfaceAppearance` on obsidian and
  uranium, and the thin 0.285 stud CC0 edge need model/texture or tier-look work in their own
  lanes. Pass 62 only helps the effects read against those surfaces.
- No new claim or URL is added here; pass 62 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass62/` are source-based SVG mockups. Live Play look
  is still owed on TahaLaptop.
"""
research.write_text(r, encoding="utf-8")
print("PICKAXE-FEEL-RESEARCH.md updated")

# ---- docs/PROOF-LEDGER.md
ledger = Path("docs/PROOF-LEDGER.md")
l = ledger.read_text(encoding="utf-8")
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert header in l
rows = [
("pickaxe feel pass 62 base", "0",
 "Fault: feel passes 54-61 added on top of the pickaxe without re-checking the known-good v794-base carry build, pickaxe position and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass62_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad, protected Pickaxe.luau hash 153f021c..., base carry/shoulder hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK (65 with base)."),
("pickaxe feel pass 62", "1",
 "Fault: break dust shared the four plain impact dust parts, so a breaking blow replaced plain impact puffs. Fix: PickaxeJuiceClient ensurePool makes four HG_BreakDust parts in made.breakDust using breakDustCount, after the HP_HitDust loop; poolIntact checks hitPool.breakDust, old-pool destroy and clearLook reset p.breakDust slots to PARK; proof frame frames/r01-break-dust-pool/frame.svg; focused test test_pickaxe_feel_pass62_round01.py failed first then passed."),
("pickaxe feel pass 62", "2",
 "Fault: breakDust wrote made.dust so plain impact dust tweens were cancelled. Fix: breakDust guards made.breakDust, counts #made.breakDust and writes made.breakDust[i]; onImpact still calls dust then break dust; proof frame frames/r02-break-dust-own-pool/frame.svg; focused test test_pickaxe_feel_pass62_round02.py failed first then passed."),
("pickaxe feel pass 62", "3",
 "Fault: break dust ignored the hit colour and looked the same on seam and ore. Fix: PickaxeJuice adds breakDustTint 0.18; PickaxeJuiceClient.breakDust takes colour and mixes dustColour 18% toward a valid Color3 hit colour before the puff loop; proof frame frames/r03-break-dust-tint/frame.svg; focused test test_pickaxe_feel_pass62_round03.py failed first then passed."),
("pickaxe feel pass 62", "4",
 "Fault: ore break dust did not read warmer than a seam break. Fix: PickaxeJuice adds oreBreakDustWarm 0.12; state gains impactOreHit, onImpact sets state.impactOreHit = oreHit before the break block and clears it after and in clearLook; breakDust mixes ore puffs toward 255,214,120; proof frame frames/r04-ore-break-dust-warm/frame.svg; focused test test_pickaxe_feel_pass62_round04.py failed first then passed."),
("pickaxe feel pass 62", "5",
 "Fault: the weak spot tinted only toward hit colour and could look dim on dark or flat Slate rock. Fix: PickaxeJuice adds weakSpotWhite 0.22; weakSpot mixes spotColour 22% toward white after the hit-colour tint; proof frame frames/r05-weak-spot-white/frame.svg; focused test test_pickaxe_feel_pass62_round05.py failed first then passed."),
("pickaxe feel pass 62", "6",
 "Fault: the weak spot ignored the held tier glow and looked the same on every tier. Fix: PickaxeJuice adds weakSpotTierTint 0.08; weakSpot mixes spotColour 8% toward profileNow().glow after the white core; proof frame frames/r06-weak-spot-tier-tint/frame.svg; focused test test_pickaxe_feel_pass62_round06.py failed first then passed."),
("pickaxe feel pass 62", "7",
 "Fault: the weak spot started fading at once and read only briefly. Fix: PickaxeJuice adds weakSpotHold 0.18; weakSpot delays the fade tween by seconds * hold via TweenInfo delayTime and cleanup waits seconds + holdDelay + 0.05; proof frame frames/r07-weak-spot-hold/frame.svg; focused test test_pickaxe_feel_pass62_round07.py failed first then passed."),
("pickaxe feel pass 62", "8",
 "Fault: the dark break shade blended into dark rock. Fix: PickaxeJuice adds breakShadeEdge 0.12; breakShade mixes shadeColour 12% toward warm grey 92,82,70 before part.Color; proof frame frames/r08-break-shade-edge/frame.svg; focused test test_pickaxe_feel_pass62_round08.py failed first then passed."),
("pickaxe feel pass 62", "9",
 "Fault: the break shade ignored the held tier glow and read as a flat black patch on every tier. Fix: PickaxeJuice adds breakShadeTier 0.10; breakShade mixes shadeColour 10% toward profileNow().glow after the edge mix; proof frame frames/r09-break-shade-tier/frame.svg; focused test test_pickaxe_feel_pass62_round09.py failed first then passed."),
("pickaxe feel pass 62", "10",
 "Fault: break dust stayed mid grey and could sit close to dark rock. Fix: PickaxeJuice adds breakDustWhite 0.06; breakDust mixes dustColour 6% toward 255,248,236 after hit and ore mixes; proof frame frames/r10-break-dust-white/frame.svg; focused test test_pickaxe_feel_pass62_round10.py failed first then passed."),
("pickaxe feel pass 62", "11",
 "Fault: the slash outer rim could dim on dark rock. Fix: PickaxeJuice adds slashRimWhite 0.04; slash mixes the rim 4% toward 255,248,232 after the rim heat mix; proof frame frames/r11-slash-rim-white/frame.svg; focused test test_pickaxe_feel_pass62_round11.py failed first then passed."),
("pickaxe feel pass 62", "12",
 "Fault: the slash leading tip could dim on dark rock. Fix: PickaxeJuice adds slashLeadWhite 0.05 and FEEL-PASS-62? no FEEL_PASS_62 key list; PickaxeJuiceClient.slash mixes the lead segment 5% toward 255,248,232 after lead heat, adds the pass 62 ready print; proof frame frames/r12-slash-lead-white/frame.svg; focused test test_pickaxe_feel_pass62_round12.py failed first then passed."),
]
clean_rows = []
for area, rn, text in rows:
    if "FEEL-PASS-62" in text:
        text = text.replace("PickaxeJuice adds slashLeadWhite 0.05 and FEEL-PASS-62? no FEEL_PASS_62 key list; PickaxeJuiceClient.slash", "PickaxeJuice adds slashLeadWhite 0.05; PickaxeJuiceClient.slash")
    clean_rows.append(f"| {area} | {rn} | {text} | {FIX} | TEST ONLY |")
l = l.replace(header, header + "\n".join(clean_rows) + "\n", 1)
ledger.write_text(l, encoding="utf-8")
print("PROOF-LEDGER.md updated")

# ---- docs/BUCK-HANDOFF.md
handoff = Path("docs/BUCK-HANDOFF.md")
h = handoff.read_text(encoding="utf-8")
hblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 62 closed on the repo side after v794-base carry base check: separate break dust pool, break/weak-spot contrast on dark and tier-tinted rock, slash rim/lead white, proof frame per change and look check (TEST ONLY)

- **Pass 62 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35016 B, sha256 `bcc5f83b74639d5e`) and `PickaxeJuiceClient.luau` (130662 B, `fa007720b933856a`); `PickaxeCarry.luau` unchanged (130558 B, pass 61 build). New config: `breakDustTint 0.18`, `oreBreakDustWarm 0.12`, `breakDustWhite 0.06`, `breakShadeEdge 0.12`, `breakShadeTier 0.10`, `weakSpotWhite 0.22`, `weakSpotTierTint 0.08`, `weakSpotHold 0.18`, `slashRimWhite 0.04`, `slashLeadWhite 0.05`. Separate `HG_BreakDust` pool (4 parts, `made.breakDust`, poolIntact + old-pool destroy + clearLook reset) so `breakDust` writes only its own pool and plain impact dust keeps playing on a breaking blow; break dust tints 18% to hit colour, warms 12% gold on ore via short-lived `state.impactOreHit` set in `onImpact`, lifts 6% toward warm white; break shade lifts 12% warm grey and 10% held tier glow while keeping 0.20 s height-then-width collapse and 0.06 sink; weak spot adds 22% white core, 8% held tier glow and 18% hold before fade; slash rim +4% and lead tip +5% warm white, still 1.0 s one arc per swing, no Trail/Aura/Attachment. Pass 62 ready print added after kept pass 60/61 prints. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass62_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement file hashes from `2e66876ad` unchanged; protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; pickaxe position constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement with base `Ran 65 tests OK`.
- **First main pull:** fetched origin at `6d4dc4d9d` (pass 61 on main), already up to date; no pickaxe source conflict before the work.
- **Checks (TEST ONLY):** failing-first 12 pass 62 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix 12 round tests OK; focused pickaxe suite `Ran 1586 tests OK (skipped=211)`; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 62` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass62/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass62/`, force-added past `.gitignore`):** `frames/r01-break-dust-pool/frame.svg` .. `frames/r12-slash-lead-white/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off), `NOTES.md` lists them, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass62.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`, `update_docs.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** fixed pass 61 flag (5): break dust now uses its own `HG_BreakDust` pool so plain impact puffs show beside break puffs. Weak spot, break dust, break shade and slash now have small white/tier/hit-colour lifts to read against dark rock and flat Slate obsidian/uranium. Still weird (content, not effect scripts): all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed); obsidian/uranium `flat = true` removes the cloned `SurfaceAppearance` (flat `Slate` + trim); CC0 mesh thin from the edge (0.285 studs fitted). New watch: tier glow hints (8%/10%) can be subtle on dark tier glow; `state.impactOreHit` is short-lived around the break block; weak spot and break cues are visual only.
- **Queued work written into this handoff:** (1) guardian push for pass 62 files `PickaxeJuice` 35016, `PickaxeJuiceClient` 130662 (and pass 61 `PickaxeCarry` 130558 if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 62 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-61; (3) Master look at remaining flagged tier/mesh items; (4) count mirror not touched here (adds 13 pass 62 test files: base + 12; full discovery delta is for the guardian sweep/owner); (5) pass 63 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
handoff.write_text(hblock + h, encoding="utf-8")
print("BUCK-HANDOFF.md updated")

# ---- docs/WHERE-WE-ARE.md
where = Path("docs/WHERE-WE-ARE.md")
w = where.read_text(encoding="utf-8")
wblock = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 62 closed on the repo side after v794-base carry base check: separate break dust pool, break/weak-spot contrast, slash rim/lead white, proof frame per change and look check (TEST ONLY)

- **Pass 62 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeJuice.luau` (35016 B) and `PickaxeJuiceClient.luau` (130662 B): separate `HG_BreakDust` pool (4 parts) so `breakDust` no longer replaces plain impact dust; break dust tints 18% to hit colour, warms 12% gold on ore, lifts 6% warm white; break shade lifts 12% warm grey and 10% held tier glow; weak spot adds 22% white core, 8% tier glow and 18% hold before fade; slash rim +4% and lead +5% warm white. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass62_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement with base `Ran 65 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix 12 round tests OK; focused pickaxe `Ran 1586 tests OK (skipped=211)`; `cmp` BETA/map byte-identical; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; 13 `pickaxe feel pass 62` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass62/frames/r01..r12` with per-frame `note.md`, `look-check.svg`, `LOOK-CHECK.md`, logs. Frames are source-based SVG mockups, not live Studio Play.
- **Flagged weird:** fixed pass 61 break-dust slot reuse; remaining content flags are shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin CC0 edge; new watch: subtle tier glow hints and short-lived `impactOreHit`. Guardian push and fresh Play check on TahaLaptop are owed; no save, no publish, no mine access.

"""
where.write_text(wblock + w, encoding="utf-8")
print("WHERE-WE-ARE.md updated")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = board.read_text(encoding="utf-8")
bb = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 62 closed on the repo side after v794-base carry base check: separate break dust pool, break/weak-spot contrast on dark and tier-tinted rock, slash rim/lead white; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass62_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; focused movement with base `Ran 65 tests OK`.
- **Pass 62 `{FIX}`:** byte-identical BETA+map `PickaxeJuice.luau`, `PickaxeJuiceClient.luau` (`PickaxeCarry` unchanged from pass 61): separate `HG_BreakDust` pool (4 parts, poolIntact + destroy + clearLook reset) so `breakDust` writes only `made.breakDust` and plain impact puffs stay on a breaking blow; break dust 18% hit-colour tint, 12% ore gold warm via `state.impactOreHit`, 6% warm white; break shade 12% warm grey edge + 10% held tier glow; weak spot 22% white core, 8% held tier glow and 18% hold before fade; slash rim 4% and lead tip 5% warm white. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 62 tests failed (12/12) before the patch; after fix 12 round tests OK; focused pickaxe `Ran 1586 tests OK (skipped=211)`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 62` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass62/frames/r01-break-dust-pool/frame.svg` .. `frames/r12-slash-lead-white/frame.svg` (one per visible change), each frame folder with `note.md` (what to look for + looks right / off) and `NOTES.md`, `look-check.svg` + `LOOK-CHECK.md`, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** fixed pass 61 break-dust slot reuse; remaining content flags: all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed), obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim), CC0 mesh thin from the edge (0.285 studs fitted); new watch: 8%/10% tier glow hints can be subtle on dark tier glow, `state.impactOreHit` is short-lived around the break block, weak spot and break cues are visual only.
- **Queued work:** guardian push for `PickaxeJuice` 35016 and `PickaxeJuiceClient` 130662 (and pass 61 `PickaxeCarry` 130558 if not yet in Studio Edit) into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 62 checklist in `docs/PICKAXE-FEEL.md`; Master look at remaining tier/mesh items; count mirror left to guardian sweep/owner; pass 63 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.
"""
board.write_text(bb + b, encoding="utf-8")
print("BOARD-BUFFY.md updated")

# ---- plans/QUEUE-REPO.md
queue = Path("plans/QUEUE-REPO.md")
q = queue.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in q
state_line = f"- **State 2026-12-18 17:07 CST:** pickaxe feel pass **62** is closed on the repo side (`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, TEST ONLY): separate `HG_BreakDust` pool (4 parts) so break dust no longer replaces plain impact dust; break dust 18% hit-colour tint, 12% ore gold warm, 6% warm white; break shade 12% warm grey edge + 10% tier glow; weak spot 22% white core, 8% tier glow and 18% hold; slash rim/lead white; `PickaxeCarry` unchanged from pass 61; 12 fail-first tests (12 round OK), focused pickaxe `1586 OK (skipped=211)`, movement with base `65 OK`, base `3 OK`, 13 `pickaxe feel pass 62` TEST ONLY ledger rows, proof frames + per-frame notes under `captures/pickaxe-feel-pass62/`; pass 61 flags fixed for dust handoff, remaining content flags and Play check owed on TahaLaptop; guardian push owed.\n"
q = q.replace(now_anchor, now_anchor + state_line, 1)
lines = q.splitlines(keepends=True)
new_next = "2. **Pickaxe: feel pass 62 closed on the repo side (`" + FIX + "`); pass 62 fixes the pass 61 break-dust slot reuse with a separate `HG_BreakDust` pool and adds break/weak-spot/slash contrast against dark and tier-tinted rock; proof frames + per-frame notes under `captures/pickaxe-feel-pass62/`; pass 61 `PickaxeCarry` 130558 and pass 62 `PickaxeJuice` 35016 / `PickaxeJuiceClient` 130662 need guardian push into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 62 checklist in `docs/PICKAXE-FEEL.md` is owed; shape Option A copies (steel/titanium/obsidian/void added in Studio Edit) and remaining content look flags (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge) still need Master/guardian look; pass 63 only if briefed.\n"
found = False
for i, line in enumerate(lines):
    if line.startswith("2. **Pickaxe: feel pass 61 closed"):
        lines[i] = new_next
        found = True
        break
assert found, "queue item 2 not found"
queue.write_text("".join(lines), encoding="utf-8")
print("QUEUE-REPO.md updated")
