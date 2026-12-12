# W02 and W03: the 103 word-grade nodes, ready for the save lock

The job the queue calls "grade letters on the 103 nodes". It changes the place, so it needs a save,
so it is written as a placement job. **Nothing here has run.** This file is the instruction and the
script; the side that holds the save lock runs it.

Written 12 Dec 2026 by the studio side. Node list: `plans/w02-w03-placement.md` section 4. No place
was opened, saved or published while this was written. `src` was not touched.

## What is wrong

The mining rule is one line per node: a letter from `I` to `V` in the `Grade` attribute, and the same
number in `GradeNumber`. The six nodes the build chat placed on each map in pass 139 follow it. The
**103 nodes that were already in the maps** carry a word instead: `Star`, `Outcrop`, `Lumi`, `Nyx`,
`Ashe`, `Orin`, `Vesper`. Each of those nodes also has a `Trigger` child with a copy of the word, so a
fix has to change both.

Counts: **W02 39 nodes** (Outcrop 20, Star 14, Lumi 2, Nyx 2, Ashe 1) and **W03 64 nodes** (Outcrop 34, Star 22, Orin 5, Vesper 3). Total 103.

## The letters, and why

The code only knows `I` to `V` (`Config.gradeNames`, BETA `src/shared/Config.luau`). No file maps a
word to a letter, so this is a decision, not canon, and it is written here so it can be argued with
before it runs:

- **`Outcrop` is I.** It is the plain face and the commonest word on both maps (54 of 103).
- **`Star` is II.** It is the second word on both maps (36 of 103).
- **The named ores take the letters above II, rarest name highest.** W02: `Lumi` III (2 nodes),
  `Nyx` IV (2), `Ashe` V (1). W03: `Orin` III (5), `Vesper` IV (3). A map's own named ores are its
  rarer seams, and how many nodes carry the name is the only evidence the place gives.

W03 has no `V` node under this rule. That is honest: its rarest name is `Vesper`, and four named
levels is what it has.

## Order, and the lock

`SAVE-LOCK.md` is the gate, and the same lock covers this job and the map save. Do it **in the same
lock window as the save** so the place is not saved twice.

1. Read `SAVE-LOCK.md`. If the holder is not you and the lock has not expired, stop and wait.
2. **W02 first.** Read the window title: it must say Hollow Lanterns, place `107283362385679`.
3. Run `plans/w02-w03-grades.luau` in Edit. It prints one summary line.
4. Run the count check in section 4. It must print **45 letters, 0 words**.
5. Do the save checks in `plans/w02-w03-placement.md` section 3, then save W02 once with the note
   `p139 ore, creatures, props, grade letters`.
6. Set `HOLDER` back to `nobody`, take the lock again for **W03** `86033568702773`, and repeat.
   The count check for W03 must print **70 letters, 0 words**.
7. Set `HOLDER` back to `nobody` and say on the board what was saved.

## 1. W02 Hollow Lanterns, 39 nodes

| node | word now | letter | number | position x, y, z |
| --- | --- | --- | ---: | --- |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_01` | Star | **II** | 2 | -123.1, -171.0, -142.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_02` | Star | **II** | 2 | -23.3, -171.0, -284.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_03` | Outcrop | **I** | 1 | -63.6, -106.0, -56.1 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_04` | Outcrop | **I** | 1 | 87.8, -106.0, -236.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_05` | Star | **II** | 2 | -413.1, -171.0, -498.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_06` | Star | **II** | 2 | -212.2, -106.0, -382.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_07` | Outcrop | **I** | 1 | -262.0, -106.0, -567.8 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_08` | Star | **II** | 2 | 78.3, -171.0, -773.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_09` | Star | **II** | 2 | 273.9, -106.0, -676.4 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_10` | Outcrop | **I** | 1 | 52.6, -106.0, -595.8 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_01` | Outcrop | **I** | 1 | 3.0, -236.0, -115.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_02` | Outcrop | **I** | 1 | -126.0, -236.0, -190.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_03` | Star | **II** | 2 | 3.0, -236.0, -264.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_04` | Outcrop | **I** | 1 | 50.2, -171.0, -157.2 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_05` | Star | **II** | 2 | -144.2, -106.0, -277.4 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_06` | Outcrop | **I** | 1 | -244.0, -236.0, -450.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_07` | Outcrop | **I** | 1 | -373.0, -236.1, -375.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_08` | Star | **II** | 2 | -373.0, -236.1, -524.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_09` | Outcrop | **I** | 1 | -330.0, -171.0, -354.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_10` | Outcrop | **I** | 1 | 200.8, -236.2, -639.2 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_11` | Outcrop | **I** | 1 | 56.9, -236.0, -677.7 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_12` | Star | **II** | 2 | 162.3, -236.1, -783.1 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_13` | Outcrop | **I** | 1 | 224.7, -236.0, -714.9 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_14` | Outcrop | **I** | 1 | 107.2, -171.0, -609.8 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_01` | Outcrop | **I** | 1 | -200.0, -280.0, -862.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_02` | Star | **II** | 2 | -262.0, -280.0, -872.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_03` | Outcrop | **I** | 1 | -345.0, -280.0, -880.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_04` | Star | **II** | 2 | -200.0, -280.0, -664.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_05` | Outcrop | **I** | 1 | -300.0, -280.0, -662.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_06` | Outcrop | **I** | 1 | -370.0, -280.0, -720.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_07` | Star | **II** | 2 | -215.0, -229.0, -876.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_08` | Outcrop | **I** | 1 | -263.0, -229.0, -671.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_09` | Star | **II** | 2 | -369.0, -229.0, -800.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_10` | Outcrop | **I** | 1 | -157.0, -229.0, -800.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_01` | Lumi | **III** | 3 | -215.0, -18.6, -360.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_02` | Nyx | **IV** | 4 | 205.1, -237.1, -680.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_03` | Nyx | **IV** | 4 | -395.1, -237.4, -460.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_04` | Ashe | **V** | 5 | 32.0, -237.1, -298.5 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_05` | Lumi | **III** | 3 | -80.8, -105.1, -403.7 |

## 2. W03 Lost Meridian, 64 nodes

| node | word now | letter | number | position x, y, z |
| --- | --- | --- | ---: | --- |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_01` | Outcrop | **I** | 1 | -90.0, -288.0, -1445.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_02` | Star | **II** | 2 | -90.0, -288.0, -1492.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_03` | Outcrop | **I** | 1 | -90.0, -288.0, -1539.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_04` | Star | **II** | 2 | -90.0, -288.0, -1586.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_05` | Outcrop | **I** | 1 | -90.0, -288.0, -1633.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_06` | Outcrop | **I** | 1 | 85.0, -288.0, -1520.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_07` | Star | **II** | 2 | 85.0, -288.0, -1567.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_08` | Star | **II** | 2 | 85.0, -288.0, -1614.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_09` | Star | **II** | 2 | -40.0, -288.0, -1655.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_10` | Outcrop | **I** | 1 | 40.0, -288.0, -1655.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_01` | Star | **II** | 2 | -13.0, -25.5, -202.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_02` | Outcrop | **I** | 1 | 20.0, -28.0, -192.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_03` | Outcrop | **I** | 1 | -23.0, -28.0, -174.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_04` | Outcrop | **I** | 1 | 24.0, -28.1, -166.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_05` | Outcrop | **I** | 1 | -48.0, 6.4, -148.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_06` | Star | **II** | 2 | 60.0, 6.4, -146.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_07` | Star | **II** | 2 | 16.0, -28.0, -142.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_08` | Outcrop | **I** | 1 | -13.0, -28.1, -140.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_09` | Outcrop | **I** | 1 | -34.0, -28.0, -124.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_10` | Outcrop | **I** | 1 | 29.0, -28.0, -114.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_11` | Outcrop | **I** | 1 | -12.0, -27.4, -112.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_12` | Outcrop | **I** | 1 | -52.0, 6.4, -106.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_13` | Outcrop | **I** | 1 | 62.0, 6.4, -96.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_15` | Outcrop | **I** | 1 | 64.0, 6.4, -64.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_16` | Outcrop | **I** | 1 | -50.0, 6.6, -32.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_17` | Star | **II** | 2 | 68.0, 6.6, -8.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_18` | Star | **II** | 2 | -40.0, 6.6, -6.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_19` | Star | **II** | 2 | -14.0, 3.1, 16.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_21` | Star | **II** | 2 | 14.0, 3.1, 18.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_22` | Outcrop | **I** | 1 | 68.0, 6.6, 20.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_24` | Star | **II** | 2 | -28.0, 6.6, 38.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_01` | Star | **II** | 2 | 0.0, -248.0, -770.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_02` | Star | **II** | 2 | -215.0, -188.0, -640.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_03` | Outcrop | **I** | 1 | 215.0, -188.0, -560.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_04` | Star | **II** | 2 | -215.0, -188.0, -1140.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_05` | Star | **II** | 2 | 215.0, -188.0, -1060.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_06` | Star | **II** | 2 | 620.0, -248.0, -760.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_07` | Star | **II** | 2 | 305.0, -188.0, -560.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_08` | Outcrop | **I** | 1 | 715.0, -188.0, -660.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_01` | Outcrop | **I** | 1 | -195.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_02` | Outcrop | **I** | 1 | -150.0, -248.0, -760.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_03` | Outcrop | **I** | 1 | -195.0, -248.0, -540.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_04` | Star | **II** | 2 | 195.0, -248.0, -680.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_05` | Outcrop | **I** | 1 | 160.0, -245.0, -400.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_06` | Outcrop | **I** | 1 | 60.0, -248.0, -345.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_07` | Outcrop | **I** | 1 | -195.0, -248.0, -1190.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_08` | Outcrop | **I** | 1 | -150.0, -248.0, -1260.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_09` | Outcrop | **I** | 1 | 195.0, -248.0, -1190.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_10` | Star | **II** | 2 | 195.0, -248.0, -940.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_11` | Outcrop | **I** | 1 | 60.0, -248.0, -1270.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_12` | Outcrop | **I** | 1 | 150.0, -248.0, -920.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_13` | Outcrop | **I** | 1 | 320.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_14` | Outcrop | **I** | 1 | 320.0, -248.0, -420.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_15` | Star | **II** | 2 | 730.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_16` | Outcrop | **I** | 1 | 730.0, -248.0, -420.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_17` | Outcrop | **I** | 1 | 400.0, -248.0, -760.0 |
| `Workspace.HG_Geodes.HG_Geode_01` | Orin | **III** | 3 | -70.0, 5.1, -233.1 |
| `Workspace.HG_Geodes.HG_Geode_02` | Orin | **III** | 3 | 76.0, 5.1, -189.9 |
| `Workspace.HG_Geodes.HG_Geode_03` | Orin | **III** | 3 | -170.1, -249.3, -900.0 |
| `Workspace.HG_Geodes.HG_Geode_04` | Vesper | **IV** | 4 | -100.1, -289.3, -1500.1 |
| `Workspace.HG_Geodes.HG_Geode_05` | Vesper | **IV** | 4 | 33.0, -29.4, -195.0 |
| `Workspace.HG_Geodes.HG_Geode_06` | Orin | **III** | 3 | -33.1, -29.3, -192.0 |
| `Workspace.HG_Geodes.HG_Geode_07` | Vesper | **IV** | 4 | -16.0, -29.3, -209.1 |
| `Workspace.HG_Geodes.HG_Geode_08` | Orin | **III** | 3 | 47.1, -29.3, -86.0 |

## 3. The script

`plans/w02-w03-grades.luau` holds the same 103 rows as Luau data. Run it in the map window in
**Edit**, one map per run, by pasting it into the Command Bar. Through the bridge, set the map
window's id first:

```
export ROBLOX_MCP_STUDIO_ID=<the map window's id>
python3 tools/beta_bridge.py luau --dm Edit --code-file plans/w02-w03-grades.luau
```

The file starts with `local MAP = "W02"`. Change that one line to `"W03"` for the second run. It does
not move, rename or reparent anything. It sets `Grade` and `GradeNumber` on the node, and `Grade` on
the `Trigger` child **only when the child already carries a `Grade` attribute**. A node it cannot find
is counted, not skipped silently.

It returns one line:

```
W02 set 39 miss 0 letter-left 0
```

- `set` nodes written, `miss` paths not found, `letter-left` nodes whose `Grade` is still not a
  letter. On W02 that is `39 / 0 / 0`; on W03 `64 / 0 / 0`.

## 4. The independent count check

Run this in the same Edit session after the script. It does not use the path list: it counts every
model in the place that has a `Grade` attribute.

```lua
local letters = { I = true, II = true, III = true, IV = true, V = true }
local good, word, example = 0, 0, ""
for _, d in ipairs(game:GetDescendants()) do
	if d:IsA("Model") and d:GetAttribute("Grade") ~= nil then
		if letters[d:GetAttribute("Grade")] then
			good += 1
		else
			word += 1
			if example == "" then example = d.Name .. "=" .. tostring(d:GetAttribute("Grade")) end
		end
	end
end
return string.format("letters %d words %d %s", good, word, example)
```

W02 must read **45 letters, 0 words**: the 39 fixed nodes plus the six pass 139 nodes. W03 must read
**70 letters, 0 words**. A different letter count means another graded model is in the place; words
must still be 0.

## 5. What not to do

- Do not rename the models or the `Trigger` child. The mining code finds nodes by name.
- Do not move a node. The save checks in `plans/w02-w03-placement.md` hold each one on real floor
  within 0.6 studs.
- Do not save without the lock, and do not publish a place version.
- Do not run with the wrong `MAP` value. W02 paths do not exist in W03: the script reports 39 misses
  and writes nothing.

## 6. What is not proven

- The script has not run. It was written against the paths in the placement file, not an open window.
- Nothing shows the letter changes a payout. No code in this repo reads a `Grade` attribute; the map
  place owns that read. This job brings the 103 nodes into the shape of the pass 139 nodes, no more.
