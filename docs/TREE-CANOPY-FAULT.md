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

## Reading with the crown removal

**The removal already ran: BETA v403, `495187d`, takes all 135 parts out of the place.** The plan in
`captures/p154/beta-crown-removal-plan.luau` (`ea41f3f`) held 135 parts:
112 `GiantCrown`, 22 `Layered canopy`, 1 `Layered green crown`. The two groups are not the same thing.

**The 23 `Layered` parts are leftovers.** They sit in `HG_HangingGardens.Switchback outcrops` (4),
`HG_LaneGarden` (18) and `HG_SwitchbackMistGarden.Cliff gardens` (1). Neither builder scans those
groups, so this fix does not touch them, they stay wrong after it, and removing them is the only thing
that fixes them. **Run that part of the plan.**

**The 112 `GiantCrown` parts are the seeds, and removing them deletes trees.** Both builders decide
where a tree goes by finding a canopy. Every one of the 39 gnarled trees is seeded by the crowns of one
giant tree. Read against the v394 save, the 112 rows fall into those 39 groups like this:

| what happens to the spot | trees |
| --- | --- |
| every crown at the spot is in the plan | **20** - no crown left, so no tree is built |
| one or more crowns are left | 16 - a tree still builds |
| ... and the first crown is removed, so the seed changes | 11 - the tree moves 9.9 to 20.2 studs sideways |
| no crown at the spot is in the plan | 3 - no change |

So the 112 crowns are not leftovers. They are the only record of where those trees stand, and the
code hides them as soon as it builds the tree at that spot. Removing them is not a clean-up: it takes
20 trees out of the town, moves 11 more sideways, and leaves 8 where they stand.

**What this means now, one line:** the 23 `Layered` rows did the right thing; the 112 `GiantCrown` rows
were already out at v403, so 20 of the 39 spots had no crown and built no tree. That is fixed at
`3b69dc1`: the spot list in the repo seeds all 39 again, and no builder needs a crown to know where a
tree stands.

## What the fix changes in the town

39 gnarled trees stand on their own ground. No tree moves sideways because of the tree fix; only its
base comes down. This is every gnarled tree the v394 save holds: its spot, the height its base had,
the ground under it, the drop, and what the crown removal leaves of it (see the section above).

| # | x | z | studs from the spawn | old base y | new base y | drop | crowns in the removal plan | still applies after both changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4741.1 | 808.3 | 741 | 49.2 | 12.0 | **37.2** | 3 of 3 | no: the tree goes |
| 2 | 4197.2 | 923.6 | 227 | 45.0 | 8.3 | **36.6** | 0 of 4 | yes, same spot |
| 3 | 4655.1 | 883.5 | 659 | 48.1 | 12.1 | **36.0** | 4 of 4 | no: the tree goes |
| 4 | 4593.2 | 947.4 | 608 | 48.1 | 12.1 | **36.0** | 3 of 4 | yes, and it shifts 20 studs |
| 5 | 4455.8 | 1024.3 | 503 | 48.1 | 12.1 | **36.0** | 4 of 5 | yes, and it shifts 18 studs |
| 6 | 4324.0 | 887.3 | 333 | 36.1 | 0.1 | **36.0** | 3 of 4 | yes, same spot |
| 7 | 4039.8 | 1116.6 | 307 | 48.0 | 12.0 | **36.0** | 4 of 4 | no: the tree goes |
| 8 | 3961.7 | 1116.6 | 307 | 48.0 | 12.0 | **36.0** | 4 of 4 | no: the tree goes |
| 9 | 3938.8 | 883.2 | 94 | 36.1 | 0.1 | **36.0** | 4 of 4 | no: the tree goes |
| 10 | 3910.8 | 857.2 | 100 | 36.1 | 0.1 | **36.0** | 4 of 4 | no: the tree goes |
| 11 | 3724.0 | 1109.3 | 406 | 79.0 | 43.0 | **36.0** | 4 of 4 | no: the tree goes |
| 12 | 3408.3 | 947.4 | 607 | 48.1 | 12.1 | **36.0** | 4 of 4 | no: the tree goes |
| 13 | 3361.0 | 947.7 | 653 | 79.0 | 43.0 | **36.0** | 4 of 4 | no: the tree goes |
| 14 | 3804.3 | 923.6 | 225 | 40.0 | 8.3 | **31.6** | 0 of 4 | yes, same spot |
| 15 | 4248.8 | 439.2 | 448 | -89.0 | -120.0 | **31.0** | 3 of 4 | yes, and it shifts 10 studs |
| 16 | 4194.9 | 1100.3 | 348 | 43.0 | 12.0 | **31.0** | 2 of 4 | yes, and it shifts 10 studs |
| 17 | 4090.8 | 857.2 | 101 | 31.1 | 0.1 | **31.0** | 4 of 4 | no: the tree goes |
| 18 | 4072.8 | 789.2 | 76 | 31.0 | 0.0 | **31.0** | 3 of 4 | yes, and it shifts 20 studs |
| 19 | 4018.8 | 344.2 | 468 | -89.0 | -120.0 | **31.0** | 3 of 4 | yes, and it shifts 10 studs |
| 20 | 3920.9 | 1140.5 | 338 | 74.0 | 43.0 | **31.0** | 3 of 4 | yes, and it shifts 20 studs |
| 21 | 3806.6 | 1100.3 | 347 | 43.0 | 12.0 | **31.0** | 4 of 4 | no: the tree goes |
| 22 | 3677.5 | 887.3 | 331 | 31.1 | 0.1 | **31.0** | 4 of 4 | no: the tree goes |
| 23 | 3557.1 | 833.6 | 443 | 31.1 | 0.1 | **31.0** | 4 of 4 | no: the tree goes |
| 24 | 3535.4 | 1044.3 | 519 | 74.0 | 43.0 | **31.0** | 4 of 4 | no: the tree goes |
| 25 | 3400.0 | 754.5 | 603 | 43.0 | 12.0 | **31.0** | 3 of 4 | yes, same spot |
| 26 | 3252.7 | 830.1 | 748 | 43.0 | 12.0 | **31.0** | 4 of 4 | no: the tree goes |
| 27 | 4747.9 | 830.4 | 748 | 38.0 | 12.0 | **26.0** | 2 of 4 | yes, same spot |
| 28 | 4705.2 | 845.4 | 706 | 38.1 | 12.1 | **26.0** | 4 of 5 | yes, and it shifts 11 studs |
| 29 | 4640.5 | 947.7 | 655 | 69.0 | 43.0 | **26.0** | 3 of 4 | yes, and it shifts 20 studs |
| 30 | 4469.0 | 1046.1 | 524 | 69.0 | 43.0 | **26.0** | 3 of 3 | no: the tree goes |
| 31 | 4444.4 | 833.6 | 445 | 26.0 | 0.0 | **26.0** | 2 of 4 | yes, same spot |
| 32 | 4346.2 | 1062.5 | 427 | 38.0 | 12.0 | **26.0** | 3 of 4 | yes, and it shifts 20 studs |
| 33 | 4277.5 | 1109.3 | 407 | 69.0 | 43.0 | **26.0** | 3 of 4 | yes, and it shifts 20 studs |
| 34 | 4062.8 | 883.2 | 95 | 26.1 | 0.1 | **26.0** | 4 of 4 | no: the tree goes |
| 35 | 3970.8 | 379.2 | 434 | -94.0 | -120.0 | **26.0** | 0 of 4 | yes, same spot |
| 36 | 3928.8 | 789.2 | 75 | 26.1 | 0.1 | **26.0** | 1 of 4 | yes, same spot |
| 37 | 3655.3 | 1062.5 | 426 | 38.0 | 12.0 | **26.0** | 4 of 4 | no: the tree goes |
| 38 | 3546.0 | 1020.6 | 500 | 38.1 | 12.1 | **26.0** | 4 of 4 | no: the tree goes |
| 39 | 3446.1 | 999.8 | 585 | 69.0 | 43.0 | **26.0** | 4 of 4 | no: the tree goes |

The two nearest to the spawn (94 and 100 studs) drop 36.0 studs. The biggest drop is 37.2 studs at
(4741.1, 808.3). The fix alone moves no tree sideways.

**After both changes:** 20 trees are gone, because the crown plan removes every crown at their spot
and a builder needs one to know where the tree goes. 19 trees still stand: 8 at the same spot with a
base drop, and 11 at a spot 9.9 to 20.2 studs away, because the crown that seeded them is removed and
the next crown in file order is the seed. That sideways move is a look change the owner did not ask
for. See "Reading with the crown removal".

## A spot is not a piece of a tree

**Fixed in `3b69dc1`.** A tree spot now lives in its own marker, in `workspace.HG_TreeSpots`, and never
inside a crown. `src/shared/TreeSpots.luau` holds the 39 rows - id, x, z, the ground y, the drop and
the owner - and `TreeSpots.seed()` makes a 1.5-stud invisible marker for every row that has none. A
crown can be removed, hidden or rebuilt and the spot stays, because the spot is not a piece of a tree.

**One builder plants, and it reads only spots.** `RusticForms` takes the spots whose `HG_TreeOwner`
reads `RusticForms`, and it builds every tree in the town. `TreeDepth` stands down for trees: it removes
the forest it built in passes 102 to 156 and builds none. See "One look, one owner" below.

**The old crowns are now used for one thing only: hiding.** Each builder still reads them, but only to
hide the old look within `HIDE_RADIUS` of a spot it plants. No builder reads a position from a crown.

**Boot order is kept.** The two guards from `d6171a6` stay: `RusticForms` skips a spot inside
`HIDE_RADIUS` of a `TreeDepth` tree, and `TreeDepth` skips a spot inside `CLUSTER` of a gnarled tree.
With one owner per spot they rarely fire, and they still hold if a spot is ever seeded twice.

**What this gives the town back:** all 39 spots, at their original places. The 20 that lost every crown
in v403 and the 11 that would have shifted all stand where the table says.

**Still open, owner the build chat:** if the owner wants the TreeDepth forest back beside the gnarled
trees, seed extra spots owned by `TreeDepth` in the same list. That is a look choice and the data
supports it without a code change.

## What the owner should see at the end

Walk the town in Play and look for three things, and nothing else:

1. **39 trees standing on the ground**, one at each spot below. No tree floats, and no tree stands on a
   roof or in the air over a road.
2. **No crown in the air** over the square, over a roof or beside a wall. A crown with no trunk under it
   is the fault this page is about, and there should be none.
3. **A gnarled tree at every spot**, the look you asked for, on the ground that is under it.

The spots are invisible markers, so you will not see them. To read them in Studio or in a Play session,
open `workspace.HG_TreeSpots`: one `TreeSpot_T01` ... `TreeSpot_T39` part per row, each with the owner
in `HG_TreeOwner`. The 39 rows, x, z and the ground y (studs):

```
T01 x4741.1 z808.3 y12.0    T02 x4197.2 z923.6 y8.3     T03 x4655.1 z883.5 y12.1
T04 x4593.2 z947.4 y12.1    T05 x4455.8 z1024.3 y12.1   T06 x4324.0 z887.3 y0.1
T07 x4039.8 z1116.6 y12.0   T08 x3961.7 z1116.6 y12.0   T09 x3938.8 z883.2 y0.1
T10 x3910.8 z857.2 y0.1     T11 x3724.0 z1109.3 y43.0   T12 x3408.3 z947.4 y12.1
T13 x3361.0 z947.7 y43.0    T14 x3804.3 z923.6 y8.3     T15 x4248.8 z439.2 y-120.0
T16 x4194.9 z1100.3 y12.0   T17 x4090.8 z857.2 y0.1     T18 x4072.8 z789.2 y0.0
T19 x4018.8 z344.2 y-120.0  T20 x3920.9 z1140.5 y43.0   T21 x3806.6 z1100.3 y12.0
T22 x3677.5 z887.3 y0.1     T23 x3557.1 z833.6 y0.1     T24 x3535.4 z1044.3 y43.0
T25 x3400.0 z754.5 y12.0    T26 x3252.7 z830.1 y12.0    T27 x4747.9 z830.4 y12.0
T28 x4705.2 z845.4 y12.1    T29 x4640.5 z947.7 y43.0    T30 x4469.0 z1046.1 y43.0
T31 x4444.4 z833.6 y0.0     T32 x4346.2 z1062.5 y12.0   T33 x4277.5 z1109.3 y43.0
T34 x4062.8 z883.2 y0.1     T35 x3970.8 z379.2 y-120.0  T36 x3928.8 z789.2 y0.1
T37 x3655.3 z1062.5 y12.0   T38 x3546.0 z1020.6 y12.1   T39 x3446.1 z999.8 y43.0
```

If a tree is missing from a spot, a ray down at that x and z found no floor - the town part under it is
gone, not the tree. If a crown floats, it was not hidden: say which spot is nearest it.

## One look, one owner

**The decision, in the owner's words:** `RusticForms` owns every tree. `TreeDepth` keeps whatever else it
does, but it may not build a tree.

**Why:** two builders choosing a look by boot order is not a look, it is a coin toss. Whichever pass ran
last won, so the same place could come up gnarled on one boot and deep on the next, and nobody could say
why a tree looked as it did. One owner makes the look a decision, not a race.

**What changed in the code (pass 158):**
- `src/server/TreeDepth.luau` is a stand-down of about 60 lines. It removes `HG_TreeDepth`, counts what it
  removed, and prints one line that says it stands down. `TreeControl` still answers, with 0.
- `TreeSpots.luau` holds all 39 rows with `owner = "RusticForms"`, and no other owner.
- `scripts/test/test_tree_canopy.py` holds the rule in `OneOwnerTest`: every spot names `RusticForms`, and
  `TreeDepth.luau`, with its comments removed, may not hold `Instance.new("Part")`, `TreeSpots`,
  `Raycast`, `Part.new` or `TreeDepth.tree`. If a tree path comes back to that file, the suite fails.

**If a second look is ever wanted again:** add rows to `TreeSpots.luau` with the owner you name, and give
that builder a planting path. The list and the rule make that a decision someone takes, on purpose.

### Can a crown stand over something that is not a spot-owned tree? Yes

The studio chat's guard at `4b8e907` is `crownSpot`: it builds a crown only over a trunk within 8 studs
that is visible, and whose base is within 2 studs of the ground. It never reads `TreeSpots.luau`, and it
does not check the trunk's owner or its folder. So a crown can stand over:

- **a leftover trunk** from an old build or a tree that no spot owns, if its base is on the ground -
  for example a trunk whose spot was deleted, or a trunk in `HG_Town_G0`;
- **a post, a pole or any part named "trunk"** near the ground, because the test is
  `string.find(string.lower(d.Name), "trunk")` and nothing else;
- **a trunk up to 8 studs from the old canopy's position**, so the crown is not guaranteed to sit on the
  spot it looks like it is on.

None of these has a spot, so none is a tree the owner asked for. That is a finding for the studio chat,
not a fault in the picture: the check reports `TREE CANOPY OK` because every crown now has a trunk under
it. My file is not touched.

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
