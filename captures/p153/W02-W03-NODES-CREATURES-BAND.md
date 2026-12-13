# Pass 153 - the two clipping nodes moved, the creatures walk in both maps, and the 40 to 120 band is done

Versions: **W02 v38** (nodes), **W02 v40** (creatures), **W02 v41** (look band), **W03 v42** (creatures).
All four SAVE ACK. Nothing published. Lock held by BUFFY, then freed. BETA was not opened.

## 1. `src` had moved on, so the copies were refreshed

The pass-152 copies were older than `src`. The current files differ: `PhysicalMining` now reads a seam
in `BETA_Nodes` **or** in any `HG_Ore_<map>` folder, and `isSeam` accepts a node whose `Grade` is a
string; `GradeLabel` gained `number` and `letter`. So this pass copied, byte for byte, from `src`:
`PhysicalMining`, `Mining`, `GradeLabel`, `OreNodes`, `SeamWalk`, `CreatureLife`.

**The six nodes went back into the map's own folder** - `workspace.HG_Ore_W02` and
`workspace.HG_Ore_W03` - because the place contract's table says that is where they live, and the
current `PhysicalMining` and `OreNodes` both read it. `workspace.BETA_Nodes` was removed from W02.

## 2. The two clipping nodes

`HG_Ore_W02_05` sat in the basin rail and `HG_Ore_W02_06` in the spiral stair. Both were moved to the
nearest spot on their **own floor level** where the node's own box holds nothing but its floor, and a
player can stand 4 studs away with clear space.

| node | before | after | move | box |
|---|---|---|---|---|
| `HG_Ore_W02_05` | 10.1, -23.3, -417.6 | **17.8, -24.3, -436.1** | **20.0** studs | clear, 0 parts |
| `HG_Ore_W02_06` | 5.1, -59.8, -489.8 | **9.4, -59.6, -494.1** | **6.0** studs | clear, 0 parts |

Their grade is untouched: `05` is **IV / 4**, `06` is **V / 5**, both `Hits 3`, both `SeamTier` `stone`,
and both stay in `workspace.HG_Ore_W02`. Both still sink 0.5 into their floor, as the seam rock is built.

**A first attempt dropped node 05 twenty-nine studs down a shaft** because the floor search ran 80
studs down and found the level below. It was undone in full (`ChangeHistoryService:Undo`, then read back
at 10.14, -23.32, -417.62) and the search was limited to the node's own level, ±1.5 studs.

## 3. Play: the walk in both maps

| node | W02 stand and reach | W03 stand and reach |
|---|---|---|
| 01 | 4.7 studs, in reach | 4.7 studs, in reach |
| 02 | 4.8 | 4.9 |
| 03 | 5.3 | 4.9 |
| 04 | 4.7 | 4.9 |
| 05 | 4.8 (after the move) | 4.6 |
| 06 | 4.6 | 4.7 |

Every node keeps its lowest part **0.47 to 0.50 below the floor line** - sunk in, not floating - and
every one is inside the strike's 13-stud reach from a 4-stud stand.

## 4. The creatures: `SeamWalk` and `CreatureLife`

Both copied byte for byte into `ServerScriptService.BetaServer`, beside `PhysicalMining` and
`OreNodes`, which is the place the contract's table names. A new place script,
`ServerScriptService.HG_BetaServerStart`, starts the creature loop once.

**It does not start `OreNodes`**, and that is deliberate: `OreNodes.dress` writes `Hits = 3` and
`SeamTier = "seam"` on every node at boot, and the owner's word this pass keeps these six at
`SeamTier stone` exactly as they are. `OreNodes` is installed and not called. If the build side wants
the boot, it must also accept that it rewrites `SeamTier`.

| reading | W02 | W03 |
|---|---|---|
| creature models with `Kind` | 4: beetle, moth, crab, bat | 4: beetle, moth, crab, bat |
| samples taken over 18 s | 144 | 144 |
| **closest creature to a seam** | **6.35 studs** (`HG_Creature_W02_03_crab`) | **4.17 studs** (`HG_Creature_W03_02_moth`) |
| under 4.00 studs at any sample | **no** | **no** |

W03's 4.17 is only **0.17** over the line. It holds, and it is close.

## 5. The 40 to 120 stud band

Eleven parts in W02 touch nothing at 0.12 studs inside that band. With the owner's new rule - a part
held by a neighbour within 2.5 studs is supported, not a fault - and a landing box check:

| class | count | what |
|---|---|---|
| seated | **1** | `Stem` at (-23.3, 65.9, -181.9), **down 58.4** studs onto `Terrain` |
| held by a neighbour, left alone | **4** | `Moss` 1.02, `Stone4` 1.70, `SporeField` 2.56 from a part; `ShrineSpire` (-40.0, -180.9, -190.0) counted held at 20.04 from the nearest part centre, and that one is **borderline** - its own half-size is large, so the number is not the surface gap |
| refused, parts in the landing box | **6** | `SporeField` (-14.0, 8.9, -520.0) 3 parts; `Rod` (-74.4, -165.6, -269.6) 2; `RootClump` (-49.7, 16.4, -522.9) 3; `RootClump` (-84.1, -52.9, -375.6) 1; `ShrineSpire` (-40.0, -142.9, -190.0) 6; `RootClump` (152.0, -71.3, -776.1) 2 |

The six refused are refused by the same rule as before: something else stands in the box the part
would land in, so setting it down would push one part through another - the second fault the owner
named.

## 6. The placeholders, for the build side

`ServerScriptService.BetaServer` holds eight `ModuleScript`s the studio side wrote in pass 152. They
are **mine**, not the game's. Each returns an empty table `{}` and says so on its first line:
`MiningService`, `GirlGear`, `DeepWell`, `VillageCavern`, `Guidance`, `SeamRush`, `CuttingHouse`,
`Wallet`. They exist only so `PhysicalMining`'s `WaitForChild` calls return instead of waiting for ever.
Replace them with the real modules when the maps run the game's own server script.
