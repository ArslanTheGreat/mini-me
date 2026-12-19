# Lighting brightness pass 2 of 3 (TahaLaptop, Studio Play, not saved)

Place `102583151469622` (BETA), Edit datamodel, real Studio Play frames. Nothing saved, nothing
published. Play stopped at the end.

Scripts pushed to the place (Edit datamodel, source read back with length + byte checksum equal):
`ReplicatedStorage.Shared.CaveLight`, `ReplicatedStorage.Shared.BlockyLook`,
`ServerScriptService.BetaServer.VillageCavern`, `StarterPlayer.StarterPlayerScripts.BetaClient.UndergroundLight`.
Other scripts in the place stay at their pass 1 push.

## What pass 1 left for pass 2, and what changed

1. **Town Atmosphere mismatch (0.30 / 1.6 instead of 0.35 / 3.0).** Pass 1's explicit client
   restore is on `main` in `UndergroundLight.luau` and was pushed to the place. In Play the spawn and
   town-after-cave states both read `atmoDen=0.35 haze=3.00` (noon), including after a cave visit
   and return: `town-after-cave state: clock=12.00 bright=1.12 ... atmoDen=0.35 haze=3.00 cave=nil`.
   No day preset change was needed.
2. **Mine-mouth threshold.** `CaveLight` mine box clamp moved from `maxY = 0` (round 15, made the
   mouth threshold day) to `maxY = 14` (the mouth crest sits at y 13.5). The BETA and map copies both
   have it. Measured in Play: `LightZone_Mine 4318, -121.8, 867 → 4387.3, 14, 1102.57` (was maxY
   68.1, which made the hill above the mine cave-dark). The mouth spot `4360, 3.6, 883` is inside
   the box and dark: `clock=19.00 bright=0.28 amb=0.09,0.09,0.11 out=0.07,0.07,0.09 atmoDen=0.30
   haze=1.60 cave=LightZone_Mine`.
3. **Dark-tier green seam lamp.** `VillageCavern` dark tier `seamColor` `138,206,120` → `168,178,172`
   (soft sage-grey) in BETA and map copies; lamp is already 0.8 at range 14 from pass 1. In Play
   the dark-tier walls read neutral dark brown with no green cast; the seam core is still readable.
4. **Clothing look.** `BlockyLook` blanks (`0 / 0`) replaced with two free public catalog classics
   made by Roblox: **Shirt `607785314` "ROBLOX Jacket"** (type 11, black jacket, small white ROBLOX
   logo on the chest) and **Pants `382537569` "Black Jeans"** (type 12, black jeans, dark brown
   shoes), both `IsForSale: true`, `PriceInRobux: 0`. No asset upload was needed. In Play
   `GetAppliedDescription()` returned `shirt=607785314 pants=382537569`; the spawn frame shows the
   dark jacket and dark jeans.
5. **Extra pass 2 tune:** `CaveLight` deep hall brightness `0.55` → `0.42` (both copies), pinned in
   `test_day_cycle.py`.

## Before / after frames (same five spots, real Studio Play)

Files in `captures/lighting-brightness-pass2/`: `before-*.jpg` (pass 1 state in the place) and
`after-*.jpg` (pass 2 state pushed).

| Spot | Frame | Mean luma before | Mean luma after | ≥245 before | ≥245 after |
| --- | --- | --- | --- | --- | --- |
| Spawn (noon) | `before-spawn.jpg` / `after-spawn.jpg` | 127.4 | 113.6 | 0.9% | 0.8% |
| Shoes (noon) | `before-shoes.jpg` / `after-shoes.jpg` | 133.8 | 136.7 | 0.1% | 0.2% |
| Mine mouth | `before-minemouth.jpg` / `after-minemouth.jpg` | 103.8 | 96.8 | 0.1% | 0.1% |
| Dark tier | `before-darktier.jpg` / `after-darktier.jpg` | 31.1 | 25.4 | 0.9% | 0.9% |
| Night sign (20:00) | `before-sign-night.jpg` / `after-sign-night.jpg` | 102.5 | 99.8 | 0.1% | 0.1% |

After frames: spawn ≥230 1.7%, ≤20 13.8%; shoes ≥230 0.3%; mine mouth ≤20 37.4%; dark tier ≤20
45.1% (≥245 0.9% is the seam crystal); night sign ≥230 1.8%. No blown-out whites; the sign board
stays bright as in pass 1; gems and seam crystals stay bright; caves and mine stay dark.

States in Play: spawn `atmoDen=0.35 haze=3.00`; mine mouth and dark tier `clock=19.00 bright=0.28
atmoDen=0.30 haze=1.60 cave=LightZone_Mine`; town-after-cave `atmoDen=0.35 haze=3.00 cave=nil`;
night sign `clock=20.00 bright=1.00 atmoDen=0.34 haze=3.40`.

## Checks

- `python3 -m unittest scripts.test.test_blocky_look scripts.test.test_blocky_body`: OK.
- All `test_light_pass2_round*.py`: OK.
- With the `main` skip marks bypassed (those test classes are skipped on `main` as superseded):
  `test_mine_light`, `test_day_cycle`, `test_light_pass2_round6`, and the pass 2 pins in
  `test_light_mood` pass. 13 failures remain in `test_light_mood` / `test_day_cycle` on code this
  pass did not touch (`CreatureSkin` map parity, `DeepWell` pulse brightness, palette luma, ZoneLight
  string pins) — pre-existing on `main`.
- BETA/map copies of `CaveLight` and `VillageCavern` carry the same pass 2 values.

## What is left for pass 3

- The saved-place dark-tier seam **crystal part** still reads green even with the sage lamp
  (`168,178,172`); the walls are neutral now, but the crystal body in the saved place needs its own
  colour edit or a `lightSeams` colour write so the seam itself is sage too.
- The "Black Jeans" shoes read light tan/orange in noon light (0.2% ≥245); if that is too bright,
  pick different pants or accept.
- Spawn still shows the "Mica Vale" card panel in the frame (it is another GUI, not `GirlCards`); no
  brightness fault, only a frame note.
- Other lighting files on `main` have moved ahead of the scripts in the place since pass 1 (other
  lanes); only the four pass 2 files were pushed here.
- Final pass 3: check the remaining spots (vault, deep hall, hollow rings, lost meridian portal,
  NPC faces) and the full walk-around after the brightness passes.
