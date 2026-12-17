# GEMKIN-ORIGINS - where a Gemkin copy comes from

Written table for `Config.Gemkin.guidebook` (`src/shared/Config.luau`, pass 182). Updated 2026-12-17 by Buffy.

## 1. Numbers from repo `Config.Gemkin.guidebook`

| key | value |
|---|---|
| `freeFloors` | `{0, 1}` |
| `price` | floor 0 = 0, floor 1 = 0, floor 2 = 75 Shards |
| `starterId` | `mica` (tutorial hand-over) |
| `openAirY` | 40 (ore with no Region tag is floor 0 at or above y 40, floor 1 below) |

An earlier owner note said the floor 2 page cost 150 Shards; repo `Config` says 75 and the 2026-12-16 report says 75. Config wins.

## 2. Where the rows live

- Repo: `projects/hidden-gems-beta/src/shared/GemkinPools.luau` and `GemkinGuidebook.luau` are in repo src now. Still live-only: `GemkinMining`, `GemkinMine`, `GemGrowth`, `OreRevamp`, `Guide`, `Party`.
- Live state (dump `GEMKIN-ROSTER-DUMP-2026-12-16.txt`, Edit window, saved v689 note): live `GemkinPools` has 12 rows and requires live `Shared.Roster`, which has no `.mining` field, so its rows resolve to 0 girls at runtime. This is an open wiring bug.
- The 22-row table below is the last written table, copied from the owner planning file `ORE-AND-DROP-MECHANICS.md` section 4 (read from live v457 plus then-unsaved edits). It is NOT a verified saved-v757 read. Re-read live `GemkinPools` before any code or save change.

## 3. Written pool table (22 rows, owner planning file)

Guidebook word by share of row: 30% or more common, 10% or more uncommon, 3% or more rare, below that very rare.

### Floor 0 - town and grassy fields

| Ore | Grade | Girls (weight) |
|---|---|---|
| Gem | I | Mica 50, Tavi 30, Hild 20 |
| Gem | II | Mara 30, Wren 25, Kit 20, Mica 15, Greta 10 |
| Gem | III | Pip 30, Sook 25, Coby 25, Roselle 20 |
| Gem | IV | Bess 40, June 30, Pip 20, Letty 8, Lune 2 |
| Outcrop | III | Hild 35, Kit 25, Tavi 20, Greta 20 |
| Cluster | II | Wren 35, Sook 25, Coby 20, Ria 20 |
| Cluster | III | Peg 35, Ria 25, Mara 20, Roselle 20 |
| Seam | II | Tavi 40, Hild 30, Mica 20, Greta 10 |

### Floor 1 - shallow caves

| Ore | Grade | Girls (weight) |
|---|---|---|
| Gem | II | Mira 40, Fen 30, Tobit 20, Ede 10 |
| Gem | III | Wrenna 30, Nell 25, Nan 20, Mica 15, Pippa 10 |
| Cluster | III | Ode 25, Anwe 25, Lyn 20, Elska 20, Ivo 10 |
| Seam | II | Pippa 30, Nell Moon 25, Sakura 20, Kit 15, Mara 10 |
| Seam | III | Sera 30, Cass 25, Anwe 20, Tove 15, Elska 10 |
| Shard | I | Sook 30, Coby 25, Ria 20, Wren 15, Ede 10 |
| Shard | II | Tobit 30, June 25, Bess 20, Fen 15, Ivo 10 |
| Shard | III | Bree 30, Lyn 25, Ode 20, Dora 15, Corin 10 |
| Star | III | Nell 20, Wrenna 20, Tove 15, Ysolde 15, Rook 10, Oren 10, Isolde 10 |
| Unique | IV | Halo 60, Corin 20, Ysolde 10, Dora 10 |

### Floor 2 - deep caverns

| Ore | Grade | Girls (weight) |
|---|---|---|
| Deep | IV | Elska 30, Ode 20, Lyn 15, Ines 10, Tamsin 10, Brannoc 5, Odile 5, Sable 5 |
| Deep | V | Orla 25, Sable 20, Halo 15, Brannoc 15, Ines 10, Tamsin 10, Odile 5 |
| Gem | IV | Brannoc 26, Tamsin 20, Odile 12, Ines 12, Vireo 10, Cass 6, Rook 6, Oren 6, Sable 2 |
| Shard | III | Dora 30, Corin 25, Sera 20, Ysolde 15, Halo 10 |

## 4. Checks and open items

- Planning-file checks (not re-run in repo): all 50 girls reachable; tier 1-2 on floor 0 and deeper; tier 3 on floor 1 and deeper; tier 4-5 on floor 2 only; all 72 nodes match a row; Mica on floors 0 and 1 only.
- Open: live `GemkinPools` has 12 rows, not 22; live `Shared.Roster` has no mining fields so pools resolve to 0 girls (repo `Roster.luau` now carries `.mining`, live place not edited); the 7 `notyet` girls (`roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`) appear in some rows above but have no pool rows in the v689 dump; `OreRevamp` pool shape is not in repo.

Related: `docs/GEMKINS.md`, `docs/GIRLS-LIVE-AUDIT.md`.
