# Ore grades on a map, and the drop contract

Master's rule: **one letter a node, roman numerals.** A node wears `Grade` as a string, `I` to `V`, and
nothing else. The core table counts in 1 to 5, so one function turns the letter back into a number.

## Who does what

| file | job |
|---|---|
| `src/server/OreNodes.luau` | adopts `workspace.HG_Ore_<map>`, gives each node its letter, `GradeNumber`, `Hits` and `SeamTier` |
| `src/shared/GradeLabel.luau` | `GradeLabel.number('III') -> 3` and `GradeLabel.letter(3) -> 'III'` |
| `src/server/PhysicalMining.luau` | looks in `BETA_Nodes` **and** every `HG_Ore_<map>` folder, and pays the node's letter |

Six nodes a map, so the six letters run I, II, III, IV, V and then one letter again. A node that already
wears a letter keeps it; a node with no letter, or with something that is not one, gets the next letter in
order. Nothing is built, moved or deleted: the map keeps its geometry.

`SeamTier` is set to `"seam"`, which is a row of `Config.nodes`, so a map node is cut by the same strike,
with the same three hits and the same regrow, as a seam in the town.

## What was measured (pass 146, one Play run)

The two map places are separate Studio windows that this chat cannot open, so the contract was run on a
six-node rig named `HG_Ore_W02` and `HG_Ore_W03` in BETA, then removed:

```
rig W02: 6 nodes, grades I, II, III, IV, V, III, six=true
rig W03: 6 nodes, grades I, II, III, IV, V, III, six=true
cut HG_Ore_W02 node 3 grade III -> core GradeName III (Grade 3)
cut HG_Ore_W03 node 5 grade V   -> core GradeName V (Grade 5)
rigs removed; HG_Ore_ folders left: 0
```

A core now says its own grade (`core:SetAttribute("GradeName", ...)`) so a cut can be checked from outside.

## The 23-node reconciliation (repo only, 2026-12-16)

**Status: the 23 nodes cannot be proven from workspace data; `Config.nodes` is unchanged and no place was opened or saved.**
No datamodel export of W02 (`107283362385679`, latest saved v41) or W03 (`86033568702773`, latest saved v42) is in
this workspace, so the current nodes, letters, positions and attributes cannot be checked against either place.
The candidate list below is assembled from repo records only: `captures/p134/MAP-GROUND.md`,
`plans/w02-w03-placement.md`, `captures/p152/W02-W03-ORE-PLAY.md`,
`captures/p153/W02-W03-NODES-CREATURES-BAND.md`, `plans/w02-w03-grades.md` and the 2026-12-12 18:58 PARTNER
entry on `BOARD-BUFFY.md`.

### What `Config.nodes` is, and why it is not a node list

`Config.nodes` is a four-kind legacy table, keyed by node **kind**, not by node name:

| kind | hits | regrow | other |
| --- | ---: | ---: | --- |
| `tutorial` | 3 | 5 | `guaranteedCore = true`, `pick = 1` |
| `tier1` | 3 | 45 | `pick = 1` |
| `tier2` | 3 | 60 | `pick = 2` |
| `seam` | 3 | 75 | `pick = 1`, `linked = 3` |

Readers in the repo: `Mining.nodeKind(kind)` returns `Config.nodes[kind]` (`src/shared/Mining.luau:56`, with no
caller in `src` today per `docs/MODULE-CONTRACT.md`); `PhysicalMining.popCore` reads
`Config.nodes[kind].guaranteedCore` with `kind = seam:GetAttribute("Kind")` (`src/server/PhysicalMining.luau:724`);
and the tutorial seam setup reads `Config.nodes.tutorial.regrow` (`src/server/PhysicalMining.luau:1110`). There is
no name, position, grade letter or fragment column in `Config.nodes`.

`Config.nodeLayout` is the only code list of placed nodes: 1 tutorial, 6 tier1, 2 tier2 and 3 seam = 12 town nodes
in Sunlit Ledge. Map ore is a different shape: `OreNodes` adopts models in `Workspace.HG_Ore_<map>` and writes
`Grade`, `GradeNumber`, `Hits` and (only when missing) `SeamTier = "seam"`; `PhysicalMining` pays the node's
`Grade` letter and reads its strike attributes. Pass 153 records the six pass-139 nodes with `SeamTier = "stone"`,
which is not a key in `Config.nodes`; `docs/ore-grades.md` above calls `SeamTier = "seam"` a `Config.nodes` row,
but the code indexes `Config.nodes` by `Kind`, not `SeamTier`.

**Consequence:** replacing the four kind rows with 23 per-node rows would break current readers. Any later
reconciliation must keep the four kinds and add a separate per-node manifest (or change readers and tests in the
same commit).

### What the extracted places actually hold

| export | place | extracted | content |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/extracted/datamodel.json` | `hiddengems_m0` `103313615111046` | `2026-12-10T22:43:07Z` | 82 parts; 0 ore or node models |
| `projects/hidden-gems-beta/extracted/village/village-datamodel.json` | `Place2` (BETA) `102583151469622` | `2026-12-10T23:13:02Z` | 18,509 parts, 42 scripts; exactly 12 node parts, all `Workspace/HG_Town_G0/F_SunlitLedge/Node_*`: `Node_T0_Tutorial`, `Node_T1_1` to `Node_T1_6`, `Node_T2_1`, `Node_T2_2`, `Node_Seam_1` to `Node_Seam_3` |

The BETA export has no `HG_Ore_*`, `HG_Mushroom*` or `HG_Geode*` model, and the extract has no `Grade` or
`SeamTier` attribute data. Its embedded `ReplicatedStorage/Shared/Config` is older than the repo copy
(`version beta-0.1`, `tier1 hits = 2`, `tier2 hits = 4`). Neither export is W02 v41, W03 v42 or current BETA v755, so
neither can prove the 23 nodes.

### The 23 candidate nodes (docs only, not read back from a place)

Letters in the `letter` column are what the repo plans or records: pass 152 read the 12 pass-139 nodes as
`I`, `II`, `II`, `III`, `IV`, `V` on both maps; pass 153 kept W02 `_05` at `IV` and `_06` at `V`; the 8 kept
word-grade nodes take the proposed mapping in `plans/w02-w03-grades.md` (Outcrop I, Lumi III, Nyx IV, Orin III).

| # | map | node | letter | position x, y, z | repo evidence |
| ---: | --- | --- | --- | --- | --- |
| 1 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_01` | I | -2.3, 2.3, -42.6 | `plans/w02-w03-placement.md` section 1; pass 152 read |
| 2 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_02` | II | -2.3, -6.0, -124.9 | same |
| 3 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_03` | II | -17.4, -6.0, -240.2 | same |
| 4 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_04` | III | -42.3, -22.2, -320.0 | same |
| 5 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_05` | IV | 17.8, -24.3, -436.1 | moved in pass 153 (v38); grade IV/4, Hits 3, SeamTier stone |
| 6 | W02 | `Workspace.HG_Ore_W02.HG_Ore_W02_06` | V | 9.4, -59.6, -494.1 | moved in pass 153 (v38); grade V/5, Hits 3, SeamTier stone |
| 7 | W02 | `Workspace.HG_Mushroom_Ore.HG_Mushroom_01` | III | -215.0, -18.6, -360.0 | keep in `p134`; word Lumi, planned III in `w02-w03-grades.md` |
| 8 | W02 | `Workspace.HG_Mushroom_Ore.HG_Mushroom_03` | IV | -395.1, -237.4, -460.0 | keep in `p134`; word Nyx, planned IV |
| 9 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_01` | I | -200.0, -280.0, -862.0 | keep in `p134`; word Outcrop, planned I; parked mine |
| 10 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_03` | I | -345.0, -280.0, -880.0 | same |
| 11 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_05` | I | -300.0, -280.0, -662.0 | same |
| 12 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_06` | I | -370.0, -280.0, -720.0 | same |
| 13 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_08` | I | -263.0, -229.0, -671.0 | same |
| 14 | W02 | `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_10` | I | -157.0, -229.0, -800.0 | same |
| 15 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_01` | I | 40.2, 1.0, -15.1 | `plans/w02-w03-placement.md` section 1; pass 152 read |
| 16 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_02` | II | 42.6, -2.0, 12.6 | same |
| 17 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_03` | II | -120.0, -2.0, 10.0 | same |
| 18 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_04` | III | -99.8, -2.4, -45.0 | same |
| 19 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_05` | IV | -159.8, -2.1, -105.1 | same |
| 20 | W03 | `Workspace.HG_Ore_W03.HG_Ore_W03_06` | V | -209.9, -2.3, -154.9 | same |
| 21 | W03 | `Workspace.HG_Geodes.HG_Geode_01` | III | -70.0, 5.1, -233.1 | keep in `p134`; word Orin, planned III |
| 22 | W03 | `Workspace.HG_Geodes.HG_Geode_03` | III | -170.1, -249.3, -900.0 | keep in `p134`; word Orin, planned III |
| 23 | W03 | `Workspace.HG_Geodes.HG_Geode_08` | III | 47.1, -29.3, -86.0 | keep in `p134`; word Orin, planned III |

Totals: W02 = 14 (6 pass-139 nodes + 2 kept mushrooms + 6 deep Outcrop), W03 = 9 (6 pass-139 nodes + 3 kept
geodes), total 23. Outside the 23: the other 4 W02 deep nodes (`HG_Ore_Deep_02`, `_04`, `_07`, `_09`, word
Star), the retired mushrooms `_02`, `_04`, `_05`, the retired geodes `_02`, `_04`, `_05`, `_06`, `_07`, and the
other ServerStorage word-grade nodes covered by the 103-node job.

### Nodes in one list only

- **Code vs the 23:** none of the 23 appears in `Config.nodes` (it has four kind rows and no node names).
  `Config.nodeLayout` lists 12 town nodes only; none of the 23 is in `Config.nodeLayout`.
- **Extracted place vs the 23:** none of the 23 appears in either extracted datamodel; the BETA extract holds only
  the 12 `Node_T0_Tutorial` / `Node_T1_*` / `Node_T2_*` / `Node_Seam_*` town parts in `F_SunlitLedge`.
- **W03:** W03 has no row in `Config.nodes`, no row in `Config.nodeLayout`, and no node in the extracted place.
  Its 9 candidates exist only in repo docs. W03 has no deep Outcrop node in the 23, and its old word-grade nodes
  have no `Star` word and no V (Orin and Vesper only); its only V in the 23 is `HG_Ore_W03_06`.

### Disagreements found

1. **Shape:** a four-kind table with hits/regrow/pick versus 23 named place models with a `Grade` letter, an
   optional `Trigger` child, position and `SeamTier`. No per-node data exists in `Config.nodes` to line up.
2. **Count provenance:** 23 comes from one board message (2026-12-12 18:58: "6 Outcrop, 2 mushrooms, 3 geodes
   and 12 new = 23 nodes"), not from a saved place export or a read-back. No SAVE ACK records a 23-node count.
3. **Parked deep nodes:** 6 of the 23 are `Workspace.HG_DeepHall_C.HG_Ore_Deep.*` in the parked mine.
   `plans/BOOFY-CLAIM.md` says "do not grade a deep or `ServerStorage` node while the mine is parked" and
   `plans/QUEUE-BUILD.md` parks the deep halls, yet the 23 count includes those 6 Outcrop nodes and
   `plans/w02-w03-grades.md` plans letter I for them. Their membership in the 23 is unresolved.
4. **Grade script not proven:** `plans/w02-w03-grades.md` says "Nothing here has run". Pass 152 read the 12
   pass-139 nodes as letters `I` to `V`; the 2 kept mushrooms and 3 kept geodes still carry word grades
   (`Lumi`, `Nyx`, `Orin`) in every repo record, and their planned letters (III, IV; III) are proposals, not canon.
   The queue's claim that the place carries 23 nodes with letters I to V is not backed by an export in this workspace.
5. **Position drift:** `plans/w02-w03-placement.md` section 1 still lists the old W02 `_05` at
   `10.1, -25.5, -417.6` and `_06` at `5.1, -62.1, -489.8`; pass 153 moved them to `17.8, -24.3, -436.1` and
   `9.4, -59.6, -494.1` (its "before" values also differ: `10.1, -23.3, -417.6`, `5.1, -59.8, -489.8`).
   `p134` positions are rounded and differ slightly from the pass 152/153 readings (for example `HG_Geode_08`
   at 47, -28, -84 versus 47.1, -29.3, -86.0; `HG_Mushroom_01` at -215, -19, -361 versus -215.0, -18.6, -360.0).
6. **Hits and tier mismatch:** repo `Config.nodes` has `tier1 hits = 3` and `tier2 hits = 3`, while
   `projects/hidden-gems-beta/docs/ECONOMY.md` section 4 and the extracted BETA Config say `tier1 hits = 2`,
   `tier2 hits = 4`. The pass-139 nodes carry `SeamTier = "stone"`, which is not a `Config.nodes` row.
7. **Letter order:** `OreNodes.letter(index)` cycles `I, II, III, IV, V, I`, but the place records read
   `I, II, II, III, IV, V` on both maps. Existing letters are kept by `OreNodes.dress`, so a node that already
   wears its letter is safe; a missing letter would be given `I` for node 6 instead of `V`.

### What is missing, and the exact Studio read needed

Missing from this workspace:

- Saved node exports for W02 `107283362385679` (v41), W03 `86033568702773` (v42) and BETA `102583151469622`
  (current v755) with each model's path and attributes.
- A read-back proving whether `plans/w02-w03-grades.luau` ever ran, which nodes remain after the keep/retire
  lists, which word grades remain, and whether the 6 parked deep Outcrop nodes belong in the 23.

Read needed (Studio, Edit mode, read-only; no save or publish):

1. In W02 `107283362385679` and W03 `86033568702773`, enumerate every Model with a `Grade` attribute, and every
   child Model of `Workspace.HG_Ore_W02`, `Workspace.HG_Ore_W03`, `Workspace.HG_Mushroom_Ore`,
   `Workspace.HG_Geodes`, `Workspace.HG_DeepHall_C.HG_Ore_Deep`, `ServerStorage.HG_Ore_Nodes` (W02) and
   `ServerStorage.HG_OreNodes` (W03). For each model report: full path, `Name`, `Grade`, `GradeNumber`, `Hits`,
   `SeamTier`, `DamageStage`, `Pick`, class, pivot/position, whether a `Trigger` child exists and its `Grade`.
2. Report counts over the whole place: Models whose `Grade` is a letter versus a word; whether the 103-node
   letter pass ran (expected W02 45 letters / 0 words, W03 70 letters / 0 words if it ran), which mushrooms and
   geodes still exist, and all 10 W02 `HG_Ore_Deep` nodes (`_01` to `_10`) plus whether the deep nodes count in
   the 23 while the mine is parked.
3. In BETA `102583151469622` (current v755), confirm `ReplicatedStorage/Shared/Config` matches repo `src`
   (`version canon-0.1`, the four `Config.nodes` rows above) and list any `BETA_Nodes` / `HG_Ores` `Grade`
   models that overlap the 23. The old 2026-12-10 extract is not current and shows none of the 23.
4. Save the Model list (path, attributes, position, `Trigger`) as a JSON export in
   `projects/hidden-gems-beta/extracted/` or `captures/`, so a focused test can guard the exact 23 rows.

After that read proves the rows, the smallest safe code change is to keep the four kind rows for the existing
readers and add a separate per-node manifest (name → letter/number, position, hits, seam tier, pick) with a test
against the export. `Config.nodes` stays unchanged until then.
