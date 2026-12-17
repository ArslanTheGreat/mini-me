> Raw read-only Studio scan output from BETA place 102583151469622, version 755, read at 16 Dec 2026.

# Live BETA girls, abilities, ultimates, gear and Boofy audit

Read-only audit of the LIVE BETA place in Studio. No save, no publish, no lock change, no repo file edit.

- Place: `HidDen Gems [BETA]`, PlaceId `102583151469622`, GameId/universe `10783977372`, PlaceVersion `755`.
- Studio mode: `Edit`; no Play session; SAVE-LOCK holder `none` since `2026-12-16 22:14 UTC` (round 7 lock note at 21:37 UTC untouched).
- Live scripts scanned: 239 total across ServerScriptService, ServerStorage, ReplicatedStorage, StarterPlayer, Workspace; 206 active + 33 retired under `ServerStorage.HG_Retired`.
- Clean Studio read obtained: yes. All data below is from live `Source` text, not from the repo.

## 1. Live girl roster

### 1.1 `ReplicatedStorage.Shared.Roster` — 43 girls

Source: `ReplicatedStorage.Shared.Roster` (ModuleScript, 22,739 chars). Counts: Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18. Roster has no `mining` field and no `ABILITY_PLAN` field.

| # | id | name | family | rarity | rank | level | bondMax | cut/fight bond | role | ability text | zone | slot | art id (`CardArtIds`) |
|---:|---|---|---|---|---|---:|---:|---|---|---|---|---:|---|
| 1 | `sable` | Sable Vane | Umbra | Prism | S | 9 | 120 | 5/5 | light-bearer | Nightglass: bends the lamp light so seams show through rock. | deep | 1 | none |
| 2 | `orla` | Orla Quill | Radiant | Prism | S | 9 | 120 | 5/5 | healer | Dawn Quill: mends the party every time a seam is cut. | tree | 1 | none |
| 3 | `ines` | Ines Marrow | Ember | Radiant | A | 7 | 100 | 10/10 | cutter | Hot Chisel: every third cut splits two seams. | deep | 2 | 130185511675833 |
| 4 | `brannoc` | Brannoc Wisp | Gale | Radiant | A | 7 | 100 | 10/10 | scout | Long Sight: the next find glows through walls. | tree | 2 | none |
| 5 | `ysolde` | Ysolde Fen | Verdant | Radiant | A | 7 | 100 | 10/10 | healer | Root Tonic: a cut taken in a fight heals you. | cave | 1 | 123314107224581 |
| 6 | `corin` | Corin Slate | Tide | Radiant | A | 7 | 100 | 10/10 | guard | Tide Wall: one hit a minute is turned away. | cave | 2 | 81817077565997 |
| 7 | `wrenna` | Wrenna Pike | Tide | Lustrous | B | 5 | 80 | 15/10 | scout | Quick Ear: creatures show on the map sooner. | street | 1 | none |
| 8 | `cass` | Cass Loom | Ember | Lustrous | B | 5 | 80 | 15/10 | hauler | Full Sack: carry twelve more shards before you slow. | street | 2 | 122953682731860 |
| 9 | `nell` | Nell Farrow | Verdant | Lustrous | B | 5 | 80 | 15/10 | cutter | Green Hand: seams near roots cut faster. | street | 3 | 110031216526243 |
| 10 | `ode` | Ode Ashby | Gale | Lustrous | B | 5 | 80 | 15/10 | scout | Light Step: quiet feet, nothing startles. | tree | 3 | 133236973910940 |
| 11 | `tamsin` | Tamsin Vell | Umbra | Lustrous | B | 5 | 80 | 15/10 | guard | Shade Guard: the dark deals less. | deep | 3 | 100049789273103 |
| 12 | `rook` | Rook Halloway | Radiant | Lustrous | B | 5 | 80 | 15/10 | light-bearer | Lamp Hand: your lamp reaches further. | cave | 3 | 118677789009542 |
| 13 | `mira` | Mira Sedge | Tide | Lustrous | B | 5 | 80 | 15/10 | healer | Salt Cloth: bandages work in the wet. | street | 4 | 113933830637031 |
| 14 | `pippa` | Pippa Posy | Radiant | Polished | C | 3 | 60 | 20/15 | guard | Brave Stand: fights give more bond. | cutting | 1 | none |
| 15 | `bess` | Bess Crag | Ember | Polished | C | 3 | 60 | 20/15 | cutter | Sure Blow: a missed swing still chips. | plaza | 1 | none |
| 16 | `ivo` | Ivo Penn | Tide | Polished | C | 3 | 60 | 20/15 | guard | Brace: stands against a shove. | plaza | 2 | 121942066983336 |
| 17 | `lune` | Lune Mock | Verdant | Polished | C | 3 | 60 | 20/15 | hauler | Soft Fall: dropped ore never scatters. | plaza | 3 | none |
| 18 | `sera` | Sera Thistle | Gale | Polished | C | 3 | 60 | 20/15 | scout | Wind Read: cave air warns of a drop. | tree | 4 | 113622272405141 |
| 19 | `odile` | Odile Nett | Umbra | Polished | C | 3 | 60 | 20/15 | cutter | Quiet Cut: a cut makes no sound. | deep | 4 | 135088901460084 |
| 20 | `fen` | Fen Marlowe | Radiant | Polished | C | 3 | 60 | 20/15 | healer | Warm Cup: rest heals a little more. | cave | 4 | none |
| 21 | `greta` | Greta Sorrel | Ember | Polished | C | 3 | 60 | 20/15 | hauler | Iron Back: the sack sits lighter. | plaza | 4 | none |
| 22 | `pip` | Pip Wexley | Tide | Polished | C | 3 | 60 | 20/15 | scout | Low Tide: shallow water never slows you. | street | 5 | 70724442186023 |
| 23 | `anwe` | Anwe Hatch | Verdant | Polished | C | 3 | 60 | 20/15 | guard | Bark Skin: thorns do not bite. | plaza | 5 | 92831939000831 |
| 24 | `dora` | Dora Penry | Gale | Polished | C | 3 | 60 | 20/15 | hauler | Tall Stack: carries a second crate. | tree | 5 | 75376769680797 |
| 25 | `tove` | Tove Sandry | Radiant | Polished | C | 3 | 60 | 20/15 | cutter | Clean Break: seams open on the second swing. | cutting | 2 | 107511194210061 |
| 26 | `mica` | Mica Vale | Verdant | Rough | D | 1 | 40 | 25/20 | cutter | Steady Hand: the first cut of the day is clean. | cutting | 3 | 90345925998487 |
| 27 | `tavi` | Tavi Flint | Ember | Rough | D | 1 | 40 | 25/20 | cutter | Flint Spark: a spark shows the next seam. | cutting | 4 | none |
| 28 | `hild` | Hild Fenwick | Ember | Rough | D | 1 | 40 | 25/20 | hauler | Sure Grip: picks do not slip. | street | 6 | none |
| 29 | `mara` | Mara Copp | Tide | Rough | D | 1 | 40 | 25/20 | cutter | Wet Stone: cuts in the wet still land. | street | 7 | none |
| 30 | `nan` | Nan Sill | Verdant | Rough | D | 1 | 40 | 25/20 | hauler | Moss Pack: the sack never snags. | cave | 5 | 140151384712394 |
| 31 | `tobit` | Tobit Rye | Gale | Rough | D | 1 | 40 | 25/20 | guard | Watch: you see a fight coming. | cave | 6 | 72871750628642 |
| 32 | `elska` | Elska Dimm | Umbra | Rough | D | 1 | 40 | 25/20 | hauler | Dark Eyes: you carry on in the dark. | deep | 5 | 135974338535980 |
| 33 | `wren` | Wren Stub | Radiant | Rough | D | 1 | 40 | 25/20 | scout | Small Light: a stub lamp that never dies. | cave | 7 | none |
| 34 | `kit` | Kit Tolley | Ember | Rough | D | 1 | 40 | 25/20 | scout | Cinder Trail: marks the way back. | street | 8 | 77982089184820 |
| 35 | `sook` | Sook Fern | Tide | Rough | D | 1 | 40 | 25/20 | healer | Cool Cloth: stops a small bleed. | street | 9 | none |
| 36 | `bree` | Bree Odam | Verdant | Rough | D | 1 | 40 | 25/20 | scout | Hedge Path: finds the short way. | cave | 8 | 116946360370612 |
| 37 | `coby` | Coby Hobb | Gale | Rough | D | 1 | 40 | 25/20 | hauler | Even Load: two sacks, one trip. | plaza | 6 | none |
| 38 | `lyn` | Lyn Sallow | Umbra | Rough | D | 1 | 40 | 25/20 | guard | Low Guard: takes a bump. | deep | 6 | none |
| 39 | `peg` | Peg Doss | Radiant | Rough | D | 1 | 40 | 25/20 | hauler | Bright Load: ore glints in the sack. | plaza | 7 | none |
| 40 | `letty` | Letty Brim | Ember | Rough | D | 1 | 40 | 25/20 | guard | Hearth Guard: stands near the fire. | street | 10 | none |
| 41 | `ria` | Ria Tull | Tide | Rough | D | 1 | 40 | 25/20 | guard | Wave Step: never slips on wet rock. | street | 11 | none |
| 42 | `june` | June Moss | Verdant | Rough | D | 1 | 40 | 25/20 | cutter | Root Cut: seams under roots open. | cutting | 5 | none |
| 43 | `ede` | Ede Prowse | Gale | Rough | D | 1 | 40 | 25/20 | cutter | Thin Edge: cuts small seams fast. | tree | 6 | none |

Roster families: Ember, Tide, Verdant, Gale, Umbra, Radiant. Zones all `built=true`: street, plaza, cutting, cave, deep, tree. Roster comment says "Adding a 44th is one line in ROWS".

### 1.2 `ReplicatedStorage.Shared.GemkinData` — 6 families and 3 starters

Source: `ReplicatedStorage.Shared.GemkinData` (ModuleScript, 3,379 chars). Text, colours and card ids only; no model. Starter ids `miner` and `fighter` match `DeepWell.GIRLS`; `tavi` has `model=false`.

| id | name | family | grade | cardFull | cardFace | model | mood |
|---|---|---|---|---:|---:|---|---|
| `miner` | Mica Vale | Verdant | A (PROPOSED) | 136479811434286 | 130878102501568 | world model via DeepWell | quiet, watches you before she trusts you |
| `fighter` | Pippa Posy | Radiant | A (PROPOSED) | 92382036670473 | 84652587344688 | world model via DeepWell | bright, chatty, delighted by everything |
| `tavi` | Tavi Flint | Ember | B (PROPOSED) | 127242001315149 | 98394842335483 | `false` (no model, no gear yet) | sharp, dry, quick to laugh |

Families: Ember, Tide, Verdant, Gale, Umbra, Radiant. Starter greetings/guides are in the live file; no ability numbers are in GemkinData.

### 1.3 `ReplicatedStorage.Shared.GemkinMining` — 50-girl mining table (live-only)

Source: `ReplicatedStorage.Shared.GemkinMining` (ModuleScript, 14,637 chars). Comment: "Round 1 audit: full 50-girl mining table, moved from a retired ServerStorage probe." It has 43 Roster ids plus 7 extra ids: `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`. Each row has tier 1..5, rarity (Common/Uncommon/Rare/Epic/Legendary/Mythical/Diamond), mineral, role, level 1, stats Power/Speed/Luck/Endurance, total, personality, and two abilities (name, type passive/triggered/conditional, quality 1..20, bonusPercent, effect, offline flag).

| id | in Roster? | tier | rarity | mineral | role | Power | Speed | Luck | Endurance | total | personality | ability 1 (type, q, %, effect, offline) | ability 2 (type, q, %, effect, offline) |
|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| `sable` | yes | 5 | Diamond | Amethyst | surveying | 503 | 551 | 958 | 384 | 2396 | Counts echoes on her fingers. | Nightglass (conditional, q10, +105%, rare finds in unlit seams, offline=true) | Violet Lens (passive, q7, +37%, survey range, offline=false) |
| `orla` | yes | 5 | Mythical | Heliodor | support | 583 | 760 | 431 | 760 | 2534 | Leaves a warm lantern by every bunk. | Dawn Quill (conditional, q13, +96%, crew progress at dawn, offline=true) | First Light (passive, q12, +38%, crew progress, offline=true) |
| `ines` | yes | 4 | Legendary | Garnet | multiplication | 342 | 120 | 315 | 148 | 925 | Taps out a waltz before each shift. | Hot Chisel (triggered, q16, +79%, extra chips on every third cut, offline=true) | Kiln Song (passive, q17, +36%, chip yield, offline=true) |
| `brannoc` | yes | 4 | Mythical | Celestine | exploration | 218 | 436 | 278 | 278 | 1210 | Races her shadow to each new marker. | Long Sight (conditional, q19, +117%, survey range on unmapped routes, offline=false) | Cloud Line (passive, q8, +32%, mapping speed, offline=false) |
| `ysolde` | yes | 3 | Epic | Epidote | endurance | 102 | 70 | 43 | 176 | 391 | Names the sprouts in her lunch tin. | Root Tonic (conditional, q11, +44%, full efficiency time near roots, offline=true) | Sap Reserve (passive, q13, +24%, full efficiency time, offline=true) |
| `corin` | yes | 3 | Legendary | Kyanite | preservation | 83 | 74 | 124 | 132 | 413 | Checks the pack seals twice. | Tide Wall (conditional, q14, +74%, intact yield in flooded shafts, offline=true) | Blue Brace (passive, q18, +38%, intact yield, offline=true) |
| `wrenna` | yes | 2 | Rare | Apatite | surveying | 35 | 38 | 66 | 26 | 165 | Knows each tunnel by its drip. | Quick Ear (conditional, q17, +36%, survey range near running water, offline=false) | Ripple Map (passive, q9, +13%, survey range, offline=false) |
| `cass` | yes | 2 | Epic | Pyrope | transport | 56 | 47 | 14 | 58 | 175 | Always has room for one more sample. | Full Sack (conditional, q20, +60%, haul speed above half capacity, offline=true) | Sling Knot (passive, q14, +25%, haul speed, offline=true) |
| `nell` | yes | 2 | Rare | Peridot | excavation | 72 | 33 | 15 | 31 | 151 | Wishes good morning to the roots. | Green Hand (conditional, q12, +30%, progress under roots, offline=true) | Leaf Wedge (passive, q19, +19%, progress, offline=true) |
| `ode` | yes | 3 | Uncommon | Selenite | exploration | 53 | 107 | 68 | 68 | 296 | Whistles only on the way home. | Light Step (conditional, q15, +21%, mapping speed on narrow ledges, offline=false) | Breeze Mark (passive, q10, +9%, mapping speed, offline=false) |
| `tamsin` | yes | 4 | Rare | Onyx | endurance | 196 | 136 | 83 | 339 | 754 | Prefers the last watch and cold tea. | Shade Guard (conditional, q18, +38%, full efficiency time in darkness, offline=true) | Velvet Rest (passive, q15, +17%, full efficiency time, offline=true) |
| `rook` | yes | 2 | Legendary | Citrine | prospecting | 34 | 34 | 87 | 26 | 181 | Polishes the lamp before her boots. | Lamp Hand (conditional, q10, +63%, rare finds in lamplight, offline=true) | Honey Glow (passive, q20, +40%, rare find chance, offline=true) |
| `mira` | yes | 2 | Uncommon | Halite | refinement | 28 | 41 | 44 | 20 | 133 | Folds each cloth into a tiny boat. | Salt Cloth (conditional, q13, +20%, clean yield from brine, offline=true) | Fine Rinse (passive, q11, +9%, clean yield, offline=true) |
| `pippa` | yes | 1 | Rare | Sunstone | support | 17 | 22 | 12 | 22 | 73 | Talks through every shower of sparks. | Spark Chorus (conditional, q16, +35%, crew progress on paired cuts, offline=true) | Good Cheer (passive, q16, +18%, crew progress, offline=true) |
| `bess` | yes | 1 | Uncommon | Hematite | excavation | 32 | 15 | 7 | 12 | 66 | Laughs loudest at her own mistakes. | Sure Blow (conditional, q19, +24%, progress on cracked seams, offline=true) | Red Heel (passive, q7, +7%, progress, offline=true) |
| `ivo` | yes | 2 | Common | Sodalite | preservation | 21 | 22 | 36 | 38 | 117 | Keeps a tidy ledger of close calls. | Brace (conditional, q11, +11%, intact yield from loose shale, offline=true) | Firm Set (passive, q12, +6%, intact yield, offline=true) |
| `lune` | yes | 1 | Epic | Moonstone | preservation | 17 | 17 | 25 | 28 | 87 | Catches falling leaves for luck. | Soft Fall (conditional, q14, +50%, intact yield on steep slopes, offline=true) | Down Lining (passive, q17, +27%, intact yield, offline=true) |
| `sera` | yes | 3 | Rare | Lepidolite | surveying | 83 | 80 | 141 | 58 | 362 | Can tell a draft from a sigh. | Wind Read (conditional, q17, +36%, survey range in open vents, offline=false) | Air Trace (passive, q8, +13%, survey range, offline=false) |
| `odile` | yes | 4 | Uncommon | Smoky Quartz | precision | 183 | 195 | 151 | 101 | 630 | Hums so quietly only her lamp knows. | Quiet Cut (conditional, q20, +25%, clean cuts on brittle crystals, offline=true) | Silk Edge (passive, q13, +10%, clean cut chance, offline=true) |
| `fen` | yes | 2 | Uncommon | Golden Beryl | support | 29 | 37 | 21 | 37 | 124 | Packs a spare cup for a stranger. | Warm Cup (triggered, q12, +19%, crew stamina after a break, offline=false) | Tea Round (passive, q18, +11%, crew progress, offline=true) |
| `greta` | yes | 1 | Common | Magnetite | transport | 18 | 14 | 5 | 18 | 55 | Insists the uphill path is shorter. | Iron Back (conditional, q15, +13%, capacity for iron ore, offline=true) | Broad Strap (passive, q9, +5%, haul speed, offline=true) |
| `pip` | yes | 1 | Uncommon | Aquamarine | adaptation | 16 | 20 | 11 | 15 | 62 | Times her jokes to the tide. | Low Tide (conditional, q18, +24%, progress in shallows, offline=true) | Foam Step (passive, q14, +10%, progress, offline=true) |
| `anwe` | yes | 2 | Common | Serpentine | endurance | 28 | 19 | 12 | 49 | 108 | Keeps a pressed fern in her cap. | Bark Wrap (conditional, q10, +10%, full efficiency time in tangled roots, offline=true) | Green Rest (passive, q19, +8%, full efficiency time, offline=true) |
| `dora` | yes | 3 | Epic | Barite | transport | 131 | 99 | 36 | 130 | 396 | Stacks lunch boxes by weight. | Tall Stack (conditional, q13, +48%, capacity for boxed crystals, offline=true) | Level Load (passive, q10, +21%, haul speed, offline=true) |
| `tove` | yes | 2 | Rare | Topaz | transformation | 34 | 25 | 63 | 32 | 154 | Saves every offcut in a numbered jar. | Clean Break (triggered, q16, +35%, dust conversion yield on second passes, offline=true) | Gold Sieve (passive, q15, +17%, dust conversion yield, offline=true) |
| `mica` | yes | 1 | Common | Mica | precision | 17 | 18 | 12 | 9 | 56 | Listens to the moss before she speaks. | Steady Hand (triggered, q19, +15%, clean cuts on the first seam each day, offline=true) | Thin Sheet (passive, q20, +8%, clean cut chance, offline=true) |
| `tavi` | yes | 1 | Common | Flint | prospecting | 10 | 10 | 25 | 8 | 53 | Has a dry joke ready for every delay. | Flint Spark (conditional, q11, +11%, rare finds on fresh faces, offline=true) | Ember Fleck (passive, q11, +6%, rare find chance, offline=true) |
| `hild` | yes | 1 | Common | Cuprite | excavation | 23 | 12 | 6 | 9 | 50 | Never lends out her lucky gloves. | Sure Grip (conditional, q14, +12%, progress on slick rock, offline=true) | Palm Fit (passive, q16, +7%, progress, offline=true) |
| `mara` | yes | 1 | Uncommon | Chrysocolla | adaptation | 18 | 22 | 10 | 16 | 66 | Collects rain in chipped blue mugs. | Wet Stone (conditional, q17, +23%, progress on dripping seams, offline=true) | Pool Rhythm (passive, q7, +7%, progress, offline=true) |
| `nan` | yes | 2 | Common | Malachite | transport | 38 | 29 | 10 | 38 | 115 | Mends torn straps with green thread. | Moss Pack (conditional, q20, +15%, haul speed in low tunnels, offline=true) | Soft Sling (passive, q12, +6%, haul speed, offline=true) |
| `tobit` | yes | 2 | Uncommon | Gypsum | surveying | 26 | 29 | 50 | 19 | 124 | Sketches each bend as a little bird. | Watch (conditional, q12, +19%, survey range at forks, offline=false) | Chalk Arrow (passive, q17, +11%, survey range, offline=false) |
| `elska` | yes | 3 | Common | Black Spinel | prospecting | 47 | 55 | 124 | 37 | 263 | Can pick out a familiar footfall in the dark. | Dark Eyes (conditional, q15, +13%, rare finds after dusk, offline=true) | Black Gleam (passive, q8, +5%, rare find chance, offline=true) |
| `wren` | yes | 1 | Common | Calcite | support | 12 | 15 | 9 | 16 | 52 | Saves the last wick for a friend. | Small Light (conditional, q18, +14%, crew progress near a lantern, offline=true) | Wick Trim (passive, q13, +6%, crew progress, offline=true) |
| `kit` | yes | 1 | Uncommon | Carnelian | exploration | 11 | 21 | 14 | 13 | 59 | Draws smiling faces on trail signs. | Cinder Trail (conditional, q10, +18%, mapping speed on return trips, offline=false) | Coal Mark (passive, q18, +11%, mapping speed, offline=false) |
| `sook` | yes | 1 | Common | Turquoise | preservation | 10 | 11 | 16 | 17 | 54 | Wraps even the smallest chip with care. | Cool Cloth (conditional, q13, +12%, intact yield from hot seams, offline=true) | Mist Wrap (passive, q9, +5%, intact yield, offline=true) |
| `bree` | yes | 2 | Rare | Jade | exploration | 31 | 54 | 34 | 35 | 154 | Always takes the path with more ferns. | Hedge Path (conditional, q16, +35%, mapping speed in root tunnels, offline=false) | Fern Compass (passive, q14, +16%, mapping speed, offline=false) |
| `coby` | yes | 1 | Common | Dolomite | transport | 17 | 15 | 6 | 18 | 56 | Balances two bags by ear. | Even Load (conditional, q19, +15%, haul speed with paired sacks, offline=true) | Side Buckle (passive, q19, +8%, haul speed, offline=true) |
| `lyn` | yes | 3 | Uncommon | Fluorite | preservation | 55 | 58 | 84 | 92 | 289 | Pockets smooth stones to share later. | Low Cradle (conditional, q11, +18%, intact yield from low seams, offline=true) | Violet Pad (passive, q10, +9%, intact yield, offline=true) |
| `peg` | yes | 1 | Common | Pyrite | refinement | 12 | 15 | 16 | 7 | 50 | Sorts shiny flecks into constellations. | Bright Load (conditional, q14, +12%, clean yield from mixed gravel, offline=true) | Brass Mesh (passive, q15, +7%, clean yield, offline=true) |
| `letty` | yes | 1 | Rare | Fire Opal | transformation | 17 | 13 | 32 | 17 | 79 | Bakes bread in the cooling kiln. | Hearth Bloom (conditional, q17, +36%, dust conversion yield near heat, offline=true) | Kiln Sweep (passive, q20, +20%, dust conversion yield, offline=true) |
| `ria` | yes | 1 | Common | Larimar | adaptation | 14 | 17 | 8 | 14 | 53 | Skips puddles in perfect time. | Wave Step (conditional, q20, +15%, progress on submerged seams, offline=true) | Ebb Beat (passive, q11, +6%, progress, offline=true) |
| `june` | yes | 1 | Uncommon | Moss Agate | excavation | 29 | 13 | 6 | 12 | 60 | Plants a seed at each old dig. | Root Cut (conditional, q12, +19%, progress below moss, offline=true) | Green Notch (passive, q16, +11%, progress, offline=true) |
| `ede` | yes | 2 | Common | Quartz | precision | 35 | 37 | 29 | 19 | 120 | Carves tiny stars into scrap wood. | Thin Edge (conditional, q15, +13%, clean cuts on small seams, offline=true) | Feather Tip (passive, q7, +5%, clean cut chance, offline=true) |
| `roselle` | NO (extra live) | 1 | Uncommon | Quartz | prospecting | 16 | 17 | 21 | 12 | 66 | Keeps a rosehip in her pocket for luck. | Bead Light (conditional, q13, +22%, rare finds on rose quartz faces, offline=true) | Rosehip Charm (passive, q9, +9%, rare find chance, offline=true) |
| `isolde` | NO (extra live) | 2 | Rare | Obsidian | excavation | 54 | 31 | 22 | 61 | 168 | Pulls her gloves tighter before the first swing. | Obsidian Edge (conditional, q17, +38%, progress on glass-hard seams, offline=true) | Ember Grip (passive, q12, +11%, progress, offline=true) |
| `nellmoon` | NO (extra live) | 1 | Rare | Moonstone | surveying | 14 | 21 | 33 | 11 | 79 | Hangs her lantern where the dark is deepest. | Crescent Lantern (conditional, q18, +39%, survey range in total dark, offline=false) | Moon Sheen (passive, q15, +17%, survey range, offline=false) |
| `sakura` | NO (extra live) | 1 | Epic | Rhodonite | preservation | 21 | 24 | 18 | 34 | 97 | Wraps each find twice and labels the paper. | Petal Press (conditional, q19, +56%, intact yield from brittle rose seams, offline=true) | Curator Wrap (passive, q16, +27%, intact yield, offline=true) |
| `oren` | NO (extra live) | 2 | Legendary | Amber | prospecting | 71 | 44 | 63 | 36 | 214 | Knows every pocket of her coat by touch. | Resin Cast (conditional, q18, +84%, rare finds inside fossil seams, offline=true) | Deep Pocket (passive, q14, +33%, rare find chance, offline=true) |
| `vireo` | NO (extra live) | 2 | Mythical | Serpentine | endurance | 62 | 74 | 41 | 82 | 259 | Turns her bangle when she is thinking. | Serpent Scale (conditional, q19, +111%, full efficiency time after a knockdown, offline=true) | Gold Vein (passive, q17, +46%, full efficiency time, offline=true) |
| `halo` | NO (extra live) | 3 | Diamond | Diamond | precision | 198 | 141 | 122 | 177 | 638 | Sets her crown straight, then never moves again. | Diamond Set (conditional, q20, +143%, clean cuts on faceted seams, offline=true) | White Measure (passive, q18, +57%, clean cut chance, offline=true) |

### 1.4 Other live girl references

- `ServerScriptService.BetaServer.DeepWell.GIRLS`: 2 world girls — `miner` Mica Vale (Verdant, role MINER, line "Works the seams. Every seam you break gives one more Shards.") and `fighter` Pippa Posy (Radiant, role FIGHTER, line "Guards the Deep Well. Her weapon stays holstered until the fight pass."). DeepWell also gives Miner +1 Shard on every seam when owned (`addDust`).
- `ReplicatedStorage.Shared.GemkinPools.mapGirls.HollowLanterns`: 3 names not in Roster or GemkinMining — `tamwick` (LanternGrotto, floors 1/2, tier 2, share 0.18), `nessagill` (ColonnadeHall, floor 2, tier 2, share 0.18), `orieltallow` (Shrine, floor 2, tier 3, share 0.18). They are skipped unless the map is `HollowLanterns`; the BETA place map resolves to `Wellmouth` (`Config.economy.oreMap`), so these 3 are inactive here and would warn "not in the Roster" if that map ran.
- `ReplicatedStorage.Shared.CardArtIds`: 22 painted ids. 21 Roster girls have no entry: `sable`, `orla`, `brannoc`, `wrenna`, `pippa`, `bess`, `lune`, `fen`, `greta`, `tavi`, `hild`, `mara`, `wren`, `sook`, `coby`, `lyn`, `peg`, `letty`, `ria`, `june`, `ede`. No art id in CardArtIds is outside Roster.

## 2. Ability, power, ultimate and gear scripts in the live place

### 2.1 Script map

| live path | class | girls / scope | what it does | key numbers |
|---|---|---|---|---|
| `ReplicatedStorage.Shared.Roster` | ModuleScript | 43 Roster girls | Canon roster rows, families, rarities, roles, ability text, colours, zones, bond rates. No mining stats. | 43 girls; Prism 2/Radiant 4/Lustrous 7/Polished 12/Rough 18; bond max 120/100/80/60/40; cut/fight bond 5/5, 10/10, 15/10, 20/15, 25/20 |
| `ReplicatedStorage.Shared.GemkinMining` | ModuleScript | 50 mining girls (43 Roster + 7 extra) | Data table: tier, rarity, mineral, role, Power/Speed/Luck/Endurance, total, personality, 2 abilities each (100 abilities). | 50 rows; 100 abilities; quality 1..20; bonusPercent 5..143; offline true/false |
| `ServerScriptService.GemkinMine` | ModuleScript | All girls with `Roster.byId[id].mining` (currently none, see wiring gap) | The one ability runner and stat-to-result module: stats, level multiplier, swing damage, swing cycle, ability bonus, rare chance, idle work, cuts text. | progressFactor 0.05887; cycleSeconds 0.58; speedWeight 0.5; tierReference {20,40,80,160,320}; luckK {50,100,200,400,800}; qualityMax 20; percentDivisor 100; enduranceFullSeconds 12; enduranceFadeSeconds 10; enduranceFloor 0.80; level anchors 1→1.00, 50→1.64, 100→2.50; hitInterval 0.4 |
| `ReplicatedStorage.Shared.GemkinPools` | ModuleScript | 12 open rows, 43 Roster girls; 3 HollowLanterns map girls | Where a Gemkin copy comes from: ore kind × tier × floor; rarity weights, grade bands, area family favour, row weight, roll. | rarityWeight Common 1000/Uncommon 392/Rare 154/Epic 60/Legendary 23/Mythical 9/Diamond 3; rowWeight 3212; areaFactor 2.5; 12 rows (floor 0/1/2) |
| `ReplicatedStorage.Shared.GemkinGuidebook` | ModuleScript | Pools rows | Builds floor pages (floor 0 Town and fields, 1 Shallow caves, 2 Deep caverns) from GemkinPools; free floors 0 and 1; floor 2 price 75 Shards. | 3 floors; freeFloors {0,1}; price {[0]=0,[1]=0,[2]=75} |
| `ServerScriptService.GemGrowth` | ModuleScript | All Roster girls | Gemkin growth steps bought with copies; share and refill effects; cut grade chance. | maxLevel 4; levelCost {1,2,3,4}; rateStep 0.05; refillStep 0.10; refillFloor 0.5; gradeStep 0.005; gradeCap 0.05 |
| `ServerScriptService.OreRevamp` | ModuleScript | Active mining girl from party (`Cards_active`, default mica) | Seam health/damage, copy roll, core roll, uses GemkinMine and GemkinPools. | oreHealth {120,340,700,1400,2600}; qualityHits {3,6,8,12,16}; qualitySeams {1,1,2,3,5}; copyNodeChance {0.01,0.02,0.04,0.06,0.10}; coreChance {0,1/3,1/2,1/2,1} |
| `ServerScriptService.BetaServer.GirlUltimate` | ModuleScript | Active party girl, by family (all 6 families) | Carries out the Ultimate contract: charge, fire, cooldown, family effects, HUD attributes, remote. | charge cut +12, fight +8, cap 100; cooldown 45 s; cinematic 3.5 s; see 2.3 |
| `ReplicatedStorage.Shared.Ultimate` | ModuleScript | All 6 families | Ultimate contract numbers and rules. | 6/6 families wired=true; see 2.3 |
| `ServerScriptService.BetaServer.GirlGear` | ModuleScript | `miner` (Mica Vale) and `fighter` (Pippa Posy) only | 3 sockets, 5 grades, gear stats, drops, visuals, remotes, Studio hooks. Live has no gear persistence. | head C20/B40/A60/S90/SS130; hands C1/B1/A2/S2/SS3; charm C10/B20/A30/S45/SS60; BASE_HEALTH 100; BASE_CHARGE 100; see 2.4 |
| `ServerScriptService.BetaServer.GirlCards` | ModuleScript | 43 Roster girls | Cards/party/bond state; exposes ability text; no per-girl ability effects. | STARTER mica; PARTY_MAX 3; BOND_MAX 100 |
| `ServerScriptService.BetaServer.DeepWell` | ModuleScript | 2 world girls `miner`, `fighter` | Deep Well summon, collection, world models; Miner owned gives +1 Shard per seam. | RANKS C/B/A/S/SS rates 60/28/9/2.5/0.5; pity A 40, S 200; duplicate refund 25 |
| `ServerScriptService.BetaServer.Guide` | ModuleScript | Starter girl `mica` + guidebook | Gives free first Gemkin `mica` once; buys guidebook floor pages; no abilities. | starterId mica; floor 2 price 75 Shards |
| `ServerScriptService.BetaServer.Party` | ModuleScript | Party snapshot | Read-only party panel; reads `row.mining` for rarity/tier, falls back to Roster rarity/tier. | MAX_TEAMS 3; MAX_MEMBERS 5 |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GemkinPanel` | LocalScript | Owned Gemkin list | Gemkin screen: copies, step, next step gain, upgrade button; no ability list. | panel 296×380; row 124; touch 44 |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GuidePanel` | LocalScript | Guidebook pages | Draws floor pages and girl chips from GemkinGuidebook; no ability numbers. | reads GemkinGuidebook |
| `StarterPlayer.StarterPlayerScripts.BetaClient.HudButtons` | LocalScript | Profile/bag cards | Uses `girl.mining` for crystal card (role/name/mineral); returns early if no `girl.mining`. | — |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GearPanel` | LocalScript | Gear UI | Gear panel for miner/fighter; reads GearRemotes. | live differs from repo (see 4) |
| `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateBar` | LocalScript | Ultimate HUD | Shows charge/ready/family and fires `HG_UltimateFire`; live older than repo (no 3 s outcome hold). | width 296, height 44, text 12 |
| `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateCinema` | LocalScript | Ultimate cinematic | Plays 3.5 s cinematic; live older than repo (no playToken guard). | CINEMATIC 3.5 s |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCardsClient` | LocalScript | Cards UI | Card/party UI; live differs from repo. | — |
| `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCompanions` | LocalScript | Companion models | Companion visuals; same as repo. | — |
| `ReplicatedStorage.Shared.CardArt` | ModuleScript | Cards | Draws cards and ability name/text from Roster; same as repo. | 22 painted ids via CardArtIds |
| `ReplicatedStorage.Shared.Chibi` | ModuleScript | Chibi models | Visual only; same as repo. | — |
| `ServerScriptService.BetaServer.MineLife` | ModuleScript | Creatures | Handles `HG_RootUntil`/`HG_RootSlowUntil` from Verdant ultimate; drops creature gear via GirlGear. | root/slow attributes |
| `ServerScriptService.BetaServer.PhysicalMining` | ModuleScript | Player mining | Uses GirlGear dustOnHit/dropFromSeam; uses Radiant `HG_DawnCutReady` for +1 grade on next core cut. | Dawn +1 grade |
| `ServerScriptService.BetaServer.SeamRush` | ModuleScript | Rush bank | Drops charm via GirlGear.dropFromBank. | — |
| `ServerScriptService.BetaServer.VillageCavern` | ModuleScript | Boot hooks | Starts GirlGear and GirlUltimate. | — |
| `ServerScriptService.BetaServer.UltimateBoot` | Script | Boot | Starts GirlUltimate; same as repo. | — |
| `StarterPlayer.StarterPlayerScripts.BetaClient.PlayerMoves` | LocalScript | Movement | Only Boofy mention in all 239 live scripts: line 709 comment. | — |

### 2.2 `GemkinMine` ability runner details

- Ability table build: loops `Roster.all`; for each `girl.mining.abilities`, stores name, kind (`a.type`), quality, percent (`a.bonusPercent`), channel, condition. Channel/condition can be overridden by `Roster.ABILITY_PLAN[a.name]`; live Roster has no `ABILITY_PLAN`.
- Channel from effect text: `endurance` if effect contains "full efficiency"; `luck` if effect contains rare find, clean cut, intact, yield, chip, find, survey, mapping, haul, capacity, conversion; otherwise `progress`.
- Condition from effect text: `deep` if dark/unlit/night/dusk/shade; `first` if first/fresh/"new "; otherwise `cracked`.
- Firing: passive always fires; triggered fires on `ctx.swing % 3 == 0` and `math.random() <= quality / 20`; conditional fires when condition met and `math.random() <= quality / 20`; `ctx.quiet` suppresses triggered and conditional. Bonus adds `percent / 100` to the channel.
- Stats: `Power`, `Speed`, `Luck`, `Endurance` × level multiplier. Level from step 0..4 maps to level 1..100; multiplier anchors 1→1.00, 50→1.64, 100→2.50.
- Swing: `progress = progressFactor * Power * (1 + bonus.progress) * (1 + bonus.endurance) * enduranceFactor`; `luck = Luck / (Luck + luckK[tier]) + bonus.luck`; `rareChance = clamp(base * (1 + luck), 0, 1)`; `damage = progress * seamHealth / qualityHits[grade]`.
- Swing cycle: `min(Config.hitInterval or 0.4, cycleSeconds / (1 + speedWeight * Speed / tierReference[tier]))`; uses base Speed, not level-boosted. Mica (Power 17, Speed 18, tier 1) is tuned to 1.0008 progress and 0.40 s cycle.
- Endurance: full speed for `enduranceFullSeconds * (1 + Endurance / tierReference[tier])`; then fades over `enduranceFadeSeconds` to `enduranceFloor` 0.80.
- Idle work: each met party girl contributes `Growth.share` (idleWorkRate 0.02 × (1 + 0.05 × step)); crew capped at `idleCap` 0.10; rate = `idleActiveShare` (default 0.40) × active rate × crew fraction; per-ore cap `idleCapacity` {4,8,60,210,5000}; pays Shards via Wallet.
- **Live wiring gap:** `GemkinMine.stats` and `GemkinMine.swingCycle` read `Roster.byId[id].mining`; `GemkinMine.abilities` reads `girl.mining`; live `Roster` has no `mining` field and no live script assigns it (all 239 scripts scanned for `GemkinMining`/`.mining`/`mining =`; only `GemkinPools` reads `GemkinMining` directly). So in live source, `GemkinMine.abilities` is empty, `stats` returns nil, `swing` returns progress 0/luck 0/endurance 1, `swingCycle` returns `Config.hitInterval` 0.4, `cutsText` returns nil; `Party` falls back to Roster rarity/tier; `HudButtons.crystalCard` returns early. `GemkinMining` data is used by `GemkinPools` for tier/rarity, not by `GemkinMine`.

### 2.3 Ultimate contract and `GirlUltimate`

- Contract: `Ultimate.CHARGE` cut 12, fight 8, cap 100; `Ultimate.COOLDOWN` 45 s; `Ultimate.CINEMATIC` 3.5 s; `Ultimate.SHOW` width 296, height 44, text 12, label FINAL, readyLabel READY; `Ultimate.REDEEM` swing 3, grade 1, reveal 20 s, radius 18, revealRadius 30. `WIRED_FAMILIES=6`, `TOTAL_FAMILIES=6`.
- Charge: `GirlUltimate.start` watches seam models with `SeamTier` for `Spent=true` (cut, +12) and models with `HG_Fled` rising (fight, +8), nearest player within 24 studs. Active girl is `player:GetAttribute("Cards_active")` or `mica`; family is her Roster family. Fire requires full charge and cooldown; remote `HG_UltimateFire`; state attributes `HG_UltCharge`, `HG_UltMax`, `HG_UltFamily`, `HG_UltGirl`, `HG_UltReadyAt`, `HG_UltFired`, `HG_UltLabel`, `HG_UltOutcome`, `HG_UltReason`; workspace `HG_UltLast`, `HG_UltContract`.

| family | ultimate | kind | girls (Roster family) | effect | numbers |
|---|---|---|---|---|---|
| Ember | Cinder Break | swing | Ines, Cass, Pippa, Bess, Greta, Tavi, Hild, Kit, Letty | Nearest seams within 18 studs are left one swing from breaking (`MineStr=Hits`, `HG_Ultimatum`). | seams 3; radius 18 |
| Tide | Salt Sweep | grade | Corin, Wrenna, Mira, Ivo, Pip, Mara, Sook, Ria | Nearest seam within 18 studs gets Grade one letter higher (I..V; numeric +1 capped 5). | seams 1; radius 18; grade +1 |
| Umbra | Nightglass | reveal | Sable, Tamsin, Odile, Elska, Lyn | Seams within 30 studs get `HG_Revealed` for 20 s; nearest seam also `MineStr=Hits`. | seams 1; radius 30; reveal 20 s |
| Verdant | Root Answer | roots | Orla, Ysolde, Nell, Lune, Anwe, Nan, Bree, June, Mica | Up to 3 critters (beetle/moth/crab/bat, HP>0) within 18 flat and 6 vertical are rooted 3 s, slowed 40% for 2 s, hit 15 damage × 3 ticks (45 total) via `MineLife.playerHit`; duration 5 s. | targets 3; radius 18; vertical 6; hold 3.0 s; damage 15 × 3; slow 0.4 for 2.0 s; duration 5.0 s |
| Gale | Long Wind | wind | Brannoc, Ode, Sera, Dora, Tobit, Coby, Ede | 6 s of full sprint wind and one extra air jump; sets `HG_GaleUntil`, `HG_GaleJumps=1`, `HG_GaleWind`, `HG_GaleJumpUsed=false`; walk 18/sprint 26 untouched. | duration 6.0 s; jumps 1 |
| Radiant | Dawn Hold | dawn | Orla, Rook, Fen, Wren, Peg | 8 s warm ring: next core cut pays one grade higher, next fall is caught once; sets `HG_DawnUntil`, `HG_DawnCutReady`, `HG_DawnFallReady`, `HG_DawnGrade=1`, `HG_DawnCatches=1`, `HG_DawnRing`. | duration 8.0 s; grade +1; catches 1 |

Note: `GirlUltimate` header says "four families" but the live code handles all six (Ember, Tide, Umbra, Verdant, Gale, Radiant); `Ultimate` marks all six wired=true.

### 2.4 `GirlGear` gear and charm details

- Sockets: `head`, `hands`, `charm`. Grades: C, B, A, S, SS. Stats: head = health, hands = Shards per hit, charm = ability charge.
- Values: head C20/B40/A60/S90/SS130; hands C1/B1/A2/S2/SS3; charm C10/B20/A30/S45/SS60. Base health 100; base charge 100.
- Girls configured: `miner` (Mica Vale) trade hands, bonus head 0.5 / hands 1 / charm 1; `fighter` (Pippa Posy) trade head, bonus head 1 / hands 0.5 / charm 1. Both have all three sockets. `tavi` has no gear yet (`GemkinData` model=false).
- Effective stat = `max(1, floor(value * bonus))`; half-power flag when bonus < 1. Wrong socket is refused with a plain line.
- Drops: `dropFromSeam(player, tier)` — rank timber/village 1, dark 2, vault 3; grade rank>=3: 35% S else A; rank 2: B; else C; 50% chance to drop; hands item source seam. `dropFromBank(player, tier)` — vault S, dark A, else B; charm item source bank. `dropFromCreature(player, kind)` — worm/crab B else C; 40% chance to upgrade one grade (B→A, C→B); head item source creature.
- `dustOnHit` returns equipped miner hands effective; `health` = 100 + head effective; `charge` = 100 + charm effective. Remotes `GearRemotes` State/Equip/Best/Clear; Studio hooks `ServerStorage.GearControl` Grant/Equip/Best/Clear/State/Look.
- Visual parts: `Gear_helmet`, `Gear_helm_brim`, `Gear_helm_crest`, `Gear_tool_handle`, `Gear_tool_head`, `Gear_tool_band`, `Gear_charm_cord`, `Gear_charm`.
- **Live vs repo:** live `GirlGear` has no persistence. Repo has `SaveModule`, `itemSnapshot`, `itemFromSnapshot`, `gearSnapshot`, `restoreGear`, `saveGear`, `loadGear` and calls `saveGear`/`loadGear`; live removed all of them. Live gear is session memory only and is lost on rejoin.

### 2.5 `GemkinPools` rows and drops

Open rows (12):

| floor | kind | tier | girls (in order) |
|---:|---|---:|---|
| 0 | Gem | 1 | `wren`, `mica`, `june`, `bess` |
| 1 | Shard | 1 | `peg`, `hild`, `fen`, `mara` |
| 1 | Gem | 2 | `greta`, `tavi`, `bess`, `kit`, `letty`, `nell`, `cass`, `lune` |
| 1 | Seam | 2 | `peg`, `ede`, `fen`, `tobit`, `pippa`, `wrenna`, `cass`, `lune` |
| 1 | Shard | 2 | `ria`, `ede`, `kit`, `mira`, `tove`, `bree`, `lune`, `cass` |
| 1 | Cluster | 2 | `coby`, `sook`, `tobit`, `pip`, `nell`, `wrenna`, `cass`, `lune` |
| 1 | Outcrop | 2 | `anwe`, `ivo`, `june`, `mara`, `pippa`, `letty`, `lune`, `cass` |
| 1 | Star | 2 | `nan`, `anwe`, `june`, `pip`, `bree`, `tove`, `lune`, `cass` |
| 1 | Unique | 2 | `sook`, `ria`, `mara`, `mira`, `wrenna`, `nell`, `cass`, `lune` |
| 2 | Gem | 2 | `elska`, `tavi`, `lyn`, `tobit`, `sera`, `letty`, `ysolde`, `cass` |
| 2 | Deep | 2 | `elska`, `ivo`, `lyn`, `fen`, `sera`, `bree`, `dora`, `lune` |
| 2 | Shard | 2 | `elska`, `nan`, `lyn`, `ode`, `sera`, `tove`, `ysolde`, `dora` |

- All 12 rows keep all listed girls after validation (floor/tier/rarity band checks pass). `minFloor` = {0,1,2,4,4} by tier; `maxFloor` = { mica = 1 }. Floor 0/1 tier 1 rows total weight 2,784; tier 2 rows total 3,212; `rowWeight` = 3,212 pads short rows so a roll can find nobody.
- Rarity weights: Common 1000, Uncommon 392, Rare 154, Epic 60, Legendary 23, Mythical 9, Diamond 3. Grade bands: I Common/Uncommon; II Common/Uncommon/Rare/Epic; III same; IV adds Legendary; V adds Mythical/Diamond. Areas: gate/fields/caves/road/trail/deep; area favour Radiant/Gale/Ember/Tide/Verdant/Umbra ×2.5.
- `Pools.roll(node)` picks a girl id from the row with area family favour; `OreRevamp` grants `copy:<id>` on a copy roll and marks `p.cards.met[id]=true`; `GemkinGuidebook` builds pages from the same rows.

### 2.6 Boofy and keyword findings

- **Boofy:** exactly one live line in all 239 scripts: `StarterPlayer.StarterPlayerScripts.BetaClient.PlayerMoves` line 709: `-- ITEM 5: the stance control hook for Boofy's HUD. Setting the client attribute directly works too:`. No script or folder is named Boofy; no other Boofy mention in active or retired scripts.
- Script/folder names with ability/power/ult/skill/passive/charm keywords: `ReplicatedStorage.Shared.Ultimate`, `ReplicatedStorage.Shared.GemkinMining`, `ServerScriptService.BetaServer.GirlGear`, `ServerScriptService.BetaServer.GirlUltimate`, `ServerScriptService.BetaServer.UltimateBoot`, `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateBar`, `StarterPlayer.StarterPlayerScripts.BetaClient.UltimateCinema`. No script/folder named Ability, Power, Skill, Passive or Charm.
- Comment/code keyword hits (active): `CardArt` (12 ability), `Config` (2 ability), `GemkinMining` (12 ability, 12 passive, 1 charm, 1 abilities), `GemkinPools` (5 gemkinmining), `Pickaxe` (1 ability), `Roster` (3 ability), `Ultimate` (12 ultimate), `BlockyBody` (1 ultimate), `GirlCards` (2 ability), `GirlGear` (3 ability, 12 charm, 12 girlgear), `GirlUltimate` (12 ultimate, 12 hg_ult), `MineLife` (1 girlgear), `MineMap` (1 ability), `PhysicalMining` (8 girlgear), `SeamRush` (1 girlgear), `UltimateBoot` (12 ultimate), `VillageCavern` (3 girlgear, 5 ultimate), `GemkinMine` (9 abilities, 4 ability, 1 ability_plan, 3 passive, 1 talent), `HudNotices` (2 hg_ult, 1 ultimate), `PlayerMoves` (1 boofy), `UltimateBar` (12 ultimate, 12 hg_ult), `UltimateCinema` (4 ultimate).
- Retired `ServerStorage.HG_Retired` (33 scripts): keyword hits only in `CardArt_retired_*` (6 copies, 12 ability each), `Roster_retired_*` (2 copies, 3 ability each; both still 43 rows, no mining, no Boofy), `GirlCards_retired_1797040990` (2 ability), `VillageCavern_retired_*` (2 copies, 3 girlgear each). No Boofy in retired scripts.

## 3. Live vs origin/main repo files

### 3.1 The six named files

| file | live path | repo path | result |
|---|---|---|---|
| `Roster.luau` | `ReplicatedStorage.Shared.Roster` | `projects/hidden-gems-beta/src/shared/Roster.luau` | **Identical** (43 girls, same rows, same ability text, same colours; only trailing newline/CRLF difference). No missing/extra/renamed Roster girls; no changed Roster abilities. |
| `GemkinData.luau` | `ReplicatedStorage.Shared.GemkinData` | `projects/hidden-gems-beta/src/shared/GemkinData.luau` | **Identical** (6 families, 3 starters, same card ids, same text). |
| `CardArtIds.luau` | `ReplicatedStorage.Shared.CardArtIds` | `projects/hidden-gems-beta/src/shared/CardArtIds.luau` | **Identical** (same 22 art ids; no changed art ids). |
| `Ultimate.luau` | `ReplicatedStorage.Shared.Ultimate` | `projects/hidden-gems-beta/src/shared/Ultimate.luau` | **Identical** (same charge/cooldown/cinematic/redeem numbers; all 6 families wired=true). |
| `GirlUltimate.luau` | `ServerScriptService.BetaServer.GirlUltimate` | `projects/hidden-gems-beta/src/server/GirlUltimate.luau` | **Identical** (same 6-family implementation). |
| `GirlGear.luau` | `ServerScriptService.BetaServer.GirlGear` | `projects/hidden-gems-beta/src/server/GirlGear.luau` | **Different:** live is 20,098 chars, repo 23,941 chars. Live has the same sockets/grades/values/girls/drops/visuals/remotes, but **no gear persistence**: repo has `SaveModule`, `itemSnapshot`, `itemFromSnapshot`, `gearSnapshot`, `restoreGear`, `saveGear`, `loadGear` and calls `saveGear`/`loadGear`; live removed them. |

### 3.2 Other live vs repo differences found

- `Config.luau`: live 23,376 vs repo 23,402 chars; only type annotations removed on `PICK_GEAR` and `PICKS_SOLD` (`local PICK_GEAR = {` vs `local PICK_GEAR: { { any } } = {`); no data/number differences.
- `CardArt.luau` and `GirlCards.luau`: same content, trailing newline only.
- `Chibi.luau`: live `ReplicatedStorage.Shared.Chibi` is identical to repo `shared/Chibi.luau`; the live `StarterPlayer...BetaClient.Chibi` is a different, smaller client copy (13,323 vs 18,876 chars).
- `UltimateBar.luau`: live older than repo — live lacks the 3.0 s `OUTCOME_HOLD`/`outcomeText`/`outcomeUntil` outcome display added in repo.
- `UltimateCinema.luau`: live older than repo — live lacks `playToken` guard added in repo.
- `DeepWell.luau`: live older than repo — live lacks repo `PULL_COOLDOWN` 0.5 s, `busy`/`nextPullAt` paid-pull guard, `unsafe` failed-load save guard, and duplicate refund through Wallet; same 2 girls (`miner`, `fighter`) and same rates.
- `Save.luau`, `SeamRush.luau`, `VillageCavern.luau`, `GearPanel.luau`, `GirlCardsClient.luau`, `Clutter.luau`, `DayCycle.luau`, `MineMap.luau`, `Rustic*`, `VaultDress.luau`: live and repo differ (mostly repo newer); not girl-data changes except `GearPanel`/`GirlCardsClient` UI.
- Live-only active scripts not in origin/main repo include: `ReplicatedStorage.Shared.GemkinMining`, `ReplicatedStorage.Shared.GemkinPools`, `ReplicatedStorage.Shared.GemkinGuidebook`, `ServerScriptService.GemkinMine`, `ServerScriptService.GemGrowth`, `ServerScriptService.OreRevamp`, `ServerScriptService.OreStart`, `ServerScriptService.BetaServer.Guide`, `ServerScriptService.BetaServer.Party`, `ServerScriptService.BetaServer.Boot`, `StarterPlayer...BetaClient.GemkinPanel`, `StarterPlayer...BetaClient.GuidePanel`, and others (62 live-only active scripts total; 33 retired scripts under `ServerStorage.HG_Retired`).

### 3.3 Girls and abilities: exact differences

- **Roster girls:** none missing in repo, none extra live, none renamed. Both live and repo have the same 43 Roster rows.
- **Extra live mining girls (7):** `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo` exist in live `GemkinMining` but not in Roster or repo. They have no Roster name/family/art id; their mining data is in section 1.3.
- **Extra live map names (3):** `tamwick`, `nessagill`, `orieltallow` in `GemkinPools.mapGirls.HollowLanterns`; not in Roster/GemkinMining; inactive on Wellmouth (BETA place).
- **Starter IDs:** live `GemkinData` uses `miner` (Mica Vale), `fighter` (Pippa Posy), `tavi` (Tavi Flint); Roster uses `mica`, `pippa`, `tavi`. `miner`/`fighter` are DeepWell IDs, not Roster IDs. Repo GemkinData is identical, so this is not a live-vs-repo difference.
- **Ability names changed between Roster and GemkinMining (4):** `pippa` Roster "Brave Stand" vs GemkinMining "Spark Chorus" / "Good Cheer"; `anwe` Roster "Bark Skin" vs "Bark Wrap" / "Green Rest"; `lyn` Roster "Low Guard" vs "Low Cradle" / "Violet Pad"; `letty` Roster "Hearth Guard" vs "Hearth Bloom" / "Kiln Sweep".
- **New live abilities not in repo:** all 100 abilities in live `GemkinMining` (2 per 50 girls) are absent from repo; repo has no `GemkinMining`, `GemkinMine`, `GemkinPools`, `GemkinGuidebook`, `GemGrowth`, or `OreRevamp` files. The live `GemkinMine` ability runner is also absent from repo.
- **Ultimates:** live `Ultimate` and `GirlUltimate` are identical to repo; all 6 family ultimates are already in repo. No new/changed ultimate numbers live vs repo.
- **Gear charms:** live `GirlGear` has the same charm values (C10/B20/A30/S45/SS60), same two girls (`miner`, `fighter`), same drops; the only live-vs-repo difference is live missing gear persistence. No new gear girls live.
- **Art ids:** live `CardArtIds` is identical to repo (22 ids, no changes). Live has no art ids for the 7 extra GemkinMining girls or the 3 map girls; 21 Roster girls have no CardArtIds entry in both live and repo.
- **Live-only wiring gap:** live `Roster` has no `.mining` field; `GemkinMine`, `Party`, and `HudButtons` read `row.mining`; no live script assigns it. `GemkinMining` is only read by `GemkinPools` (tier/rarity). So the 50-girl mining stats and 100 abilities are present as data in live, but the live ability runner sees no girls with `.mining` and returns empty/zero results unless something outside the scanned source injects `.mining` at runtime.

## 4. What the live place has that the repo does not

1. `ReplicatedStorage.Shared.GemkinMining`: full 50-girl mining table with tier, rarity, mineral, role, Power/Speed/Luck/Endurance, total, personality, and 2 abilities each (100 abilities with type, quality 1..20, bonusPercent, effect, offline flag), including 7 extra girls (`roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`).
2. `ServerScriptService.GemkinMine`: the ability runner and stat-to-result module (stats, level multiplier, swing damage, swing cycle, ability bonus, rare chance, idle work, cuts text).
3. `ReplicatedStorage.Shared.GemkinPools`: 12-row drop pool table, rarity weights, grade bands, area family favour, row weight, mapGirls for HollowLanterns (`tamwick`, `nessagill`, `orieltallow`).
4. `ReplicatedStorage.Shared.GemkinGuidebook`: floor pages built from GemkinPools (floors 0/1/2; free 0/1; floor 2 price 75).
5. `ServerScriptService.GemGrowth`: Gemkin growth steps (maxLevel 4, levelCost 1/2/3/4, share +5%/step, refill −10%/step, floor 0.5, cut grade chance +0.5%/step cap 5%).
6. `ServerScriptService.OreRevamp` + `OreStart`: seam health/damage, copy/core rolls, GemkinMine/Pools integration.
7. `ServerScriptService.BetaServer.Guide` + `Party` + `StarterPlayer...GemkinPanel` + `GuidePanel`: free starter Mica, guidebook pages, party snapshot, Gemkin screen, guidebook UI.
8. Live-only `GemkinPanel`/`GuidePanel` UI; `HudButtons` also reads `girl.mining` (same as repo), though live Roster lacks `.mining`, so it returns early.

Conversely, repo has some newer code live does not: `GirlGear` gear persistence (`SaveModule`/`gearSnapshot`/`restoreGear`/`saveGear`/`loadGear`), `UltimateBar` 3 s outcome hold, `UltimateCinema` `playToken` guard, `DeepWell` pull cooldown/safety/duplicate refund via Wallet, and newer `Save`/`SeamRush`/`VillageCavern`/`GearPanel`/`GirlCardsClient` changes.
