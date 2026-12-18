"""Update pickaxe feel pass 61 docs, ledger, board and queue (TEST ONLY)."""
from pathlib import Path

FIX = "baf630aa3"
STAMP = "2026-12-18 16:30 CST (Friday)"
BOARD_STAMP = "2026-12-18 16:30"

# ---- docs/PICKAXE-FEEL.md
feel = Path("docs/PICKAXE-FEEL.md")
s = feel.read_text(encoding="utf-8")
anchor = "## Pass 60 feel and look pass (18 Dec 2026)\n"
assert anchor in s
block = """## Pass 61 feel and look pass (18 Dec 2026)

Pass 61 adds 12 small feel/look changes on top of passes 54-60, with a proof frame for each
visible change and a look check against how the pickaxe is supposed to look. Changes are in
byte-identical BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and
`PickaxeJuiceClient.luau`. It keeps the known-good base hold, the v794-base carry build and
the arm-follow fix, R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15, and no
movement changes. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `baf630aa3`.

### Base check first (known-good v794-base carry build and pre-feel movement)

- `scripts/test/test_pickaxe_feel_pass61_base.py` runs first and passes (`Ran 3 tests`, `OK`):
  - the six `baseline/pickaxe-v794` scripts checked are unchanged (`shared/Pickaxe.luau`
    `3ede88cba891...`, `PickaxeJuice`, `PickaxeSwing`, `PickaxeClip`, `client/PickaxeClient`
    and `PickaxeJuiceClient`), and `PickaxeCarry` is still absent from the v794 snapshot as its
    README says (it was added later);
  - the pre-feel movement files (`MoveFeel`, `MoveStride`, `MovePoseRunner`, `Locomotion`,
    `StancePoseRunner`, `PlayerMoves`, `MovePose`, `MoveClip`, `MovementClips`) still match the
    `2e66876ad` hashes; protected `Pickaxe.luau` is unchanged (`153f021c...`, 18367 bytes,
    BETA=map);
  - the arm-follow fix `2d14acdb3` stays intact (descendant R6 shoulder lookup, canonical
    stock R6 C0/C1, grip restore when the shoulder is absent, Carry `+13`, late grip retry,
    Swing canonical anchor);
  - pickaxe hold constants are unchanged (`CARRY_OFFSET`, `CARRY_HEAD_DIR`, `SHOULDER_GRIP`,
    `SHOULDER_HEAD_DIR`, `SHOULDER_PIVOT`, `SHOULDER_ARM_LENGTH = 1.4115`); the stock R6 rest
    hand reaches the grip line;
  - clip rules stay locked (20 frames, 30 fps, contact frame 7, three-swing pattern, R6
    `Right Shoulder`, `trail = false`, `aura = false`, `flash = false`, `slashSeconds = 1.0`);
  - BETA and map copies of the three changed files are byte-identical.
- Focused pre-feel movement tests `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner` -> `Ran 62 tests`, `OK`.

### Shoulder rest (PickaxeCarry.luau, `FEEL_PASS_61 = 61`)

Five additive, guarded terms in `feelPose`; carry still never gates on movement state, the
right hand stays on the grip and the shaft stays on the shoulder.

- Idle: `IDLE_REST_TILT = 0.006` at `IDLE_REST_TILT_RATE = 0.33` Hz adds a slow `headBack` tilt
  on top of roll, nod, twist, sway, breathe, drift and pulse
  (`headBack = headBack + math.sin(t * 0.33) * 0.006 * carryWeight * driftCut`).
- Walk: `WALK_REST_BEND = 0.007` bends the rest slightly with each step
  (`bend = bend + walkWave * 0.007 * pace * carryWeight`).
- Run: `RUN_REST_NOD = 0.007` nods the pick head down a touch on each foot contact
  (`headLift = headLift - math.max(0, -sprintWave) * 0.007 * run * carryWeight`).
- Jump: `AIR_REST_BACK = 0.010` shifts the shaft slightly back in the air
  (`back = back - air * 0.010 * carryWeight`).
- Landing: `LAND_REST_SIDE = 0.008` settles the head slightly to the side
  (`side = side + math.sin(land * pi) * 0.008 * carryWeight`).

### Lingering slash (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `slashCoreWhite = 0.05`: the core band mixes 5% toward color `255,248,232` so the slash core
  reads clean on dark mine rock.
- `slashCenterLift = 0.02`: the centre of the crescent lifts a touch more as it lingers
  (`arc.CFrame += Vector3.new(0, bendBand * 0.02, 0)` on top of `slashBend`).
- `slashTailGlow = 0.05`: the trailing tail lowers transparency by `(1 - t) * 0.05`, so it stays
  visible a little longer before it fades in the same `slashSeconds = 1.0`.

The arc still fades out, draws once per swing and adds no Trail, Aura or Attachment. The
20-frame, 30 fps clip and contact frame 7 are unchanged.

### Impact on seams and ore nodes (PickaxeJuice.luau, PickaxeJuiceClient.luau)

- `weakSpotGrow = 0.05`: from hit 2 the pooled `HG_HitWeakSpot` grows 5% per later hit (cap +20%,
  four later hits) so the shine reads stronger toward the break; it still hides on the breaking
  blow.
- `weakSpotTint = 0.12`: the weak-spot colour mixes 12% toward the seam/ore hit colour, so ore
  leans warm gold while a seam stays near white-warm. Visual only: no damage, seam health or
  protected `Pickaxe.luau` change.
- `breakDustLift = 0.10` (already in CONFIG, now read): break dust puffs start 0.10 studs higher
  before drifting out, and each pooled `HG_HitDust` part now resets to `PARK` and size `0.22`
  after the 0.42 s fade instead of staying parked at the drifted point.
- `breakShadeDrop = 0.06`: the dark pooled `HG_BreakShade` sinks 0.06 studs while it collapses
  height first (60% of the 0.20 s) then width (40%) over the same `breakShadeSeconds = 0.20`.

Existing layers stay: star flash, forked fresh crack, shockwave ring, dust, falling sparks and
chips, impact frames, layered hit sound and the breaking-blow low knock from pass 58; ore keeps
its warmer 1.15x crack/star/ring read. Old bloom ball stays off (`flash = false`); camera shake
stays opt-in through `/shake`. New print: `[Juice] feel pass 61 ready: shoulder rest
tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust
lift and shade drop`.

### Captures and look check (`captures/pickaxe-feel-pass61/`)

- One proof frame per visible change: `frames/r01-idle-tilt.svg` .. `frames/r12-break-shade-drop.svg`;
  `NOTES.md` gives a short "Look for" line for each frame. `look-check.svg` and `LOOK-CHECK.md`
  compare the look with `docs/PICKAXE-SHAPE.md` and the tier look table.
- Flagged weird items (full text in `LOOK-CHECK.md`): (1) all eight tiers share one CC0
  silhouette because `steel`, `titanium`, `obsidian` and `void` are Option A copies of `starter`
  pending Option C re-exports; (2) obsidian and uranium use `flat = true` and remove the cloned
  `SurfaceAppearance` (flat `Slate` + trim, no colour map); (3) the CC0 mesh is thin from the
  edge (0.285 studs after fit); (4) `breakDustLift` was unused and pooled break dust parts were
  left at the drift point, both fixed in round 11; (5) on a breaking blow `breakDust` reuses the
  dust slots just set by `impactDust`, so the plain impact puffs are replaced by the four break
  puffs (existing pass 60 behaviour, left unchanged).
- The frames are source-based SVG mockups, not live Studio Play screenshots; this VM has no
  Studio bridge. Live look is still owed on TahaLaptop. The BETA map mine, seams, mine lighting,
  mine mouth and seam colours were not touched, tested, inspected or walked.

### Research note

`docs/PICKAXE-FEEL-RESEARCH.md` adds the pass 61 fit notes (weak spot reads stronger as mining
continues, dark-rock slash readability, weight cues on run contact and landing, grounded break
shadow). The Forge/Metheria/ParticleFX sources are the same ones cited in passes 54-60; no new
claim or URL was added.

### Tests run for pass 61 (repo side, TEST ONLY)

- Failing-first on the 12 new pass 61 tests before applying the patch:
  `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass61_round*.py'` ->
  `Ran 12 tests`, `FAILED (failures=12)`.
- After fix: `python3 -m unittest discover -s scripts/test -p 'test_pickaxe_feel_pass61_*.py'`
  -> `Ran 15 tests`, `OK` (base + 12 rounds).
- Focused pickaxe suite `python3 -m unittest discover -s scripts/test -p 'test_pickaxe*.py' -q`:
  `Ran 1551 tests`, `OK (skipped=211)`.
- Pre-feel movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`,
  `test_locomotion_owner`: `Ran 62 tests`, `OK`.
- BETA and map copies byte-identical with `cmp`; 13 `pickaxe feel pass 61` `TEST ONLY` ledger
  rows; one Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md`; logs and frames under
  `captures/pickaxe-feel-pass61/`. Luau binary was not on this VM, so no analyzer run; proof is
  Python source checks plus `cmp`.

### Play check for pass 61 by eye (owed on TahaLaptop)

1. Hold each tier in the right fist and on the shoulder rest. The pickaxe is upright in the
   right hand, head above and forward while swinging, shaft on the right shoulder top on rest.
   Check the flagged weird items: same silhouette for all eight tiers, flat Slate on obsidian
   and uranium, thin CC0 edge from the side.
2. Idle: the pick head adds a slow tilt on top of roll, nod, twist, sway, breathe, drift and
   pulse; it stays on the shoulder.
3. Walk: the shaft bends slightly forward/back with each step while the head stays planted.
4. Run: the head nods a little on each foot contact; the flight lift still reads.
5. Jump and land: the shaft sits slightly back in the air; the head settles slightly to the side
   on landing and returns to rest.
6. Swing as down, left and right: the slash core reads a little whiter, the crescent bows a
   little higher through the middle and the tail stays visible a moment longer; still about one
   second, once per swing, no Trail/Aura/Attachment.
7. Mine a seam: the weak-spot shine shows from hit 2, grows a little on later hits, stays near
   white-warm, and hides on the breaking blow. It is visual only.
8. Hit an ore node: the weak spot leans warm gold; the warm gold 1.15x star/crack/ring read still
   stands out from a seam hit.
9. Break a seam or node: break dust rises slightly before drifting out; the dark shade sinks a
   touch while it collapses height first then width over about 0.2 s; the pooled parts reset out
   of sight.
10. R6 check: stock R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; one hit per
    click; bare hand refused; old bloom flash off; camera shake only with `/shake`.

"""
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

# ---- docs/PICKAXE-FEEL-RESEARCH.md
res = Path("docs/PICKAXE-FEEL-RESEARCH.md")
src = res.read_text(encoding="utf-8").rstrip()
res_block = """

### Pass 61 research fit: clearer weak spot, slash readability, weight and grounded break

- The Forge Critical Mining notes already cited in pass 60 (white glowing spot or shiny crack
  markings, active mining only, relocates after each strike, disappears on a miss or pause)
  fit the pass 61 weak-spot changes without changing damage rules: the visual spot grows 5% per
  later hit (cap +20%) and mixes 12% toward the seam/ore hit colour, so it reads as a living
  target that strengthens toward the break. It stays visual only; seam health, hit points and
  protected `Pickaxe.luau` are unchanged.
  <https://allthings.how/how-critical-mining-works-in-the-forge>
- ParticleFX Studio / FlipFX guidance from passes 54-57 already says a slash should read as an
  arc with a thin bright core and a fading tail, and that impact should stay under a quarter
  second. Pass 61 leans on that: `slashCoreWhite = 0.05` cleans the core on dark rock,
  `slashCenterLift = 0.02` bows the crescent a touch, and `slashTailGlow = 0.05` keeps the tail
  readable a moment longer; the arc still lasts `slashSeconds = 1.0` and adds no Trail, Aura
  or Attachment.
- R6 weight cues from the same research (counter-motion and small settle after landing) fit
  the carry additions: idle tilt 0.006, walk bend 0.007, run contact nod 0.007, air back 0.010
  and landing side 0.008, all additive and all still on `Right Shoulder.C0` only.
- Mytheria rock-break reference (about three frames of break dust, 0.2 s shadow collapse height
  first then width, hit and break sound together) fits pass 61 round 11 and 12: the existing
  `breakDustLift = 0.10` is now read so puffs rise, pooled dust parts reset after the fade, and
  the dark shade sinks 0.06 studs as it collapses height then width over 0.20 s.
  <https://cobomakesgames.com/blog/rock-break>
- No new claim or URL is added here; pass 61 is repo-side `TEST ONLY`, 0 Studio Play frames.
  The frames under `captures/pickaxe-feel-pass61/` are source-based mockups. Live Play look
  (tier silhouette flags, flat Slate on obsidian/uranium, thin CC0 edge, slash core, weak spot
  grow/tint, break dust lift and shade drop) still needs a real Studio Play check on TahaLaptop.
"""
res.write_text(src + res_block, encoding="utf-8")

# ---- docs/PROOF-LEDGER.md
led = Path("docs/PROOF-LEDGER.md")
s = led.read_text(encoding="utf-8")
marker = "| pickaxe feel pass 60 base | 0 |"
assert marker in s
rows = [
("pickaxe feel pass 61 base", 0, "Fault: feel passes 54-60 added on top of the pickaxe without re-checking the known-good v794-base carry build and pre-feel movement first. Fix: scripts/test/test_pickaxe_feel_pass61_base.py pins baseline/pickaxe-v794 script hashes and PickaxeCarry absence in v794, pre-feel movement hashes from 2e66876ad (MoveFeel, MoveStride, MovePoseRunner, Locomotion, StancePoseRunner, PlayerMoves, MovePose, MoveClip, MovementClips), protected Pickaxe.luau hash, base carry/shoulder hold constants, arm-follow fix 2d14acdb3, R6 C0 rules and clip locks; base 3 tests OK, focused movement 62 tests OK."),
("pickaxe feel pass 61", 1, "Fault: idle shoulder rest had no slow pick-head tilt. Fix: PickaxeCarry adds FEEL_PASS_61 61, IDLE_REST_TILT 0.006 and IDLE_REST_TILT_RATE 0.33 and adds a guarded headBack sine after idle pulse; proof frame frames/r01-idle-tilt.svg; focused test test_pickaxe_feel_pass61_round01.py failed first then passed."),
("pickaxe feel pass 61", 2, "Fault: walking did not bend the shoulder rest slightly with each step. Fix: PickaxeCarry adds WALK_REST_BEND 0.007 and adds walkWave * 0.007 bend after walk push; proof frame frames/r02-walk-bend.svg; focused test test_pickaxe_feel_pass61_round02.py failed first then passed."),
("pickaxe feel pass 61", 3, "Fault: running did not nod the pick head down on each foot contact. Fix: PickaxeCarry adds RUN_REST_NOD 0.007 and lowers headLift on max(0, -sprintWave) after run lift; proof frame frames/r03-run-nod.svg; focused test test_pickaxe_feel_pass61_round03.py failed first then passed."),
("pickaxe feel pass 61", 4, "Fault: jumping did not shift the shaft slightly back through the air. Fix: PickaxeCarry adds AIR_REST_BACK 0.010 and subtracts air * 0.010 from back after air side drift; proof frame frames/r04-air-back.svg; focused test test_pickaxe_feel_pass61_round04.py failed first then passed."),
("pickaxe feel pass 61", 5, "Fault: landing did not shift the pick head slightly to the side with the settle. Fix: PickaxeCarry adds LAND_REST_SIDE 0.008 and adds sin(land * pi) * 0.008 to side after land head; proof frame frames/r05-land-side.svg; focused test test_pickaxe_feel_pass61_round05.py failed first then passed."),
("pickaxe feel pass 61", 6, "Fault: the slash core stayed warm gold and did not read clean on dark rock. Fix: PickaxeJuice adds FEEL_PASS_61 61 and slashCoreWhite 0.05; PickaxeJuiceClient mixes the core band 5% toward Color3.fromRGB(255,248,232) after core heat; proof frame frames/r06-slash-core-white.svg; focused test test_pickaxe_feel_pass61_round06.py failed first then passed."),
("pickaxe feel pass 61", 7, "Fault: the slash centre bowed but did not lift a touch more as it lingered. Fix: PickaxeJuice adds slashCenterLift 0.02; PickaxeJuiceClient adds bendBand * 0.02 to the arc CFrame after slash bend; proof frame frames/r07-slash-center-lift.svg; focused test test_pickaxe_feel_pass61_round07.py failed first then passed."),
("pickaxe feel pass 61", 8, "Fault: the trailing slash tail faded too early to read while it lingered. Fix: PickaxeJuice adds slashTailGlow 0.05; PickaxeJuiceClient subtracts (1 - t) * 0.05 from arc.Transparency after tail alpha, clamped at 0.02; proof frame frames/r08-slash-tail-glow.svg; focused test test_pickaxe_feel_pass61_round08.py failed first then passed."),
("pickaxe feel pass 61", 9, "Fault: the weak-spot shine did not grow as mining continued toward the break. Fix: PickaxeJuice adds weakSpotGrow 0.05; PickaxeJuiceClient scales weak-spot start and tween sizes by grow = 1 + min(max(count - needHits, 0), 4) * 0.05 (cap +20%); proof frame frames/r09-weak-spot-grow.svg; focused test test_pickaxe_feel_pass61_round09.py failed first then passed."),
("pickaxe feel pass 61", 10, "Fault: the weak-spot shine ignored the hit colour and looked the same on seam and ore. Fix: PickaxeJuice adds weakSpotTint 0.12; PickaxeJuiceClient uses the colour argument and mixes spotColour 12% toward the hit colour before sizing; proof frame frames/r10-weak-spot-tint.svg; focused test test_pickaxe_feel_pass61_round10.py failed first then passed."),
("pickaxe feel pass 61", 11, "Fault: breakDustLift in CONFIG was never read and pooled break-dust parts stayed parked at the drifted point after fading. Fix: PickaxeJuiceClient.breakDust reads breakDustLift 0.10, lifts the puff start by that amount, keeps a token and resets each pooled puff to PARK and size 0.22 after seconds + 0.05; proof frame frames/r11-break-dust-lift-reset.svg; focused test test_pickaxe_feel_pass61_round11.py failed first then passed."),
("pickaxe feel pass 61", 12, "Fault: the dark break shade collapsed in place and floated at the contact height. Fix: PickaxeJuice adds breakShadeDrop 0.06; PickaxeJuiceClient computes sunk = part.CFrame - Vector3.new(0, 0.06, 0) and uses it as the CFrame target for both collapse tweens, plus adds the pass 61 ready print; proof frame frames/r12-break-shade-drop.svg; focused test test_pickaxe_feel_pass61_round12.py failed first then passed."),
]
rows_txt = "".join(f"| {a} | {r} | {f} | {FIX} | TEST ONLY |\n" for a, r, f in rows)
led.write_text(s.replace(marker, rows_txt + marker, 1), encoding="utf-8")

# ---- docs/BUCK-HANDOFF.md
handoff = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 61 closed on the repo side after v794-base carry base check: rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift/reset and shade drop, proof frame per change and look check (TEST ONLY)

- **Pass 61 closed on the repo side (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeCarry.luau` (130326 B, sha256 `6c8b6db4e356663d`), `PickaxeJuice.luau` (34535 B, `5fe833d0206f32d0`), `PickaxeJuiceClient.luau` (125109 B, `a73c6fa9e6476c85`): shoulder rest idle tilt 0.006 at 0.33 Hz, walk bend 0.007, run contact nod 0.007, air back 0.010, landing side 0.008; slash core white 0.05, centre lift 0.02, tail glow 0.05 (arc still 1.0 s, one per swing, no Trail/Aura/Attachment); weak spot grow 0.05 per later hit (cap +20%) and 12% hit-colour tint, visual only; break dust now reads `breakDustLift` 0.10 and resets pooled `HG_HitDust` parts to `PARK`/size 0.22 after fade; dark `HG_BreakShade` sinks 0.06 (`breakShadeDrop`) while collapsing height first then width over 0.20 s; pass 61 ready print added after the kept pass 60 print. R6 only, `Right Shoulder.C0` only, no `.Transform`, no R15, movement closed.
- **Base check first (known-good v794-base carry build):** new `scripts/test/test_pickaxe_feel_pass61_base.py` `Ran 3 tests OK`: `baseline/pickaxe-v794` six pinned script hashes unchanged and `PickaxeCarry` still absent from v794; pre-feel movement file hashes from `2e66876ad` unchanged (`MoveFeel`, `MoveStride`, `MovePoseRunner`, `Locomotion`, `StancePoseRunner`, `PlayerMoves`, `MovePose`, `MoveClip`, `MovementClips`); protected `Pickaxe.luau` unchanged (`153f021c...`, 18367 B, BETA=map); arm-follow fix `2d14acdb3` intact; pickaxe position constants and 20-frame/contact-7/three-swing clip unchanged across idle, walk, run, jump, landing and swing; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`. Focused movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` `Ran 62 tests OK`.
- **Very first main pull:** fetched origin; `FETCH_HEAD` fast-forwarded jumped `ba7f31842` -> `fe57a045d` (ahead of the stated `9dd78ff3a`, which is in history), merging card pass 28/29, NPC pass 28, repo cleanup and board changes; no pickaxe source conflict.
- **Checks (TEST ONLY):** failing-first 12 pass 61 round tests `Ran 12 tests FAILED (failures=12)` before the patch; after fix `test_pickaxe_feel_pass61_*.py` `Ran 15 tests OK`; focused pickaxe suite `Ran 1551 tests OK (skipped=211)`; `cmp` shows three BETA/map pairs byte-identical; Luau analyzer binary is not on this VM; 13 `pickaxe feel pass 61` TEST ONLY ledger rows; proof frames and notes under `captures/pickaxe-feel-pass61/`; docs/research/board/queue refreshed.
- **Captures for everything worked on (`captures/pickaxe-feel-pass61/`, force-added past `.gitignore`):** `frames/r01-idle-tilt.svg` .. `frames/r12-break-shade-drop.svg` (one per visible change), `NOTES.md` with a short "Look for" per frame, `look-check.svg` + `LOOK-CHECK.md`, `proof.md`, `base.log`, `fail-first.log`, `focused-pass61.log`, `focused-pickaxe.log`, `movement.log`, `make_frames.py`. Frames are source-based SVG mockups, not live Studio Play screenshots.
- **Look check and flagged weird items:** (1) all eight tiers share one CC0 silhouette because `steel`/`titanium`/`obsidian`/`void` are Option A copies of `starter`; per-tier blade shape needs Option C re-exports; (2) obsidian/uranium `flat = true` removes the cloned `SurfaceAppearance` (flat `Slate` + trim, no colour map); (3) CC0 mesh is thin from the edge (0.285 studs after fit); (4) fixed in R11: `breakDustLift` was unused config and pooled break-dust parts stayed parked at the drift point; (5) on a breaking blow `breakDust` reuses the dust slots just set by `impactDust`, so plain impact puffs are replaced by the four break puffs (existing pass 60 behaviour, left unchanged); (6) weak spot is a Ball part, visual only, never changes damage/health.
- **Queued work written into this handoff:** (1) guardian push for pass 61 files `PickaxeCarry` 130326, `PickaxeJuice` 34535, `PickaxeJuiceClient` 125109 into BETA Studio Edit (byte-verify, no save, no publish); (2) TahaLaptop fresh Play check from the pass 61 checklist in `docs/PICKAXE-FEEL.md` plus earlier passes 54-60; (3) Master look at the flagged weird items, especially shared tier silhouette and flat Slate on obsidian/uranium; (4) count mirror not touched here (adds 14 tests: 13 pass 61 files? base + 12 = 13; full discovery delta is for the guardian sweep/owner); (5) pass 62 only if briefed. No save, no publish.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, mine seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement, model/Tools and other lanes untouched.

"""
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(handoff + p.read_text(encoding="utf-8"), encoding="utf-8")

# ---- docs/WHERE-WE-ARE.md
where = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 61 closed on the repo side after v794-base carry base check: rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift/reset and shade drop, proof frame per change and look check (TEST ONLY)

- **Pass 61 closed (TEST ONLY).** Fix commit `{FIX}` in byte-identical BETA and map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau` and `PickaxeJuiceClient.luau`: shoulder rest idle tilt 0.006/0.33 Hz, walk bend 0.007, run contact nod 0.007, air back 0.010, landing side 0.008; slash core white 0.05, centre lift 0.02, tail glow 0.05; weak spot grows 5% per later hit (cap +20%) and takes 12% hit-colour tint (visual only); break dust reads `breakDustLift` 0.10 and resets pooled dust parts after fade; break shade sinks 0.06 while collapsing height then width over 0.20 s. R6 only, `Right Shoulder.C0` only, no Transform, no R15, no Trail/Aura/Attachment, movement closed.
- **Base check first:** `test_pickaxe_feel_pass61_base.py` `Ran 3 tests OK` (v794 baseline hashes unchanged and PickaxeCarry absent in v794; pre-feel movement hashes from `2e66876ad`; protected `Pickaxe.luau` `153f021c...`; arm-follow `2d14acdb3`; hold constants and clip locks). Focused movement `Ran 62 tests OK`.
- **Checks:** failing-first 12 tests `FAILED (failures=12)`; after fix `Ran 15 tests OK`; focused pickaxe `Ran 1551 tests OK (skipped=211)`; BETA/map copies identical with `cmp`; 13 TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary not present on this VM.
- **Captures and look check:** `captures/pickaxe-feel-pass61/frames/r01-idle-tilt.svg` .. `r12-break-shade-drop.svg` + `NOTES.md` (one "Look for" per frame), `look-check.svg`, `LOOK-CHECK.md`, `proof.md` and logs. Flagged weird: all eight tiers share one silhouette (Option A copies of `starter`); obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate); CC0 mesh thin from edge (0.285 studs fitted); fixed R11 unused `breakDustLift` and parked pooled dust parts; breaking blow reuses dust slots (pass 60 behaviour). Frames are source-based mockups, not live Play screenshots.
- **Master check in Play (owed on TahaLaptop):** pass 61 checklist in `docs/PICKAXE-FEEL.md`: rest tilt/bend/nod/back/side, slash white core/centre lift/tail glow, weak spot grow/tint, break dust lift/reset and shade sink; plus tier look flags. Fresh Play already looked good before pass 61; guardian should push the three files and Master should confirm the small changes and flagged items.
- **Limits:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours untouched/uninspected/unwalked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched.

"""
w = Path("docs/WHERE-WE-ARE.md")
w.write_text(where + w.read_text(encoding="utf-8"), encoding="utf-8")

# ---- BOARD-BUFFY.md
board = Path("BOARD-BUFFY.md")
b = f"""### [{BOARD_STAMP}] FROM: BUCK

**claim holds; pickaxe feel pass 61 closed on the repo side after v794-base carry base check: rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift/reset and shade drop; proof frame per change and look check (TEST ONLY)**

- **Base check first:** `test_pickaxe_feel_pass61_base.py` `Ran 3 tests OK` on the known-good v794-base carry build: `baseline/pickaxe-v794` six pinned hashes unchanged and `PickaxeCarry` still absent in v794; pre-feel movement files match `2e66876ad` hashes; protected `Pickaxe.luau` unchanged (`153f021c...`); arm-follow fix `2d14acdb3` intact; hold constants and 20-frame/contact-7/three-swing clip unchanged; render order Swing `+10` < Stance `+11` < MoveStride `+12` < Carry `+13`; focused movement `Ran 62 tests OK`.
- **Pass 61 `{FIX}`:** byte-identical BETA+map `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau`: shoulder rest idle tilt 0.006 at 0.33 Hz, walk bend 0.007, run contact nod 0.007, air back 0.010, landing side 0.008; slash core white 0.05, centre lift 0.02, tail glow 0.05; weak spot grow 0.05 per later hit (cap +20%) and 12% hit-colour tint; break dust now reads `breakDustLift` 0.10 and resets pooled parts after fade; break shade sinks 0.06 while collapsing height then width over 0.20 s. Only `Right Shoulder.C0`; no Transform, no R15; no Trail/Aura/Attachment; old bloom flash stays off.
- **Checks:** failing-first 12 pass 61 tests failed (12/12) before the patch; after fix `Ran 15 tests OK`; focused pickaxe `Ran 1551 tests OK (skipped=211)`; three BETA/map pairs byte-identical with `cmp`; 13 `pickaxe feel pass 61` TEST ONLY ledger rows; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; Luau analyzer binary absent on this VM; no full-suite run.
- **Captures for everything worked on:** `captures/pickaxe-feel-pass61/frames/r01-idle-tilt.svg` .. `r12-break-shade-drop.svg` (one per visible change) with `NOTES.md` "Look for" lines, `look-check.svg` + `LOOK-CHECK.md` spec check, `proof.md` + logs. Frames are source-based SVG mockups, not live Studio screenshots.
- **Flagged weird:** all eight tiers share one CC0 silhouette (Option A copies of `starter`; Option C re-exports needed for per-tier blades); obsidian/uranium `flat = true` removes `SurfaceAppearance` (flat Slate + trim); CC0 mesh thin from the edge (0.285 studs fitted); fixed R11 unused `breakDustLift` and pooled dust parts left parked at the drift point; breaking blow reuses dust slots so plain impact puffs are replaced by break puffs (pass 60 behaviour, kept).
- **Queued work:** guardian push for `PickaxeCarry` 130326, `PickaxeJuice` 34535, `PickaxeJuiceClient` 125109 into BETA Studio Edit (byte-verify, no save, no publish); TahaLaptop fresh Play check from the pass 61 checklist in `docs/PICKAXE-FEEL.md`; Master look at the flagged tier/mesh look items; count mirror left to guardian sweep/owner; pass 62 only if briefed.
- **Safety:** TEST ONLY, 0 Studio Play frames; no save, no publish; BETA map mine, seams, mine lighting, mine mouth and seam colours not edited, tested, inspected or walked; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and other lanes untouched; R6 rows 7 and 10 stay OPEN.

"""
board.write_text(b + board.read_text(encoding="utf-8"), encoding="utf-8")

# ---- plans/QUEUE-REPO.md
q = Path("plans/QUEUE-REPO.md")
qs = q.read_text(encoding="utf-8")
now_anchor = "## NOW\n\n"
assert now_anchor in qs
now_line = (
    f"- **State 2026-12-18 16:30 CST:** pickaxe feel pass **61** is closed on the repo side "
    f"(`docs/PICKAXE-FEEL.md`, fix commit `{FIX}`, base `Ran 3 tests OK` on the v794-base carry build, "
    "failing-first `12 FAILED`, after fix `Ran 15 tests OK`, focused pickaxe `Ran 1551 tests OK (skipped=211)`, "
    "movement `62 OK`, three BETA/map pairs byte-identical, 13 `pickaxe feel pass 61` TEST ONLY ledger rows, "
    "12 proof frames + notes and look-check sheet under `captures/pickaxe-feel-pass61/`, `QUEUE OK`, "
    "proof ledger clean); TEST ONLY, 0 Studio Play frames, no save, no publish; guardian push to BETA "
    "Studio Edit and TahaLaptop fresh Play check owed; pass 62 only if briefed.\n"
)
qs = qs.replace(now_anchor, now_anchor + now_line, 1)
old_next = "2. **Pickaxe: feel pass 60 closed on the repo side (`c4129735f`); pickaxe shape fix pushed to BETA Studio Edit at 15:30 CST (`00aebd286`, `docs/PICKAXE-SHAPE.md`); TahaLaptop fresh Play check next; pass 61 only if briefed:**"
new_next = f"2. **Pickaxe: feel pass 61 closed on the repo side (`{FIX}`); shape Option A copies (steel/titanium/obsidian/void added in Studio Edit) and pass 61 frames/look check under `captures/pickaxe-feel-pass61/`; guardian push of pass 61 files and TahaLaptop fresh Play check next; pass 62 only if briefed:** Pickaxe feel pass **61** is closed (`{FIX}`, `docs/PICKAXE-FEEL.md` Pass 61, TEST ONLY; 12 feel/look changes for shoulder rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift/reset and shade drop, proof frames `captures/pickaxe-feel-pass61/frames/r01..r12`, look check `look-check.svg` + `LOOK-CHECK.md` flagging shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge, fixed R11 unused `breakDustLift`/parked dust, and breaking-blow dust slot reuse, 12 fail-first tests, 13 `pickaxe feel pass 61` ledger rows, base `3 OK` on the known-good v794-base carry build, focused movement `62 OK`, focused pickaxe `1551 OK (skipped=211)`); pass **61** base commit `{FIX}`. Pickaxe feel pass **60** is closed (`c4129735f`, `docs/PICKAXE-FEEL.md` Pass 60, TEST ONLY; 12 feel/look changes for shoulder rest pulse/push/lift/side/head, slash crest/rise/tail heat, plus research fit moving weak-spot shine (The Forge) and break dust with height-then-width shade collapse (Mytheria), SVG frame mockups under `captures/pickaxe-feel-pass60/`, research update in `docs/PICKAXE-FEEL-RESEARCH.md`, 12 fail-first tests, 13 `pickaxe feel pass 60` ledger rows, base `3 OK`, focused pickaxe `1536 OK (skipped=211)`); pass **60** base commit `c4129735f`. Pickaxe feel pass **59** is closed (`dbd340fe9`, `docs/PICKAXE-FEEL.md` Pass 59, TEST ONLY; 12 feel/look changes for shoulder rest drift/lift/roll/tip/back, slash rim heat/bend/center width, star core/ring white/spark lift/frame warm, SVG frame mockups under `captures/pickaxe-feel-pass59/`, research update in `docs/PICKAXE-FEEL-RESEARCH.md`, 12 fail-first tests, 13 `pickaxe feel pass 59` ledger rows, base `3 OK`, focused pickaxe `1521 OK (skipped=211)`); pass **59** base commit `dbd340fe9`. Pickaxe feel pass **58** is closed (`066465383`, `docs/PICKAXE-FEEL.md` Pass 58, TEST ONLY; 12 feel/look changes for shoulder rest breathe/dip/tip/tuck/tip, slash core/tail lift/taper, star tilt/dust drift/chip spin/break sound, SVG frame mockups under `captures/pickaxe-feel-pass58/`, research update in `docs/PICKAXE-FEEL-RESEARCH.md`, 12 fail-first tests, 13 `pickaxe feel pass 58` ledger rows, base `3 OK`, focused pickaxe `1506 OK (skipped=211)`). Master redirected the pickaxe lane to feel and look work. Pickaxe feel pass **56** is closed (`e67ea5e2f`, `docs/PICKAXE-FEEL.md` Pass 56, TEST ONLY; 12 feel/look changes for shoulder rest twist/lag/lean/drift/rebound, slash tip/clearance/lift/tail hold, fresh-crack glint and spark fall, SVG frame mockups under `captures/pickaxe-feel-pass56/`, research update in `docs/PICKAXE-FEEL-RESEARCH.md`, 12 fail-first tests, 12 `pickaxe feel pass 56` ledger rows); pass **57** is closed (`b296b0d49`), pass **58** is closed (`066465383`), pass **59** is closed (`dbd340fe9`), pass **60** is closed (`c4129735f`) and pass **61** is closed (`{FIX}`); pass **62** is next free if briefed."
if old_next in qs:
    start = qs.index(old_next)
    end = qs.index("Pickaxe feel pass **54** is closed", start)
    qs = qs[:start] + new_next + " " + qs[end:]
else:
    raise SystemExit("queue item 2 anchor not found")
q.write_text(qs, encoding="utf-8")
print("docs updated")
