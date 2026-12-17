# Gemkins and their mechanics - current info (2026-12-17)

Repo-side note by Buffy. Sources: repo `projects/hidden-gems-beta/src/shared/Config.luau`, `Roster.luau`, `GemkinData.luau`, `server/DeepWell.luau`, `server/GirlCards.luau`, `server/GirlGear.luau`, `shared/Ultimate.luau`, plus the owner planning file `GEMKIN-ROSTER-DUMP-2026-12-16.txt` (live place Edit window, saved v689 note). Facts from the dump are not re-read from v757.

## 1. Two rosters live side by side

| where | count | shape |
|---|---:|---|
| repo `src/shared/Roster.luau` | 50 girls (43 placed + 7 `notyet`) | 5 rarities: Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18 for the 43 original girls; 6 families: Ember, Tide, Verdant, Gale, Umbra, Radiant; one Roster `ability` sentence per girl plus `.mining` with 2 abilities per girl (100 total, since 2026-12-17); colours from `research/cards/palettes.json` (43 rows) |
| live place mining table | 50 girls | live-only scripts `GemkinMining` / `GemkinMine`; table also seen at `ServerStorage.HG_TempCheck.Roster` in the v689 dump; `band_rarity` Prism..Rough, `rank` S..D, `tier` 1..5, `mining_rarity` Common..Diamond, `mineral`, `mining_role`, Power / Speed / Luck / Endurance, 2 written abilities each (100 total), personality, card art id, pool rows |

- Live has the 43 repo girls with mining fields added, plus 7 `notyet` girls: `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`.
- The 7 `notyet` girls have zone `notyet`, zone name `not placed yet`, no card art id and no pool rows in the dump. Their live rows: `roselle` Roselle, Ember, Polished / tier 1 / Uncommon, Quartz, prospecting, 16/17/21/12 = 66, Bead Light + Rosehip Charm; `isolde` Isolde, Umbra, Lustrous / 2 / Rare, Obsidian, excavation, 54/31/22/61 = 168, Obsidian Edge + Ember Grip; `nellmoon` Nell, Tide, Lustrous / 1 / Rare, Moonstone, surveying, 14/21/33/11 = 79, Crescent Lantern + Moon Sheen; `sakura` Sakura, Verdant, Lustrous / 1 / Epic, Rhodonite, preservation, 21/24/18/34 = 97, Petal Press + Curator Wrap; `oren` Oren, Radiant, Radiant / 2 / Legendary, Amber, prospecting, 71/44/63/36 = 214, Resin Cast + Deep Pocket; `vireo` Vireo, Verdant, Prism / 2 / Mythical, Serpentine, endurance, 62/74/41/82 = 259, Serpent Scale + Gold Vein; `halo` Halo, Radiant, Prism / 3 / Diamond, Diamond, precision, 198/141/122/177 = 638, Diamond Set + White Measure.
- Live first-ability names that differ from repo `Roster.luau`: `pippa` Spark Chorus (+35% crew progress on paired cuts); `anwe` Bark Wrap (+10% full efficiency time in tangled roots); `lyn` Low Cradle (+18% intact yield from low seams); `letty` Hearth Bloom (+36% dust conversion yield near heat). Repo keeps Brave Stand, Bark Skin, Low Guard, Hearth Guard.
- Live wiring bug (repo fix landed 2026-12-17, TEST ONLY): live `ReplicatedStorage.Roster` had 43 girls and no `.mining` field; `GemkinMine` and `GemkinPools` require that Roster and read the mining table through it, so they saw zero girls. Repo `Roster.luau` now carries the live 50-girl mining table (43 Roster + 7 `notyet`) and attaches `.mining` to every row, so `GemkinMine` sees 50 girls and 100 abilities; the live place was not edited and needs a Studio read-back and one Play check.
- Live-only active scripts named in the audit: `GemkinMining`, `GemkinMine`, `GemkinPools`, `GemkinGuidebook`, `GemGrowth`, `OreRevamp`, `Guide`, `Party`, `GemkinPanel`, `GuidePanel`. Since the audit, `GemkinPools`, `GemkinGuidebook`, `GemkinPanel` and `GuidePanel` are in repo `projects/hidden-gems-beta/src`; `GemkinMining`, `GemkinMine`, `GemGrowth`, `OreRevamp`, `Guide` and `Party` are still live-only. Repo `Config.luau` comments mention `GemkinMine`, `GemGrowth`, `GemkinPools` and `docs/GEMKIN-ORIGINS.md`.

## 2. Mechanics in repo source

### Mining v0.3 (`Config.Gemkin`)

- Stats: Power (work per swing), Speed (cycle rate), Luck (rare finds), Endurance (full-efficiency time).
- One swing: `progressFactor (0.05887) * Power * levelMult`.
- Cycle: `cycleSeconds (0.58) / (1 + speedWeight (0.5) * Speed * levelMult / tierReference[tier])`, with `tierReference = {20, 40, 80, 160, 320}` for tiers 1 to 5. Speed is in the cycle only, never in the swing damage.
- Luck: relative factor `(1 + Luck / (Luck + luckK[tier])) * (1 + bonus)`, `luckK = {50, 100, 200, 400, 800}`.
- Endurance: full speed for `enduranceFullSeconds = 12` plus extra per point over the tier reference, then fades over `enduranceFadeSeconds = 10` to `enduranceFloor = 0.80`.
- Levels: `minLevel = 1`, `maxLevel = 100`, `statMultiplier` 1.00 at 1, 1.64 at 50, 2.50 at 100. `abilityUpgrades = {20, 40, 60, 80, 100}`, `qualityMax = 20`.
- Budgets: `levelOneBudget` bands by rarity (Common, Uncommon, Rare, Epic, Legendary, Mythical, Diamond) and tier I to V; `abilityPercent` bands general / specialised by rarity; `tierGrowth = 2.2`; card rate grades quote on `rateGrade = 3`.

### Growth (DeepWell block of `Config`)

- `maxLevel = 4`; `levelCost = {1, 2, 3, 4}` copies of that same Gemkin for steps 1 to 4.
- Each step: `rateStep = 0.05` (+5% of her share of the seam rate) and `refillStep = 0.10` (spent idle seam waits 10% less), never below `refillFloor = 0.5`.

### Deep Well pulls (`Config.economy`, `server/DeepWell.luau`)

- One pull `wellPull = 50` Shards; ten pulls `wellPullBulk = 450` Shards (`wellPullBulkSize = 10`); duplicate refund `duplicateRefund = 25` Shards.
- `DeepWell.luau` ranks C/B/A/S/SS at rates 60/28/9/2.5/0.5 and builds two rig girls: `miner` Mica Vale and `fighter` Pippa Posy. `GemkinData.luau` adds Tavi Flint as the third starter (data only).

### Origins and guidebook (`Config.Gemkin.guidebook`)

- Free guidebook floors `{0, 1}`; floor prices `{ [0] = 0, [1] = 0, [2] = 75 }` Shards.
- `starterId = "mica"`; `openAirY = 40` (ore with no Region tag is floor 0 at or above this height, floor 1 below it).
- Pool rows live in `Shared/GemkinPools` on the live place and in repo `projects/hidden-gems-beta/src/shared/GemkinPools.luau` (with `GemkinGuidebook.luau` beside it). Written table: `docs/GEMKIN-ORIGINS.md`.

### Gear (`server/GirlGear.luau`)

- Three sockets: `head` (health), `hands` (Shards per hit), `charm` (ability charge).
- Five grades C, B, A, S, SS. Values: head 20 / 40 / 60 / 90 / 130; hands 1 / 1 / 2 / 2 / 3; charm 10 / 20 / 30 / 45 / 60. Base health 100, base charge 100.
- Every girl has all three sockets; her trade gives full value on her own socket and half on the other, charm full on both. Gear now saves in `profile.gear` (map pass 4 round 11).

### Bond and party (`server/GirlCards.luau`, `Roster.luau`)

- 43-girl path: bond rises from a cut or a fight by rarity: Prism cut/fight 5/5 max 120, Radiant 10/10 max 100, Lustrous 15/10 max 80, Polished 20/15 max 60, Rough 25/20 max 40. Full bond reveals her card once. Party max 3; starter `mica`; fallback bond max 100.

### Ultimates (`shared/Ultimate.luau`)

- All six families wired: Ember Cinder Break, Tide Salt Sweep, Umbra Nightglass, Verdant Root Answer, Gale Long Wind, Radiant Dawn Hold. `WIRED_FAMILIES = 6`, `TOTAL_FAMILIES = 6`.
- Charge: cut 12, fight 8, cap 100; cooldown 45 s; cinematic 3.5 s. Guarded by `scripts/test/test_ultimate.py`.

### Ore numbers that feed the mining path (`Config.economy`)

- Ore health `{120, 340, 700, 1400, 2600}`, seams `{1, 1, 2, 3, 5}`, respawn `{30, 120, 300, 900, 1800}` s, shards per seam `{4, 8, 30, 70, 200}`.
- Core chance `{0, 1/3, 1/2, 1/2, 1}`, core work `{0, 60, 90, 120, 180}` s, core pay `{0, 20, 60, 140, 400}`.
- One copy roll a node at the last seam (PASS 185): `copyNodeChance = {0.01, 0.02, 0.04, 0.06, 0.10}`. Pick gate `pickByGrade = {1, 1, 3, 4, 5}`.
- Seam rolls at 75 / 50 / 25 / 0 percent health, shares 0.20 / 0.20 / 0.20 / 0.40; fragment chance `{0.12, 0.25, 1, 1, 1}`, fragment pay `{1, 1, 1, 2, 3}`.

## 3. Not proven and open

- Repo has no `GemkinMining`, `GemkinMine`, `GemGrowth`, `OreRevamp`, `Party` or `Guide` script. Repo has `GemkinPools`, `GemkinGuidebook`, `GemkinPanel` and `GuidePanel`; their wiring to the live-only runner is not proven in repo source. Repo `Roster.luau` carries the 50-girl mining data as each row's `.mining` field; Config holds the runner numbers, but mining v0.3, growth, pools and guidebook are not wired in repo source.
- No Studio Play proof for mining v0.3, growth, pools, guidebook or the live wiring bug from this repo.
- The live 50-girl table and the 7 `notyet` girls are in repo `Roster.luau` since 2026-12-17; the canonical first-ability names for `pippa`, `anwe`, `lyn` and `letty` and any live-place port are still an owner decision.
- Facts come from the v755 audit (raw copy `docs/GIRLS-LIVE-READ-RAW.md`, matched against the owner's local `girls-live-read.md` on 2026-12-17) and the v689 dump; the live place is at saved v757 now and was not re-read.

Related: `docs/GIRLS-LIVE-AUDIT.md`, `docs/GEMKIN-ORIGINS.md`, `docs/ultimate.md`.
