# TREE-CANOPY-FAULT - floating tops near the BETA spawn

Owner of the fix: **the build chat**. `src` is theirs, and this page does not edit it.
Status: **open, cause found, fix not written.** Nothing here is closed by a save or a report.

## What the owner sees

Tree tops with no trunk under them, near the spawn in BETA.

## What the saved place says (BETA v394, read with `scripts/place_diff.py`)

| read | number |
| --- | --- |
| parts named like a canopy in the place | 396, all under `Workspace.HG_Town_G0` |
| giant trees in `Workspace.HG_Town_G0.HG_Giant_Trees` | 39 `GiantTrunk`, 156 `GiantCrown`, 117 `GiantRoot` |
| nearest giant crown to the town spawn (4000, 812) | 65.3 studs, at y 32.1, 17 x 15 x 17 |
| the next seven crowns | 69.9 to 84.8 studs from spawn, at y 32.1 to 41.0 |
| their trunks | centre y 14.1 or 16.5, height 28 or 33, so the base sits at y 0.1 |
| crowns within 400 studs of the spawn | 61 |

**The place is not floating.** Every giant crown is 10.3 studs or less from a trunk, and the trunk
base is on the ground at y 0.1. A 17-stud crown at y 32 sits on a 28-stud trunk: that is a tree, not
a fault. So the fault is not in the saved parts. It is built at run time.

## How a tree is put together today

Two builders both scan the same three groups, `Foliage`, `HG_Giant_Trees` and `HG_TreeSpots`:

| builder | trunk | canopy | base of the tree |
| --- | --- | --- | --- |
| `TreeDepth.luau` (pass 104) | `TreeDepth.tree` builds 3 `Tree trunk` segments at lines 84-100, the part at 89 | 15 `Canopy dark/mid/light` parts at lines 143-145 | **the ground**: a ray straight down from y 300, lines 192-201, planted at `floor - 0.6` at line 289 |
| `RusticForms.luau` (pass 60) | `buildTree` builds `Tree trunk` and `Tree trunk split` at lines 114-118 | 5 `Canopy layer` slabs at line 143 | **the old canopy**: line 188 passes `canopy.Position - Vector3.new(0, canopy.Size.Y * 0.4, 0)`, with no ray at all |

Each builder builds its trunk and its canopy in the same function, around the same `base` CFrame, so
a tree from either builder has its own trunk. A canopy can only stand alone when the **base** is
wrong, or when an **old** canopy is left visible.

## The causes, in order of size

### 1. `RusticForms` builds every new tree at the old canopy's height

`RusticForms.luau:188`:

```lua
buildTree(canopy.Position - Vector3.new(0, canopy.Size.Y * 0.4, 0), big and 1.8 or 1.0, dead, treeFolder, s)
```

The base is the old canopy centre, lowered by 40% of the canopy height. For a giant crown at y 32
and 15 studs tall that is y 26. The trunk then runs from 26 upward, the roots sit at 26 in open air,
and the five canopy slabs land at y 38 to 45. The old crown is hidden a few lines later, so what is
left is a complete tree hanging 26 studs above the ground. The giant trees sit 65 to 85 studs from
the spawn, which is exactly where the owner sees it.

This is the pass-102 bug that `TreeDepth` fixed in pass 104, and it is still live in `RusticForms`.

**Fix shape:** give `Forms.trees()` the same probe `TreeDepth` uses. Ray down from y 300 at the
canopy's X and Z, and pass `Vector3.new(x, floor - 0.6, z)` as the centre. If the ray finds no floor,
or the four points a stud around it spread more than 4 studs, do not build there; hide the old canopy
and skip.

**Test:** `scripts/test/test_tree_canopy.py`, source rule 1. Read `RusticForms.luau` and fail if any
`buildTree(` call passes `canopy.Position` straight in, or if the file has no `workspace:Raycast`
before its first tree part. This runs with no Studio, in the suite.

### 2. `RusticForms` rebuilds canopies that `TreeDepth` already hid

`RusticForms.luau:84-99` (`collect`) sorts parts by name, size and colour only. It never reads
`Transparency`. `TreeDepth` hides every crown within 26 studs of a planted cluster at
`TreeDepth.luau:315-319`, and both builders run in the same boot (`GirlCards.luau:482` for
`TreeDepth`, `VillageCavern.luau:1186` for `RusticForms`). So `RusticForms` finds 39 invisible crowns
at 26 to 45 studs in the air and builds 39 more trees there, on top of the ones `TreeDepth` already
planted on the ground. The hidden crowns stay hidden; the new floating trees do not.

**Fix shape:** `collect` skips any part with `Transparency >= 1` or with `HG_HidBy` set. One line in
the loop at `RusticForms.luau:88`.

**Test:** source rule 2. Fail if `collect` has no transparency test, and fail if any part in the
three groups carries `HG_HidBy` yet is used as a cluster centre.

### 3. The hide radii do not match, so a crown can lose its trunk and stay visible

`RusticForms.luau:193-204`: a canopy is hidden when it is **within 26** studs of the cluster centre,
and a trunk is hidden when it is **within 30**. A trunk at 27 to 30 studs loses its cover while the
crowns around it stay visible. The same 26-stud merge also splits one giant tree into up to four
"trees", because its four crowns sit up to 10.3 studs apart but its canopy spread is wider than 26.

**Fix shape:** one radius for both, and hide by the tree's own set: collect a canopy and its trunk
into one record, then hide that record whole, at 40 studs.

**Test:** source rule 3: the two radii must be the same named constant, and `hidden` must count
canopy and trunk from the same record.

### 4. `TreeDepth` leaves a skipped old canopy visible

`TreeDepth.luau:299-312` records a cluster as skipped when the probe finds no floor or a slope over
4 studs. The replacement tree is planted 8 to 44 studs away at lines 327-350, but the skipped canopy
itself is never hidden. If it is more than 26 studs from any planted cluster it stays visible: a
canopy with no trunk, exactly the picture the owner reports. Over the abyss and the cliffs, where the
probe finds nothing, this is the common case.

**Fix shape:** in the skip branch, set `Transparency = 1`, `CastShadow = false` and
`HG_HidBy = "TreeDepth"` on the skipped canopy, the same three lines the planted branch uses.

**Test:** source rule 4: every `table.insert(skippedList` must be followed, in the same branch, by
the hide lines; and a dump rule (below) that finds no visible canopy without a visible trunk.

### 5. Nothing runs near the spawn, and that is the point

`grep -n "spawn"` over both files returns nothing. There is no spawn clearing, no town-only cull, no
"do not grow inside the wall" rule, and no code that cuts a trunk near the spawn. Nothing is being
deleted. The trees near the spawn are simply the nearest giant trees, and they float because of
causes 1 and 2. **Do not look for a culling rule; there is none.**

## The dump test that catches the picture itself

`scripts/test/test_tree_canopy.py`, dump rule. It runs on a Play parts export (`parts.json`, the same
file `place_snapshot.py take` reads) and never needs Studio:

1. Take every part within **200 studs** of `HG_Spawn` (4000, 0.5, 812) with `Transparency < 1` whose
   name contains `canopy` or `crown`.
2. For each, look for a visible part whose name contains `trunk` whose top is within **8 studs** below
   the canopy's bottom, within **12 studs** horizontally.
3. Fail with each part's path, position and height, and the count. The owner's rule is one line: no
   canopy without a trunk within 200 studs of spawn.

## What this page does not prove

- **No count of the floating trees yet.** The gnarled trees are built at run time and are not in the
  v394 file, so the number of them has to come from one Play run's parts export. The build chat has
  Studio; this side does not. The cause is read from the code, not guessed.
- **No fix landed.** This page names the four code sites and one test. The build chat lands them.
- **The garden canopies are not this fault.** 368 `Layered canopy` and 22 `Garden canopy` parts sit in
  `HG_HangingGardens`, `HG_LaneGarden` and `HG_AbyssVeil`, which neither builder scans. They are
  garden decoration, and 271 of the 396 canopy-named parts have no trunk by design. Do not hide them.
