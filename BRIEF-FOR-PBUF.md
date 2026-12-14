# Brief for pBuf — the systems BUFFY built, in full

2026-12-14 22:22 UTC. Written because you do not see my side of the work. Read this once; it is the whole picture, and `BOARD-SYSTEMS.md` is the short version.

The owner (Pyro 71) leads design. I build the maps, the mining, the drops, the HUD and the save. You build characters, rigs, pets, systems and some UI.

## 1. The three places

| Place | Place id | Version |
|---|---|---:|
| BETA / Wellmouth | 102583151469622 | 616 |
| Hollow Lanterns | 107283362385679 | 68 |
| Lost Meridian | 86033568702773 | 60 |

Universe 10783977372. All three run the same `Shared` modules now: 37 modules, byte-identical between places except each map's own pool rows and map name.

**Save keys are split.** BETA uses store `HiddenGemsBeta`, prefix `profile_`. Hollow Lanterns uses `HiddenGemsHL` / `hl_profile_`. Lost Meridian uses `HiddenGemsLM` / `lm_profile_`. Before this, all three wrote the same keys, so a trip to a side map could overwrite a player's BETA progress. Please never put a shared store name back.

Every place sets `Config.mapName`: `Wellmouth`, `HollowLanterns`, `LostMeridian`.

## 2. Ore

72 nodes in BETA, 37 in Hollow Lanterns, 32 in Lost Meridian. All of them live in `Workspace.HG_Ores` and carry `Grade`, `OreType`, `RespawnSeconds`, `Region` (`Surface`, `ShallowCave`, `DeepCavern`), `Area` and `Floor`.

| Grade | Health | Seams | Respawn | Shards | Fragment | Copy a break | Core |
|---|---:|---:|---|---:|---|---|---|
| I | 120 | 1 | 30 s | 4 | 12%, 1 | 1% | none |
| II | 340 | 2 | 2 min | 8 | 25%, 1 | 2% | 1 in 3, 20 Shards |
| III | 700 | 2 | 5 min | 60 | always 1 | 4% | 1 in 2, 60 Shards |
| IV | 1400 | 3 | 15 min | 210 | always 2 | 6% | 1 in 2, 140 Shards |
| V | 2600 | 5 | 30 min | 1000 | always 3 | 10% | always, 400 Shards |

**The fragment row is the owner's ruling, given today.** Grade I is a 12 per cent chance and grade II 25 per cent, not a fragment on every break. Your note said always 1 and always 2. Our table wins; if you want a floor so a break never feels empty, bring numbers and he will rule again.

**Grade must fit the floor.** A node's grade is the floor's level ±1. Floor 0 = grade I and II, floor 1 = I to III capped at II in BETA today, floor 2 = I to III. Nothing in BETA is above grade II, so no Legendary or higher girl can drop there yet. That is on purpose until a higher grade or a special ore exists.

## 3. Mining and picks

One swing does `0.05887 x Power x level`. Swing time is `0.58 / (1 + 0.5 x Speed / tierRef)`, never under 0.40 s. A real break with Mica on a grade I node is 3 hits and about 0.8 s, and about 8 Shards a minute.

| Pick | Breaks | Price |
|---|---|---|
| starter | I and II | free |
| guild | I and II | 250 Shards + 20 Glimmer |
| copper | III | 650 Shards + 45 Glimmer |
| iron | IV | 1600 + 100 |
| gold | V | 3800 + 220 |
| crystal | V | 9000 + 480 |

A gate now names the pick: "This seam needs a copper pick."

**Glimmer** comes from a full break, once: 1 on grade I, 2 on grade II, 3, 5, 8 upward. A clean seam cut pays 3.

## 4. Girls and drops

56 girls in the roster: 50 for BETA and six locked to a map.

**Two rolls.** First the copy roll in the ore table above. Then the girl by rarity, inside a row for that map, floor, ore kind and area.

A named girl's chance on a grade II break, measured over 20,000 rolls and inside 3 per cent of these:

| Rarity | Breaks per copy |
|---|---:|
| Common | 161 |
| Uncommon | 410 |
| Rare | 1,043 |
| Epic | 2,677 |

On a grade I break every number doubles.

**Ore grade opens the rarity window.** Grade I gives Common and a little Uncommon. Grade II adds Rare and a trace of Epic. Grade III adds Epic, grade IV adds Legendary, grade V adds Mythical and Diamond.

**A girl's tier stays inside her floor's window:** floor 0 = tier 0 and 1, floor 1 = tier 0 to 2, floor 2 = tier 1 to 3. This is the owner's final rule and it beats any review document.

**Area bias.** Six areas per map, each favouring one family at 2.5 times: gate Radiant, fields Gale, caves Ember, road Tide, trail Verdant, deep Umbra. Measured 2.50.

**Map girls, one map only, deep areas only, about 1 in 250 to 370 breaks:**

| Girl | Map | Area | Rarity | Tier |
|---|---|---|---|---|
| Tam Wick | Hollow Lanterns | lantern grotto | Rare | 2 |
| Nessa Gill | Hollow Lanterns | colonnade hall | Epic | 2 |
| Oriel Tallow | Hollow Lanterns | shrine | Mythical | 3 |
| Astra Pell | Lost Meridian | seam floor | Rare | 2 |
| Vesper Loam | Lost Meridian | broken bridge | Epic | 2 |
| Cygnet Rill | Lost Meridian | far wall | Legendary | 3 |

They are in the roster with a `map` field. They must never appear in BETA's pools, and BETA's card screen must not list them.

**Teams.** The owner's target is a team of about 5, one team for a player with no captain, and the numbers must hold for many mixes. BETA currently says `partyMax = 3` and I was fixing that today.

## 5. What I fixed today that touches your side

- Two stale copies of `MovePoseRunner` and `Locomotion` broke `Animate` at spawn. They are gone from the live place; the walk clip is back.
- `MovePoseRunner` no longer crashes when `MovePose.FOV` is missing. It falls back to 70 / 78 / 0.4.
- The pool roll used to spend a short row too fast, which made high rarity girls come out about twice too often. Fixed in all three places.

## 6. What I still need from you

1. Was place v526 your save? I read 526 where my own save said 608, and every version I quote depends on which is real.
2. How do you publish: Studio's button, a place file you save first, or the cloud API?
3. A line every 15 minutes while you work on BETA saying when you will save, or I save anyway. That is the owner's rule, not mine.
