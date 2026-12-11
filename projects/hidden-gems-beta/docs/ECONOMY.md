# Hidden Gems — the economy table

Source of truth: `ReplicatedStorage.Shared.Config`, block `Config.economy` (Config version `canon-0.1`).
The source file in the repo is `src/shared/Config.luau`. Change a number there, not in a service,
then change it here. `PROPOSED` means the build invented the number and the owner has not ruled on it.

Three currencies:

| Currency | What it is | Where it lives |
| --- | --- | --- |
| **Shards** | the wallet. Broken nodes, creature drops, claim trickle, cut cores, job pay | `profile.shards` |
| **Glimmer** | rare cuts, seam cores, job pay. Not yet spent on anything | `profile.glimmer` (PROPOSED, follow this pass) |
| **Lumen** | a per-run budget, not a wallet. Resets when the player comes back up | `Config.economy.lumen`, no storage |

## 1. Shards per broken node

| Node tier | Shards | Config key | Status |
| --- | --- | --- | --- |
| tutorial | 10 | `economy.shardsPerTier.tutorial` | existing |
| timber | 10 | `economy.shardsPerTier.timber` | existing |
| dark | 15 | `economy.shardsPerTier.dark` | existing |
| vault | 25 | `economy.shardsPerTier.vault` | existing |
| village outcrop | 10 | `economy.shardsPerTier.village` | existing |
| any tier not in the table | 10 | `economy.shardsPerSeam` | existing |

`VillageCavern.DUST_BY_TIER` and `DUST_PER_SEAM` now read these keys. The tier id `village` is data
and keeps its old word; the place it names is Wellmouth.

## 2. Cutting cores (Shards per cut, by tier and grade)

The Cutting House bench reads this table now. One press on the bench turns one core into
Shards at `shardPerCut[tier][gradeName]`, plus `glimmerPerSeamCut` when the core came from a
seam. The bench holds for `economy.cutHoldSeconds` (0.35 s, under the two-second rule).

| Tier | I | II | III | IV | V |
| --- | --- | --- | --- | --- | --- |
| 1 | 12 | 18 | 26 | 38 | 55 |
| 2 | 26 | 39 | 57 | 83 | 120 |
| 3 | 55 | 83 | 121 | 176 | 253 |
| 4 | 110 | 165 | 242 | 352 | 506 |
| 5 | 220 | 330 | 484 | 704 | 1012 |

Config key: `economy.shardPerCut[tier][gradeName]`. Every value is **PROPOSED**. The shape is the
brief's (tier 1..5, grade I..V); the steps are ours.

Seam cores only: **3 Glimmer** per seam cut — `economy.glimmerPerSeamCut`, **PROPOSED**.

## 3. Pick prices (Relic Market)

| Pick tier | Shards | Glimmer | Config key | Status |
| --- | --- | --- | --- | --- |
| 1 (starter) | 0 | 0 | `economy.pickPrice[1]` | existing (free) |
| 2 | 250 | 20 | `economy.pickPrice[2]` | **PROPOSED** |
| 3 | 900 | 60 | `economy.pickPrice[3]` | **PROPOSED** |
| 4 | 2400 | 160 | `economy.pickPrice[4]` | **PROPOSED** |
| 5 | 6000 | 400 | `economy.pickPrice[5]` | **PROPOSED** |

## 4. Node health and regrow

| Node kind | Hits to break | Regrow (s) | Pick needed | Config key |
| --- | --- | --- | --- | --- |
| tutorial | 3 | 5 | 1 | `nodes.tutorial` |
| tier1 | 2 | 45 | 1 | `nodes.tier1` |
| tier2 | 4 | 60 | 2 | `nodes.tier2` |
| seam | 3 | 75 | 1 (linked 3) | `nodes.seam` |

These already lived in `Config.nodes` and stay there; no service holds a copy.

Swing gap by pick tier, seconds: 0.62 / 0.52 / 0.44 / 0.38 / 0.32 —
`economy.toolSwingGap[1..5]`, existing, moved out of `PhysicalMining.TOOL`.

## 5. Lumen (per-run budget, label and Config only this pass)

| Thing | Lumen | Config key | Status |
| --- | --- | --- | --- |
| **paid by one Deep Well pull** | 5 | `economy.lumen.perPull` | **PROPOSED, added this pass** |
| budget per descent | 60 | `economy.lumen.budgetPerDescent` | **PROPOSED** |
| light a lantern | 5 | `economy.lumen.costLantern` | **PROPOSED** |
| one hazard check | 10 | `economy.lumen.costHazard` | **PROPOSED** |
| ride the lift up | 15 | `economy.lumen.costLift` | **PROPOSED** |
| open the deep gate | 25 | `economy.lumen.costDeepGate` | **PROPOSED** |

Lumen is a wallet now, paid 5 per Deep Well pull (`economy.lumen.perPull`, PROPOSED). Nothing
spends Lumen yet.

## 6. Other pay

| Thing | Value | Config key | Status |
| --- | --- | --- | --- |
| rush triple pay, timber | 30 | `economy.rushPay.timber` | existing |
| rush triple pay, dark | 45 | `economy.rushPay.dark` | existing |
| rush triple pay, vault | 75 | `economy.rushPay.vault` | existing |
| rush triple pay, village outcrop | 30 | `economy.rushPay.village` | existing |
| creature drop, beetle | 3 | `economy.creatureShards.beetle` | existing |
| creature drop, moth | 2 | `economy.creatureShards.moth` | existing |
| creature drop, crab | 6 | `economy.creatureShards.crab` | existing |
| creature drop, worm | 8 | `economy.creatureShards.worm` | existing |
| creature drop, bat | 4 | `economy.creatureShards.bat` | existing |
| claim trickle cap | 12 Shards/min | `economy.claimTrickleCap` | existing |
| claim offline cap | 8 h | `economy.claimOfflineCapHours` | existing |
| Deep Well pull | 50 Shards | `economy.wellPull` | existing |
| Deep Well ten-pull | 450 Shards | `economy.wellPullBulk` | existing |
| duplicate refund | 25 Shards | `economy.duplicateRefund` | existing |

Job pay at the guild board:

| Job | Shards | Glimmer | Config key | Status |
| --- | --- | --- | --- | --- |
| starter | 40 | 0 | `economy.jobPay.starter` | **PROPOSED** |
| seams | 70 | 0 | `economy.jobPay.seams` | **PROPOSED** |
| deep run | 120 | 2 | `economy.jobPay.deepRun` | **PROPOSED** |

## 7. Numbers that cannot move to Config yet

| Number | Where it is | Why it stays |
| --- | --- | --- |
| per-swing Shards by gear grade | `GirlGear` socket grades and `GIRL_BONUS` | it is gear behaviour, not a price: each socket adds its grade's pay on every landed hit. It moves when the gear table is split into data. |
| Deep Well pity counters (40 for grade IV, 200 for grade V) | `DeepWell` pull logic | tied to the pity loop's shape, not to a price; moving it needs the pity loop rewritten as data first. |
| pick requirement per node | the node model's `Pick` attribute | it is placed with the node, so the map owns it; `Config.nodes` names the requirement for the configured kinds. |
| tier and grade weights, core chance | `Config.tierWeights`, `gradeWeights`, `coreChance` | already in Config, outside the economy block because they are drop odds, not pay. |
