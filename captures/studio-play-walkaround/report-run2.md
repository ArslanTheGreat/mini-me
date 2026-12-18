# Studio Play map walk-around — run 2 addendum (2026-12-18, TahaLaptop)

Place `102583151469622` (BETA), real Studio Play through the local bridge (`http://127.0.0.1:8788`,
token localfix). No save, no publish. BETA stays saved v828, published v681. Frames in `run2/`.

This run follows the pass 3 lighting fixes. It checked the geometry and HUD faults from the first
report (`report.md`) and fixed the editable ones in local code, then re-checked them in Play.

## Fixed and checked in Play

| Fault | Fix (BETA + map) | Play proof |
| --- | --- | --- |
| Trail rail block on the mine walkway | `VillageCavern` west `Walkway rail` now has a 4-stud opening at z ~865.5 and skips the posts in that gap (east rail unchanged) | Walk `4348,3.2,866 -> 4359.1,866.1`, then north to `4359.9,3.1,874.2` at the mouth (`w-trail-walkway.jpg`) |
| Great Tree landing floating, climb unreachable | `GreatTreeRoute` adds `stairZ(4104, 0, 800, baseY, zLine + 2.6, 3.2)` from the street up to the landing step | Walk `4104,1,801 -> 4104,15.6,786.7` on the landing and climb (`w-tree-stairs.jpg`) |
| Missing ground mine-mouth sign | `VillageCavern.buildMouth` adds a non-colliding `Mine sign` board (wood, cream text) reading **MINE** at `4360,7.1,869.8` with a SurfaceGui | Frame `p3-mine-mouth.jpg` in the pass 3 folder shows the sign over the opening |
| RushHud overlaps quest panel and FIELD GUIDE | `RushHud` announcement line y 302 -> 352, carry line y 384 -> 400; old pin in `test_map_pass8_round19` updated | Live `RushLine y=352 CarryLine y=400` |
| Dark-tier seam crystal green | `VillageCavern.lightSeams` recolours Core / Crack glow / Shard to the tier seam colour | Live core and glow `168,178,172`, frame `p3-dark-tier.jpg` |
| Jump to night with stars in caves | `ZoneLight` now sets `HG_DarkZone = true`; `UndergroundLight` no longer writes `ClockTime` | Mine mouth and vault stay `clock=8.98` day with `bright 0.28 / 0.22`, `dark=true` |

## Spots walked / checked this run

Spawn and shoes, mine mouth, mine walkway trail, dark tier (y -73), vault, deep hall
(`4095,-77,600`, DeepHall preset `bright 0.42`), hollow rings (`3441,46,562`, surface), Lost
Meridian portal (`4022,5,816` prompt visible), NPC faces (Nell, Ida, Marlow — blocky bodies with
faces and name tags shown), and the Ring Gate area (`4140,6,761`, day sky surface).

## New fault found in Play

- **Dark-tier seam now refuses the Wood pick:** at `Seam_dark_1` (Grade III) with the starter pick,
  E gives the toast "This seam needs a Stone Pickaxe." (main's pickaxe progression tier gate). This
  is the intended tier gate, but it means the old Grade III card + 0 Shards fault could not be
  reproduced here without a Stone Pickaxe. Source check: `PhysicalMining.popCore` now takes the
  core grade from the seam's own `Grade` attribute (III), not a random/default grade. **Owed:** one
  Play check of a Grade III break with a Stone Pickaxe to confirm the card says Grade III and
  Shards pay out.
- **HUD NEXT header:** in the dark tier the header now reads `DARK BASALT 0/10`, so the stale
  `TIMBER WORKINGS 0/11` header from run 1 was not seen. The Lost Meridian no-count header was not
  rechecked.
- **HUD card overlap (Boofy-owned GUI):** the Mica Vale companion card still covers the right side
  of the FOLLOW THE BEAMS board at spawn (`p3-spawn.jpg`). Logged on `BOARD-BOOFY.md`; no Boofy
  file was edited.
- **Bright spots left:** pale stone around spawn/noon is still very bright in places; one hot white
  plaque/crystal on the dark-tier wall reads blown out (`p3-dark-tier.jpg`).

## Still open from run 1 (not closed here)

- Ring Gate of the Deep `DescendPrompt` (`PortalVeil_Top`): prompt exists and is enabled, but its
  trigger was not re-tested with an E press this run. Still needs a real Play check.
- Lost Meridian return save failure is a local Studio DataStore failure (environment limit), not a
  prompt fault.
- NPC talk header raw model name, mouse-tap talk, shopkeeper prompt overlap: not re-tested.
- 320 px phone view: layout numbers only, no real device viewport.
