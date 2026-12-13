# TREE-CANOPY-FAULT - floating tops near the BETA spawn

Owner of the fix: **the build chat**. This page names the code sites and the tests.
Status: **fixed in code at `a2198d5`; open until the owner's eyes say so.** The code can no longer make a
floating top. Only one Play run and the owner's eyes close it.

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
| `RusticForms.luau` (pass 60) | `buildTree` builds `Tree trunk` and `Tree trunk split` at lines 114-118 | 5 `Canopy layer` slabs at line 143 | **the ground since `a2198d5`**: `groundUnder` casts down 300 studs at x, z and the base is `floorY - 0.6`. Before that commit it was the old canopy's height, with no ray |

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

This is the pass-102 bug that `TreeDepth` fixed in pass 104, and it was still live in `RusticForms`.

**Fixed in `a2198d5`:** `groundUnder` casts down 300 studs at the canopy's X and Z and the base is
`floorY - 0.6`. A spot with no ground builds no tree and hides the old canopy.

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

### 5. A 1-stud marker was a canopy

`RusticForms.luau:72` passed **any** `Part` with `Shape == Ball`, at any size and any colour, so the
39 `TreeSpot` markers in `HG_TreeSpots` (1 x 1 x 1, at y 43) could each become a tree 40 studs in the
air. `TreeDepth` already required 5 studs across; `RusticForms` did not.

**Fixed in `a2198d5`:** `looksLikeCanopy` rejects anything under 5 studs across.

### 6. Nothing runs near the spawn, and that is the point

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

## What the fix changes in the town

39 gnarled trees stand on their own ground. No tree moves sideways; only its base comes down. This is
every gnarled tree the v394 save holds: its spot, the height its base had, the ground under it, and
the drop.

| # | x | z | studs from the spawn | old base y | new base y | drop |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4741.1 | 808.3 | 741 | 49.2 | 12.0 | **37.2** |
| 2 | 4197.2 | 923.6 | 227 | 45.0 | 8.3 | **36.6** |
| 3 | 4655.1 | 883.5 | 659 | 48.1 | 12.1 | **36.0** |
| 4 | 4593.2 | 947.4 | 608 | 48.1 | 12.1 | **36.0** |
| 5 | 4455.8 | 1024.3 | 503 | 48.1 | 12.1 | **36.0** |
| 6 | 4324.0 | 887.3 | 333 | 36.1 | 0.1 | **36.0** |
| 7 | 4039.8 | 1116.6 | 307 | 48.0 | 12.0 | **36.0** |
| 8 | 3961.7 | 1116.6 | 307 | 48.0 | 12.0 | **36.0** |
| 9 | 3938.8 | 883.2 | 94 | 36.1 | 0.1 | **36.0** |
| 10 | 3910.8 | 857.2 | 100 | 36.1 | 0.1 | **36.0** |
| 11 | 3724.0 | 1109.3 | 406 | 79.0 | 43.0 | **36.0** |
| 12 | 3408.3 | 947.4 | 607 | 48.1 | 12.1 | **36.0** |
| 13 | 3361.0 | 947.7 | 653 | 79.0 | 43.0 | **36.0** |
| 14 | 3804.3 | 923.6 | 225 | 40.0 | 8.3 | **31.6** |
| 15 | 4248.8 | 439.2 | 448 | -89.0 | -120.0 | **31.0** |
| 16 | 4194.9 | 1100.3 | 348 | 43.0 | 12.0 | **31.0** |
| 17 | 4090.8 | 857.2 | 101 | 31.1 | 0.1 | **31.0** |
| 18 | 4072.8 | 789.2 | 76 | 31.0 | 0.0 | **31.0** |
| 19 | 4018.8 | 344.2 | 468 | -89.0 | -120.0 | **31.0** |
| 20 | 3920.9 | 1140.5 | 338 | 74.0 | 43.0 | **31.0** |
| 21 | 3806.6 | 1100.3 | 347 | 43.0 | 12.0 | **31.0** |
| 22 | 3677.5 | 887.3 | 331 | 31.1 | 0.1 | **31.0** |
| 23 | 3557.1 | 833.6 | 443 | 31.1 | 0.1 | **31.0** |
| 24 | 3535.4 | 1044.3 | 519 | 74.0 | 43.0 | **31.0** |
| 25 | 3400.0 | 754.5 | 603 | 43.0 | 12.0 | **31.0** |
| 26 | 3252.7 | 830.1 | 748 | 43.0 | 12.0 | **31.0** |
| 27 | 4747.9 | 830.4 | 748 | 38.0 | 12.0 | **26.0** |
| 28 | 4705.2 | 845.4 | 706 | 38.1 | 12.1 | **26.0** |
| 29 | 4640.5 | 947.7 | 655 | 69.0 | 43.0 | **26.0** |
| 30 | 4469.0 | 1046.1 | 524 | 69.0 | 43.0 | **26.0** |
| 31 | 4444.4 | 833.6 | 445 | 26.0 | 0.0 | **26.0** |
| 32 | 4346.2 | 1062.5 | 427 | 38.0 | 12.0 | **26.0** |
| 33 | 4277.5 | 1109.3 | 407 | 69.0 | 43.0 | **26.0** |
| 34 | 4062.8 | 883.2 | 95 | 26.1 | 0.1 | **26.0** |
| 35 | 3970.8 | 379.2 | 434 | -94.0 | -120.0 | **26.0** |
| 36 | 3928.8 | 789.2 | 75 | 26.1 | 0.1 | **26.0** |
| 37 | 3655.3 | 1062.5 | 426 | 38.0 | 12.0 | **26.0** |
| 38 | 3546.0 | 1020.6 | 500 | 38.1 | 12.1 | **26.0** |
| 39 | 3446.1 | 999.8 | 585 | 69.0 | 43.0 | **26.0** |

The two nearest to the spawn (94 and 100 studs) drop 36.0 studs. The biggest drop is 37.2 studs at
(4741.1, 808.3). None moves sideways, so nothing is re-seated and no extra change was made. If the
owner wants one of these trees somewhere else, that is his word; this fix does not decide it.

**Which builder's look shows is a second question, and this fix does not settle it.** Both `TreeDepth`
and `RusticForms` build trees at the same spots. Now that hidden parts are skipped, the builder that
runs first hides the old crowns and the second stands down, so the town shows one look, not both.
Which one wins depends on the boot order. Before this fix both built, and the second one floated. The
build chat should give the trees one owner; that is a look decision, not a fault.

## The Play check the studio chat runs to close this

1. Open BETA in Studio and press Play. Wait until the town and its trees are built.
2. Export the parts, with the Studio bridge open:
   `python3 tools/p142_parts_export.py captures/snapshots/parts-<stamp>.json`
3. Run the rule: `python3 scripts/tree_canopy_check.py captures/snapshots/parts-<stamp>.json`
4. A pass reads `TREE CANOPY OK`. A fault prints each canopy with its position, its height and its
   distance from the spawn, and exits 1.

The rule: a visible canopy within 200 studs of the spawn must have a visible trunk whose top is within
8 studs below its bottom, within 12 studs sideways. A hidden canopy does not count. The spawn is
`HG_Spawn`, or (4000, 812) if that part is missing.

## What this page does not prove

- **No Play run here.** This side has no Studio, so the fix is read from the code and its tests. The
  position of every gnarled tree is measured from the save; the count of floating trees before the fix
  is not, because the gnarled parts are built at run time and are not in the file.
- **The fix is not a picture proof.** Only the owner's eyes close the row. The export above is the
  evidence the studio chat hands him.
- **The garden canopies are still not this fault.** 368 `Layered canopy` and 22 `Garden canopy` parts
  sit in `HG_HangingGardens`, `HG_LaneGarden` and `HG_AbyssVeil`, which neither builder scans, and 271
  of the 396 canopy-named parts have no trunk by design. Do not hide them.
