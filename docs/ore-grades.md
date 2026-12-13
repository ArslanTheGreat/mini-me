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
