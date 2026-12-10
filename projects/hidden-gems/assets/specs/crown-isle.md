# Crown Isle — terraced sky crater

Status: **built in source and seen in Studio Play.** Runtime owner: `src/shared/CrownPlan.luau`
(pure data) and `src/server/CrownIsle.luau` (geometry). Boot builds it before the Endless
Descent and turns its eight seam spots into normal deposits.

## Intent

The reference image is one wide floating disc: grass rings stepping down into a cloud-filled
crater, a dark stone rim hung with cream banners, a dense round-tree belt, a market town with
huts, stalls and a crane on one shelf, and a long bridge into the rim. Crown Isle is that
place, built as its own second sky island so Skyreach, the quarry and every save stay
untouched. The crater centre is the new mouth of the Endless Descent, so the image's empty
middle is the way down.

## Shape

| Property | Value |
| --- | --- |
| Centre | `(-1150, 330, 0)` |
| Radius | 340 |
| Crater radius / floor | 130 / Y 296 |
| Terraces | Crown Lawn 248–340 at Y 330; Upper Green 202–252 at 322; Middle Green 162–206 at 314; Crater Lip 128–166 at 306 |
| Market shelf | 200 × 132 slab at `(-1395, 330, 0)` on the west rim |
| Bridge | Z 0, width 18, deck Y 330, from `x=-430` (Skyreach) to `x=-810` (Crown rim) |
| Quarry portal | `(-62, 0, 48)`; sends the player to the Skyreach bridge landing `(-415, 332, 0)` |
| Return portal | Crown landing `(-844, 330, 18)`; returns to the quarry at `(0, 0, 18)` |
| Seams | 8, on the lawn, upper and middle terraces, clear of the processional line and market |

The processional line runs east from the bridge gate to the crater. Four stair flights cut
the retaining walls; a cloud bridge on rope posts crosses the cloud sea to a 27-stud stone
platform under a timber headframe. The mouth is `(-1150, 296, 0)`; the Endless Descent floors
are all relative, so all eight rooms stay under the new site.

## What the builder adds

- A 56-segment rim skirt 46 studs deep, a stone rim cap, 20 banner posts with cream banners and
  gold emblems, plus gate towers, a lintel and a CROWN ISLE sign at the bridge landing.
- A 16-segment stone bridge with posts, two rails and six angled piers.
- The market: nine huts, four colour stalls, a timber crane, a campfire with a light, a spiral
  paving medallion, a boardwalk and a CLOUD MARKET sign.
- 147 trees: a mix of the CC0 forest templates and four-canopy round trees, plus tree rocks.
- A cloud sea: one 64-segment white ring sheet (transparent, non-collidable) leaving the
  landing clear, 42 puffs on top and five mist emitters.
- Six floating islets, three orbiting sky rays and cyan/gold motes over the lip and market.
- Eight seam hosts, each with six rocks and a crystal so the mining line reads from the gate.

## Playable path

1. Take the SKYBRIDGE portal at the quarry `(-62, 0, 48)`, land on the Skyreach side of the
   bridge, and walk east across 380 studs of bridge to the Crown gate.
2. Or walk off the crater lip onto the cloud bridge and down to the descent platform.
3. Step into the mouth; the existing catch drops the player to Endless Descent floor 1.

The island owns no reward, save or DataStore logic. Boot adds its eight seam positions through
the normal `make_deposit` path, so HP, mining authority and payouts are the same as every
other surface seam.

## Verification

- `tests/CrownPlan.spec.luau`: four ordered terraces, a rim bridge at both ends, the mouth at
  the crater centre and on its floor, eight seams each on a terrace and outside the crater,
  and `CrownPlan.validate()` with zero problems.
- `tests/WorldPlan.spec.luau`: 49 places in the four layers, with `crown-isle` in the sky
  layer; `tests/DescentPlan.spec.luau`: the mouth follows `CrownPlan.mouth()`.
- Build gate: `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test`
  returns `{"ok": true}` with all 35 Luau specs.
- Studio Play (2026-12-10): `[server] Crown Isle built: 8 seams, 147 trees, 2030 blocks`, no
  errors. A drop from the crater at Y 306 landed on floor 1 at `(-1136.8, -146.3, 13.2)` with
  `DescentFloor=1` and the humanoid Running.
- Captures: `crown-hero-final6-1.jpg` (whole island), `crown-crater-pass3-1.jpg` (cloud sea,
  headframe, market), `crown-market-pass3-1.jpg` (market huts and sign), `crown-top-pass16-1.jpg`
  (layout from above).

## Not proven

- The quarry and Crown portal prompts exist, are enabled and in range, but a simulated E press
  and `InputHoldBegin` from the Studio client did not fire them; no human has pressed the
  prompt. Travel is source-checked only.
- No phone, console or multiplayer session has seen the island. The market is scenery; it has
  no shop, quest or reward.
- The descent floor 1 capture is dark because the Studio session reached night; the floor was
  not given its own lighting pass in this slice.
