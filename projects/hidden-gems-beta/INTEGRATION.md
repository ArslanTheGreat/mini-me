# Integration — our game on top of the BETA place

Read from the captured sources in `extracted/village/scripts/`. Every claim below quotes a real
file.

## What the place already ships

| piece | path | what it does |
| --- | --- | --- |
| `Config` | `ReplicatedStorage/Shared/Config` | Every number: `tierWeights = {50,27,14,7,2}`, `gradeWeights = {40,30,18,9,3}`, `coreChance = 1/3`, `nodes` (tutorial 3 hits, tier1 2, tier2 4 pick 2, seam 3 linked 3), `walkSpeed 16`, `nodeArea` min (3935, −143, 296) max (4255, −77, 635), `nodeLayout` (1 tutorial, 6 tier1, 2 tier2, 3 seam), `nodeColors`, `save = { storeName 'HiddenGemsBeta', keyPrefix 'profile_' }` |
| `Mining` | `ReplicatedStorage/Shared/Mining` | Pure math. `rollTier`, `rollGrade`, `gradeName` (I–V), `coreRoll`, `oddsOneIn(tier)`, `makeCore(kind, rTier, rGrade)` returning `{tier, grade, gradeName, label, fromKind}` |
| `Save` | `ServerScriptService/BetaServer/Save` | Profile per user id: `cores`, `shards`, `gems`, `pick`, `tutorialDone`, `firstRunDone`, `inventory`, `equipped`. DataStore guarded, memory fallback. `push(player)` sets `BETA_Cores`, `BETA_Shards`, `BETA_Pick`; `toast(player, text)` sets `BETA_Toast` and `BETA_ToastAt` |
| `Inventory` | `…/Inventory` | Equipment state and effects. Remotes `BETA_GetInventory`, `BETA_EquipItem`, `BETA_InventoryChanged`. Equipping a pick sets `profile.pick` |
| `MiningService` | `…/MiningService` | Hit counting per player per node, pick gate, reward into `profile.cores`, toast, `setSpent`, `regrow()` on a 1-second loop from `Boot`. Node attributes it reads: `Kind`, `Hits`, `Regrow`, `Pick`, `Linked`, `Spent` |
| `Nodes` | `…/Nodes` | Builds the nodes once from `nodeArea` by raycast, 26-stud spacing, sealed crystal models with a `ProximityPrompt`, parented to `workspace.BETA_Nodes` |
| `Boot` | `…/Boot` | Requires `Save`, `MiningService`, `Inventory`; starts mining and inventory; loads profiles on join; runs `regrow` |
| `HUD` | `StarterPlayer/StarterPlayerScripts/BetaClient/HUD` | `Cores N`, pick name, toast line. Reads attributes only |
| `Loadout` | `…/Loadout` | Hotbar from `BETA_GetInventory` |
| `PlaceLinks` / `GateLinks` | `…/PlaceLinks`, `GateLinks` | Two descent gates, both `PlaceId = 0` today |

**So the loop already exists.** Four hits only on `tier2`, odds already 1-in-X through
`Mining.oddsOneIn`, the five rungs already exist (tier 1–5 and grade I–V), and the save is
`HiddenGemsBeta`. Our job is to point it at cavern seams and add the reveal card. Not to build a
second loop.

## What our loop adds

| need | where it plugs in | how |
| --- | --- | --- |
| Cavern geometry | new `ServerScriptService/BetaServer/VillageCavern` | Builds three tiers under `Ore winding tower 1` at (3941, 44, 722). Needs one line in `Boot` |
| Cavern seams | `workspace.BETA_Nodes` | Written as models with the same `Kind`/`Hits`/`Regrow`/`Pick`/`Spent` attributes and a `ProximityPrompt`, so `regrow()` and `Save` already apply |
| Prompt routing | `MiningService._hit(player, model)` | That hook already exists: it is the same function the node prompts call, so rolls stay server-authoritative |
| 4 hits on every seam | seam model attribute `Hits = 4` | `MiningService.onPrompt` reads `model:GetAttribute('Hits')` |
| Ore per tier | `Kind` = `tier1` / `tier2` / `seam` | Unchanged kinds keep the existing `Config.nodeColors` and `Config.nodes` regrow and pick gates |
| Rarity ladder and 1-in-X | `Mining.makeCore`, `Mining.oddsOneIn` | Reused as-is. No new weights |
| Five-rung reveal | new `StarterPlayerScripts/VillageReveal` | Reads `BETA_Toast`, parses `Tier N core (G)`, draws the portrait card with the tier colour and `oddsOneIn(N)`. The HUD numbers are the existing `BETA_Cores` |
| Pick gate on tier 2 | `Config.nodes.tier2.pick = 2` | Falls out of the existing check; the toast already says which pick is needed |
| Saves and progression | `Save` only | Every reward goes through `profile.cores` and `Save.push` / `Save.save`. There is no second store |

## Rules that follow from the sources

1. Never set a reward on the client. The card only draws what `BETA_Toast` already says.
2. Never write `profile` outside `Save`. `MiningService` is the only writer of `cores`.
3. Do not exceed `Config.nodes[...].hits`; the four-hit rule belongs in the seam attribute, so
   `Config` stays the single place a number lives.
4. New nodes must go into `workspace.BETA_Nodes` or `regrow()` will never see them.
5. `Nodes.build()` destroys and rebuilds `BETA_Nodes` on start. Our seams are added **after**
   `MiningService.start()`, never before.

## Where the cavern sits relative to their area

`Config.nodeArea` covers x 3935–4255, y −143 to −77, z 296–635 — the Sunlit Ledge workings already
under the town. Our cavern starts at tower 1, z 722, and runs further north (z 844 to about 1420),
so the two do not overlap. Tier 3 at y −118 is inside their height band, but 100+ studs north of
their box.
