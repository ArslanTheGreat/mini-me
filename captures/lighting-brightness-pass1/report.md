# Lighting brightness pass 1 of 3 — whites, neon, lights, signs, R6 clothing

Date: 18 Dec 2026. Place: open BETA place `102583151469622` in Studio (Edit + Play).
No save, no publish. One Play session for BEFORE and one for AFTER, same spots and held hours
(`workspace:SetAttribute("HG_HoldHour", 12.0)` for spawn / mine mouth / dark tier,
`20.0` for the night sign), camera override `screen_capture(camera_position, look_at_position)`.
The deep-well card chip / reveal were hidden for the AFTER spawn frame (HUD overlay, not lighting).

## What changed

### Place scripts pushed (Edit, source verified equal to repo)

Pushed from `projects/hidden-gems-beta/src` (and the two map copies) into the place:
`DayCycle` (lat 52, env 0.20/0.14, noon den 0.35 haze 3.0), new `MoodLight` (runtime tone/cap pass),
`AreaLight`, `WorldPaint`, `RusticLook`, `VillageCavern`, `Claim`, `TownDresser`, `VaultDress`,
`MineLife`, `RusticFinish`, `ZoneLight`, `TravelDoors`, `People`, `TownFolk`, `CastRigs`,
`ItemVisuals`, `OreBreak`, `CaveLight`, `BlockyLook`, `WorldMotion`, `UndergroundLight`,
`MineLifeClient`, `QualityClient`. Place is no longer behind the repo on lighting.

### Saved place parts and lights (Edit, plain colour and light values)

Same rule as MoodLight, applied to the saved place in Edit (no new effects, no rewrite):

- 6,154 parts above luma 0.60 scaled down to 0.60 keeping hue (gems, shards, effects, crystals,
  beams, glow parts stay bright; characters skipped except `BubbleBoard` and `Lantern`).
- 292 Neon parts -> Glass (only the allowlisted gem/effect Neon stays).
- 376 lights capped: Brightness > 1.6 -> 1.6, Range > 40 -> 40 (270 hot lights, 106 long lights;
  max Brightness was 2.60, max Range 120).
- Saved `Lighting` set to the DayCycle noon key: ClockTime 12, Brightness 1.12, Ambient 64,60,58,
  OutdoorAmbient 118,108,98, Exposure 0, FogEnd 1200, Atmosphere density 0.35 haze 3.0,
  GeographicLatitude 52, EnvironmentDiffuseScale 0.20, EnvironmentSpecularScale 0.14.

Saved place before -> after: bright parts (luma >= 0.75) 3,254 -> 0; Neon 541 -> 249; hot lights
270 -> 0; long lights 106 -> 0; max luma 1.00 -> 0.60; max brightness 2.60 -> 1.60; max range
120 -> 40. In Play, MoodLight reported `HG_MoodLight=true, HG_MoodParts=91, HG_MoodNeon=27,
HG_MoodLights=273, HG_MoodErrors=0` (parts built at runtime by the scripts).

### Repo edits in this pass (BETA + map copies)

- `CaveLight.luau` (BETA + map `Shared/CaveLight.luau`): LightZone_Mine brightness 0.45 -> 0.28,
  ambient 34,34,42 -> 22,22,28, outdoor 30,30,38 -> 18,18,24, clock 14.0 -> 19.0 (dusk sky at the
  mouth), atmosphere density 0.20 -> 0.30, haze 0.55 -> 1.6; Vault brightness 0.30 -> 0.22,
  clock 15.0 -> 19.0, density 0.26 -> 0.34, haze 0.60 -> 1.8; DeepHall brightness 0.80 -> 0.55,
  clock 14.5 -> 18.5, density 0.15 -> 0.28, haze 0.45 -> 1.4.
- `VillageCavern.luau` (BETA + map copy): timber seam lamp 1.1/20 -> 0.9/16; dark tier seam lamp
  1.5/22 -> 0.8/14 (the green seam light washed the dark-tier walls); vault 1.5/22 -> 1.0/16;
  stair lantern 1.0/22 -> 0.8/18; mouth crest light 1.2/40 -> 0.8/24; mouth lamp 1.1/34 -> 0.8/24.
- `BlockyLook.luau` (BETA): `shirtAssetId` and `pantsAssetId` 122826810369690 / 8844410314 -> 0.
  The catalog classic clothes (white T-shirt front, white cuffs, white shoes) cannot be recoloured
  with a plain Color3, so both slots stay blank and the stock R6 body keeps its plain dark
  StarterCharacter colours with no white clothing part. `BlockyBody` unchanged.
- Tests updated to the new pins: `test_blocky_look.py`, `test_day_cycle.py`, `test_mine_light.py`,
  `test_light_pass2_round6.py`, `test_light_mood.py`.
- Docs: `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` notes the blank slots and keeps the two
  catalog items as history.

## Before / after frames and numbers

Frames in this folder: `before-spawn.jpg` / `after-spawn.jpg`, `before-minemouth.jpg` /
`after-minemouth.jpg`, `before-darktier.jpg` / `after-darktier.jpg`,
`before-sign-night.jpg` / `after-sign-night.jpg` (night sign = the white NPC speech-bubble sign
at the plaza, the one that blew out in the walk-around `f35`; `after-sign-night` is the same spot).

Mean luma and share of pixels at 245 or higher (RGB -> luma 0.2126R + 0.7152G + 0.0722B, 2 px step):

| Spot | Before mean | Before >= 245 | After mean | After >= 245 |
| --- | --- | --- | --- | --- |
| Spawn, day (hold 12.0) | 172.8 | 24.8% | 131.1 | 0.9% |
| Mine mouth, day (hold 12.0) | 171.3 | 21.5% | 102.3 | 0.1% |
| Dark tier (hold 12.0) | 219.2 | 38.4% | 78.2 | 0.9% |
| Night sign (hold 20.0) | 118.5 | 2.8% | 103.4 | 0.1% |

What the frames show:

- Spawn: the FOLLOW THE BEAMS board is cream (160,152,136) instead of blown-out white, the white
  cube is cream, ground and plaza come down; the sky is still a clear blue at noon.
- Mine mouth: the dark tier preset now applies at the mouth (clock 19.0, brightness 0.28, haze
  1.6): night sky, warm amber stone, no white; the frame is darker than before by 69 mean luma.
- Dark tier: dark green-brown slate walls, the seam crystal still glows (gem, allowed); mean 78.2.
- Night sign: the speech bubbles are cream, no blown-out white (>= 245 2.8% -> 0.1%); the plaza
  ground and NPC clothes still read fairly light at night (mean 103.4).
- R6 player: character now has no Shirt/Pants (blank slots), body parts plain black, no white
  shoes or white T-shirt.

## Checks run

- `py -3 -m unittest` focused lighting and look tests: `test_blocky_look`, `test_blocky_body`,
  `test_light_mood`, `test_mine_light`, `test_day_cycle`, `test_map_pass11_round1` — 84 tests OK;
  `test_light_pass2_round1`..`round20` — 68 tests OK; after the CaveLight/VillageCavern retune:
  `test_day_cycle`, `test_mine_light`, `test_light_mood`, `test_light_pass2_round6/7/1/20` — 83 OK.
- Play probe: MoodLight 0 errors; client Lighting at noon bright 1.12, ambient 0.25,0.24,0.23,
  atmo den 0.35 haze 3.0, geo 52; dark tier bright 0.28, atmo den 0.30 haze 1.6.
- Verified pushed script sources in the place equal the repo files (24 + 2 + 1 files).

## What is left for pass 2

1. Spawn still reads bright: noon sky is clear blue (Atmosphere/ClockTime noon key) and the plaza
   floor / pale stone parts are at the 0.60 luma cap but still light under the sun. Push the noon
   key (brightness 1.12, ambient, outdoor, atmosphere density/colour) lower and/or darken the
   ground/stone palette below 0.60 (e.g. StreetFloor, Dais, SpawnCollar, PavingSlab, PlazaInlay).
2. A white-glowing lamp glass/prop right of the spawn (right edge of `after-spawn.jpg`) and other
   "glow/flame" allowlisted lamp parts stay bright white; pass 2 should treat lamp glass and
   flame effects as lamps (tone + Glass), not as gems.
3. Night plaza ground and NPC clothing still read light (night mean 103.4); night key brightness
   1.00 / outdoor ambient 98,82,82 could go lower, or NPC shirt colours (cream) could be muted.
4. Surface atmosphere is not restored after leaving a cave: `UndergroundLight.leave()` fades
   Lighting back but leaves Atmosphere at the cave preset values (after the mine, the town air
   stayed at den 0.30 / haze 1.6 instead of the noon 0.35 / 3.0). Pre-existing; fix in pass 2 so
   the surface haze returns.
5. The mine mouth spot now falls inside the mine zone box (CaveLight.measure with 2-stud slack),
   so it uses the cave preset; confirm that is intended for the whole mouth threshold.
6. Gem Core / DeepLampGlow Neon parts and the green seam lamp tint the dark tier walls green
   (mean 78.2 is dark, but the wall reads green); pass 2 can choose a less saturated seam colour.
7. `BlockyLook` blank slots remove the white T-shirt/shoes but also the jacket look; if a dark
   jacket/pants look is wanted, pick dark classic assets (no white areas) and update the doc/test.
