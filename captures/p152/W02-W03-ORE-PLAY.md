# Pass 152 - the ore scripts and the six nodes are in W02 and W03, and both are saved

Versions: **W02 v37**, **W03 v40**, both SAVE ACK. Nothing published. Lock held by BUFFY, then freed.
Places: Hollow Lanterns `107283362385679`, Lost Meridian `86033568702773`. BETA was not opened.

## 1. What went into each place

The two maps had no server script at all beyond their own travel doors. They already had the six ore
nodes (`HG_Ore_W02_01..06`, `HG_Ore_W03_01..06`), 21 parts each, with `Grade` I to V,
`GradeNumber`, `Hits` 3, `SeamTier` `stone`, `Stage` 0 - so the node set was right and only the wiring
was missing.

| what | name | source |
|---|---|---|
| mining rule | `ServerScriptService.BetaServer.PhysicalMining` | copy of `src/server/PhysicalMining.luau`, byte for byte |
| core maths | `ReplicatedStorage.Shared.Mining` | copy of `src/shared/Mining.luau` |
| grade rule | `ReplicatedStorage.Shared.GradeLabel` | copy of `src/shared/GradeLabel.luau` |
| the six nodes | `workspace.BETA_Nodes` | the six models moved whole out of `Workspace.HG_Ore_W0N`; the folder stays, empty |
| node flag | `Cavern` = true on each | `nearestSeam` reads only `Cavern` children of `workspace.BETA_Nodes` |
| the swing | `StarterPack.Pickaxe`, `ToolId` = `pickaxe` | a tool with one `Handle`; without it the strike is refused by design |

## 2. What Play showed, one node per map

| reading | W02 | W03 |
|---|---|---|
| pickaxe in the hand | yes, `ToolId` pickaxe | yes, `ToolId` pickaxe |
| node mined | `HG_Ore_W02_02`, grade **II** | `HG_Ore_W03_02`, grade **II** |
| three swings | 1/3 **CRACKED**, 2/3 **CHIPPED**, 3/3 **BROKEN** | the same three stages |
| the break | `[Mining] seam broke in 3 hits, stage=BROKEN, tier=stone` | the same line |
| the drop | `GemCore` at **2.8** studs from the node, prompts `Cut core` and `Take core` | `GemCore` at **2.8** studs, the same two prompts |
| the console | `[Mining] core pops out for Mundane_Lion, cut prompt E, take prompt Q, GemCore` | the same line |
| the six nodes read | I/1, II/2, II/2, III/3, IV/4, V/5, all `Cavern` true | the same six |

**The grade is not on the screen.** `popCore` passes the node's grade to the core only when `Grade` is
a **number**; both maps keep it as a **letter**, so the core gets a random letter from
`Shared.Mining`. The label stays inside the core row, and only the bag and the bench read it
(`GradeLabel.of`), which are out of bounds for this job. The node's own label - the numeral a player
walks to - reads II. A core that shows the node's letter needs one line in `popCore`, and that file is
the build side's.

## 3. What broke

1. **`PhysicalMining` cannot run alone.** After the last swing it calls eight siblings with
   `WaitForChild` and **no timeout**: `MiningService`, `GirlGear`, `DeepWell`, `VillageCavern`,
   `Guidance`, `SeamRush`, `CuttingHouse`, `Wallet`. In a map without them the swing thread waits for
   ever - the console said `Infinite yield possible on ... WaitForChild("MiningService")` - and the
   broken seam never drops its core.
2. **The fix used here: eight placeholders.** `BetaServer` now holds those eight names as
   `ModuleScript`s that return `{}`, each with a first line that says it is a placeholder. The swing
   then finishes, and the Shards, the dust and the guidance do nothing in a map place. They are
   placeholders, not the game, and they are named on every one.
3. **The first run hung the server.** A strike inside `execute_luau` never returned, and the bridge
   answered HTTP 524. Later strikes ran in `task.spawn`, so the call returns and the seam still takes
   its hits.
4. **The maps' own `HG_TravelDoors` waits for a `Save` module in `BetaServer`** that these places never
   had - `Infinite yield possible on 'ServerScriptService.BetaServer:WaitForChild("Save")'`. That was
   already true before this pass, because there was no `BetaServer` at all. Travel doors are not
   proven in either map, and this pass did not change them.

## 4. The last W02 look block

The 3 to 40 stud band is **empty** of parts the seating rule may move. What is left in W02:

| class | count |
|---|---|
| seated on a real surface, no design call | **0** |
| refused, a part in the landing box (`FarLight`, `GlowCaps`, `Rod`, `RootClump`, `Rod`) | **5** |
| touch nothing at 0.12 but have a neighbour within 2.5 studs | **20** in 3 to 40, **11** in 40 to 120 (`Cap` 3.3, `Stem` 24.6, `Scree` 8.2, `SporeField` 66.5 ...) |
| touch nothing and float 120 or more | **5** |
| floating 40 to 120, already your word: layout | 19 |

The next band is the **neighbour class**: 20 parts in 3 to 40 that hold to nothing but sit 2.5 studs
or less from another part. A stem under its own cap is one of them. Whether "attached to a neighbour"
counts as supported is a design call, not a measurement.

## 5. The W02 walk, in Play

| node | lowest part against the floor | parts inside its own box |
|---|---|---|
| `HG_Ore_W02_01` | **-0.48** (sunk in, as the plan says) | 0 |
| `HG_Ore_W02_02` | -0.50 | 0 |
| `HG_Ore_W02_03` | -0.50 | 0 |
| `HG_Ore_W02_04` | -0.50 | 0 |
| `HG_Ore_W02_05` | -0.47 | **4**: 3 `Rail` of `HG_BasinCrossing` |
| `HG_Ore_W02_06` | -0.48 | **3**: 3 `SpiralStep` and `ShaftCore` of `HG_Hollow_Deep` |

Every node stands on the floor and none floats. **Two nodes share space with other geometry:** 05
sits in the basin rail, 06 in the spiral stair. The character walked the row at **8.0 to 8.2 studs** in
1.8 s on each step, `Running`, and stopped **3.8 to 4.0** studs from each node with no stall.

The floor gap is measured from the lowest part down to the floor, so a negative number is a part sunk
below the floor line - the seam rock is built that way.
