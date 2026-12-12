# W02 and W03 placement list, written down so it can be replayed

Written 12 Dec 2026 by the studio side. It records what was placed in the two open Studio windows,
so that neither map depends on a window staying open. **No place was saved and no place version was
published while this was written.** `src` was not touched.

Places: Hollow Lanterns **W02** `107283362385679`, Lost Meridian **W03** `86033568702773`.
The pass that made these objects is `captures/p139/W02-W03-DRESS.md` (stills and the walk survey).

## How to replay a row

Every row gives a **ground point** (the spot on the floor the item stands on), a **yaw** about that
point, and a **model** name. To rebuild one item:

```
base = CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(yaw), 0)
part.CFrame = base * CFrame.new(offset) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))
every part: Anchored = true, CanTouch = false, TopSurface/BottomSurface = Smooth, Shape = Block (Part)
```

The recipes in section 2 were measured off the placed parts, so the offsets and rotations are the ones
in the place now. The sizes in section 1 are whole-model bounding boxes.

## 1. What is placed: one row per item

All 42 rows sit in three new folders per map: `Workspace.HG_Ore_<map>`, `Workspace.HG_Creature_<map>`
and `Workspace.HG_Props_<map>`. Nothing else in either map was moved, renamed or deleted.

### Hollow Lanterns W02

| map | kind | name | position x, y, z | rotation (yaw) | size x.y.z | colour | material | model |
|---|---|---|---|---|---|---|---|---|
| W02 | ore node | `HG_Ore_W02_01` | -2.3, 2.3, -42.6 | 25 deg | 5.9x5.0x4.8 | `#1A2030` | Slate | `seam-v1` |
| W02 | ore node | `HG_Ore_W02_02` | -2.3, -6.0, -124.9 | -30 deg | 5.9x5.1x4.8 | `#1A2030` | Slate | `seam-v1` |
| W02 | ore node | `HG_Ore_W02_03` | -17.4, -6.0, -240.2 | 55 deg | 5.9x5.1x4.8 | `#1A2030` | Slate | `seam-v1` |
| W02 | ore node | `HG_Ore_W02_04` | -42.3, -22.2, -320.0 | -15 deg | 5.9x5.3x4.8 | `#1A2030` | Slate | `seam-v1` |
| W02 | ore node | `HG_Ore_W02_05` | 10.1, -25.5, -417.6 | 40 deg | 5.9x5.4x4.8 | `#1A2030` | Slate | `seam-v1` |
| W02 | ore node | `HG_Ore_W02_06` | 5.1, -62.1, -489.8 | -35 deg | 5.9x5.5x4.9 | `#1A2030` | Slate | `seam-v1` |
| W02 | creature | `HG_Creature_W02_01_beetle` | 0.0, 2.0, -20.4 | 180 deg | 3.8x1.5x5.0 | `#84827C` | Slate | `creature-beetle-v1` |
| W02 | creature | `HG_Creature_W02_02_moth` | -2.5, -3.0, -94.6 | -179 deg | 4.2x1.6x2.4 | `#9E8C74` | Slate | `creature-moth-v1` |
| W02 | creature | `HG_Creature_W02_03_crab` | -25.0, -6.0, -247.2 | -174 deg | 4.5x1.5x3.0 | `#7C543A` | Slate | `creature-crab-v1` |
| W02 | creature | `HG_Creature_W02_04_bat` | -34.9, -22.2, -327.1 | -174 deg | 3.4x1.6x2.0 | `#262228` | Slate | `creature-bat-v1` |
| W02 | prop (dead tree) | `HG_Prop_W02_DeadTree_01` | 0.2, 1.8, -11.8 | 20 deg | 2.7x5.0x1.5 | `#604630` | Wood | `deadtree-v1` |
| W02 | prop (rock) | `HG_Prop_W02_Rock_02` | -2.2, 1.9, -25.2 | 40 deg | 4.1x2.2x3.0 | `#283042` | Slate | `rock-v1` |
| W02 | prop (lantern post) | `HG_Prop_W02_LanternPost_03` | -2.0, 1.0, -60.0 | 0 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W02 | prop (rock) | `HG_Prop_W02_Rock_04` | 6.1, 2.0, -16.2 | 70 deg | 4.1x2.2x3.0 | `#283042` | Slate | `rock-v1` |
| W02 | prop (dead tree) | `HG_Prop_W02_DeadTree_05` | -6.9, 1.8, -29.5 | -35 deg | 2.7x5.0x1.5 | `#604630` | Wood | `deadtree-v1` |
| W02 | prop (lantern post) | `HG_Prop_W02_LanternPost_06` | 6.5, 2.2, -38.0 | -180 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W02 | prop (rock) | `HG_Prop_W02_Rock_07` | -2.2, -0.5, -80.0 | 15 deg | 4.1x2.2x3.0 | `#283042` | Slate | `rock-v1` |
| W02 | prop (dead tree) | `HG_Prop_W02_DeadTree_08` | -2.4, -5.1, -104.7 | 56 deg | 2.7x5.0x1.5 | `#604630` | Wood | `deadtree-v1` |
| W02 | prop (lantern post) | `HG_Prop_W02_LanternPost_09` | -2.0, -6.0, -140.0 | 0 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W02 | prop (rock) | `HG_Prop_W02_Rock_10` | -6.1, -6.1, -118.2 | 100 deg | 4.1x2.2x3.0 | `#283042` | Slate | `rock-v1` |
| W02 | prop (dead tree) | `HG_Prop_W02_DeadTree_11` | 7.1, -6.0, -131.6 | -60 deg | 2.7x5.0x1.5 | `#604630` | Wood | `deadtree-v1` |

### Lost Meridian W03

| map | kind | name | position x, y, z | rotation (yaw) | size x.y.z | colour | material | model |
|---|---|---|---|---|---|---|---|---|
| W03 | ore node | `HG_Ore_W03_01` | 40.2, 1.0, -15.1 | 20 deg | 5.9x5.0x4.8 | `#746450` | Slate | `seam-v1` |
| W03 | ore node | `HG_Ore_W03_02` | 42.6, -2.0, 12.6 | -40 deg | 5.9x5.1x4.8 | `#746450` | Slate | `seam-v1` |
| W03 | ore node | `HG_Ore_W03_03` | -120.0, -2.0, 10.0 | 65 deg | 5.9x5.1x4.8 | `#746450` | Slate | `seam-v1` |
| W03 | ore node | `HG_Ore_W03_04` | -99.8, -2.4, -45.0 | -10 deg | 5.9x5.3x4.8 | `#746450` | Slate | `seam-v1` |
| W03 | ore node | `HG_Ore_W03_05` | -159.8, -2.1, -105.1 | 35 deg | 5.9x5.4x4.8 | `#746450` | Slate | `seam-v1` |
| W03 | ore node | `HG_Ore_W03_06` | -209.9, -2.3, -154.9 | -25 deg | 5.9x5.5x4.9 | `#746450` | Slate | `seam-v1` |
| W03 | creature | `HG_Creature_W03_01_beetle` | 31.8, 1.0, 2.4 | 103 deg | 3.8x1.5x5.0 | `#84827C` | Slate | `creature-beetle-v1` |
| W03 | creature | `HG_Creature_W03_02_moth` | 45.6, -2.0, 5.0 | 96 deg | 4.2x1.6x2.4 | `#9E8C74` | Slate | `creature-moth-v1` |
| W03 | creature | `HG_Creature_W03_03_crab` | -16.2, 1.1, 23.8 | -50 deg | 4.5x1.5x3.0 | `#7C543A` | Slate | `creature-crab-v1` |
| W03 | creature | `HG_Creature_W03_04_bat` | -117.2, -2.4, -62.3 | -122 deg | 3.4x1.6x2.0 | `#262228` | Slate | `creature-bat-v1` |
| W03 | prop (dead tree) | `HG_Prop_W03_DeadTree_01` | 15.2, 1.0, 7.6 | 30 deg | 2.7x5.0x1.5 | `#6E5238` | Wood | `deadtree-v1` |
| W03 | prop (rock) | `HG_Prop_W03_Rock_02` | 32.7, 1.0, -7.8 | 60 deg | 4.1x2.2x3.0 | `#968C78` | Slate | `rock-v1` |
| W03 | prop (lantern post) | `HG_Prop_W03_LanternPost_03` | 54.0, -3.4, -28.5 | 0 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W03 | prop (rock) | `HG_Prop_W03_Rock_04` | 22.3, 1.1, 0.0 | 15 deg | 4.1x2.2x3.0 | `#968C78` | Slate | `rock-v1` |
| W03 | prop (dead tree) | `HG_Prop_W03_DeadTree_05` | 38.2, 1.0, -10.5 | -20 deg | 2.7x5.0x1.5 | `#6E5238` | Wood | `deadtree-v1` |
| W03 | prop (lantern post) | `HG_Prop_W03_LanternPost_06` | 18.0, 1.0, 20.0 | -180 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W03 | prop (rock) | `HG_Prop_W03_Rock_07` | 31.1, -2.0, 23.7 | 75 deg | 4.1x2.2x3.0 | `#968C78` | Slate | `rock-v1` |
| W03 | prop (dead tree) | `HG_Prop_W03_DeadTree_08` | 6.1, 1.0, 24.2 | 40 deg | 2.7x5.0x1.5 | `#6E5238` | Wood | `deadtree-v1` |
| W03 | prop (lantern post) | `HG_Prop_W03_LanternPost_09` | -24.0, 1.0, 22.0 | 90 deg | 2.3x6.4x1.3 | `#1E1E22` | Metal | `lantern-v1` |
| W03 | prop (rock) | `HG_Prop_W03_Rock_10` | -120.0, -2.4, -30.0 | 50 deg | 4.1x2.2x3.0 | `#968C78` | Slate | `rock-v1` |
| W03 | prop (dead tree) | `HG_Prop_W03_DeadTree_11` | -139.8, -2.0, -84.5 | -30 deg | 2.7x5.0x1.5 | `#6E5238` | Wood | `deadtree-v1` |

## 2. The models, part by part

Offsets are in the item's own frame: `base` is the row's ground point and yaw. Sizes are studs. A
negative offset below 0 is below the ground: the seam rock and the lantern base are meant to sit in
the floor. A `-` in the parent column means the part is a direct child of the model.

### `seam-v1` - the ore node, the BETA seam structure

Exemplar `HG_Ore_W02_01`, 21 parts. Attributes on the model: `Grade` (letter), `GradeNumber` (1-5),
`DamageStage` 0, `Stage` 0, `StageName` `"Whole"`, `Hits` 3, `SeamTier` `"stone"`. The three state
models hold the break faces and stay invisible until the stage count reaches them: `State1_Chips` at
stage 1, `State2_Bite` at stage 2, `State3_Face` at stage 3.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Rock` | 5.40 x 4.00 x 4.80 | @-0.22, 1.51, 0.01 | rot -0.0, 0.0, -0.0 | `#1A2030` | Slate | 0.00 collide true query true touch false |
| `-/Crystal` | 1.92 x 2.58 x 1.92 | @0.68, 3.01, 0.41 | rot -14.0, 22.0, 9.0 | `#A0AAB9` | Neon | 0.00 collide true query true touch false |
| `State1_Chips/Chip1` | 0.70 x 0.50 x 0.60 | @-1.72, 2.21, 1.61 | rot -0.0, 0.0, -0.0 | `#1A2030` | Slate | 1.00 collide false query true touch false |
| `State1_Chips/Chip2` | 0.60 x 0.40 x 0.50 | @1.58, 1.91, 1.41 | rot -0.0, 0.0, -0.0 | `#1A2030` | Slate | 1.00 collide false query true touch false |
| `State1_Chips/Chip3` | 0.50 x 0.50 x 0.50 | @0.18, 3.61, -1.19 | rot -0.0, 0.0, -0.0 | `#1A2030` | Slate | 1.00 collide false query true touch false |
| `State1_Chips/Chip4` | 0.80 x 0.40 x 0.70 | @-0.82, 3.41, 1.81 | rot -0.0, 0.0, -0.0 | `#1A2030` | Slate | 1.00 collide false query true touch false |
| `State1_Chips/PaleScar` | 1.60 x 0.25 x 1.00 | @0.38, 3.51, 0.51 | rot -0.0, 0.0, -0.0 | `#787A80` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/BiteInner` | 2.00 x 1.20 x 1.60 | @-0.02, 2.41, 0.31 | rot -0.0, 0.0, -0.0 | `#282A2E` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace1` | 1.10 x 0.90 x 0.30 | @0.35, 2.36, 0.92 | rot -0.0, -60.0, -0.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace2` | 1.10 x 0.90 x 0.30 | @-0.80, 2.36, 0.92 | rot -180.0, -60.0, -180.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace3` | 1.10 x 0.90 x 0.30 | @-1.37, 2.36, 0.01 | rot -180.0, 0.0, -180.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace4` | 1.10 x 0.90 x 0.30 | @-0.80, 2.36, -0.90 | rot -180.0, 60.0, -180.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace5` | 1.10 x 0.90 x 0.30 | @0.35, 2.36, -0.90 | rot -0.0, 60.0, -0.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State2_Bite/CutFace6` | 1.10 x 0.90 x 0.30 | @0.93, 2.36, 0.01 | rot -0.0, -0.0, -0.0 | `#8C9096` | Slate | 1.00 collide false query true touch false |
| `State3_Face/BreakFace` | 2.60 x 1.60 x 1.80 | @-0.22, 2.41, 0.11 | rot -0.0, 0.0, -0.0 | `#46484E` | Slate | 1.00 collide false query true touch false |
| `State3_Face/BreakEdge1` | 0.35 x 1.50 x 1.10 | @-0.90, 2.41, 1.00 | rot -180.0, -60.0, -180.0 | `#585A60` | Slate | 1.00 collide false query true touch false |
| `State3_Face/BreakEdge2` | 0.35 x 1.50 x 1.10 | @-0.90, 2.41, -0.99 | rot -180.0, 60.0, -180.0 | `#585A60` | Slate | 1.00 collide false query true touch false |
| `State3_Face/BreakEdge3` | 0.35 x 1.50 x 1.10 | @1.13, 2.41, 0.01 | rot -0.0, -0.0, -0.0 | `#585A60` | Slate | 1.00 collide false query true touch false |
| `-/Rubble` | 0.90 x 0.50 x 0.80 | @-2.42, 0.36, 1.21 | rot 11.5, 28.6, 0.0 | `#1A2030` | Slate | 0.00 collide true query true touch false |
| `-/Chunk` | 1.30 x 0.90 x 1.10 | @2.08, 0.51, -1.39 | rot 5.7, 51.6, 5.7 | `#1A2030` | Slate | 0.00 collide true query true touch false |
| `-/Trigger` | 4.00 x 4.00 x 4.00 | @-0.22, 2.41, 0.01 | rot -0.0, 0.0, -0.0 | `#FFFFFF` | SmoothPlastic | 1.00 collide false query false touch false |

Grade colours on the `Crystal` part, which is the only difference between the six nodes: `I` #A0AAB9,
`II` #96C3E1, `III` #A0AFF0, `IV` #BE96EB, `V` #F5AF6E. `Rock`, `Rubble` and `Chunk` take the map
colour: **W02 #1A2030** (blue-black), **W03 #746450** (sandstone).

### `creature-beetle-v1`

Exemplar `HG_Creature_W02_01_beetle`, 11 parts. Attributes: `Kind` `"beetle"`, `MaxHP` 40.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Body` | 2.40 x 0.80 x 2.80 | @0.00, 0.50, -0.40 | rot -0.0, -0.0, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Head` | 1.10 x 0.60 x 0.90 | @0.00, 0.65, -2.10 | rot -0.0, -0.0, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Crest` | 0.55 x 0.70 x 0.25 | @0.00, 1.15, -2.00 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Eye` | 0.22 x 0.22 x 0.10 | @-0.22, 0.78, -2.50 | rot -0.0, -0.0, -0.0 | `#FFB060` | Neon | 0.00 collide true query true touch false |
| `-/EyeLeft` | 0.22 x 0.22 x 0.10 | @0.22, 0.78, -2.50 | rot -0.0, -0.0, -0.0 | `#FFB060` | Neon | 0.00 collide true query true touch false |
| `-/Leg1` | 0.18 x 0.14 x 1.50 | @-1.80, 0.10, -1.10 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Leg2` | 0.18 x 0.14 x 1.50 | @1.80, 0.10, -1.10 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Leg3` | 0.18 x 0.14 x 1.50 | @-1.80, 0.10, 0.30 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Leg4` | 0.18 x 0.14 x 1.50 | @1.80, 0.10, 0.30 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Leg5` | 0.18 x 0.14 x 1.50 | @-1.80, 0.10, 1.70 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Leg6` | 0.18 x 0.14 x 1.50 | @1.80, 0.10, 1.70 | rot -0.0, -0.0, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |

### `creature-moth-v1`

Exemplar `HG_Creature_W02_02_moth`, 9 parts, body 0.5 studs above the floor. Attributes: `Kind` `"moth"`, `MaxHP` 40.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Body` | 1.50 x 0.80 x 1.70 | @-0.01, 1.09, 0.40 | rot -0.0, 0.4, -0.0 | `#9E8C74` | Slate | 0.00 collide true query true touch false |
| `-/Head` | 0.80 x 0.60 x 0.70 | @-0.02, 1.24, -0.75 | rot -0.0, 0.4, -0.0 | `#9E8C74` | Slate | 0.00 collide true query true touch false |
| `-/Crest` | 0.40 x 0.70 x 0.25 | @-0.01, 1.74, -0.65 | rot -0.0, 0.4, -0.0 | `#BA9254` | Slate | 0.00 collide true query true touch false |
| `-/Eye` | 0.22 x 0.22 x 0.10 | @-0.24, 1.37, -1.15 | rot -0.0, 0.4, -0.0 | `#FFB060` | Neon | 0.00 collide true query true touch false |
| `-/EyeLeft` | 0.22 x 0.22 x 0.10 | @0.20, 1.37, -1.15 | rot -0.0, 0.4, -0.0 | `#FFB060` | Neon | 0.00 collide true query true touch false |
| `-/Leg1` | 0.14 x 0.14 x 0.90 | @-1.06, 0.69, -0.02 | rot -0.0, 0.4, -0.0 | `#BA9254` | Slate | 0.00 collide true query true touch false |
| `-/Leg2` | 0.14 x 0.14 x 0.90 | @1.04, 0.69, -0.03 | rot -0.0, 0.4, -0.0 | `#BA9254` | Slate | 0.00 collide true query true touch false |
| `-/Wing1` | 1.90 x 0.10 x 1.50 | @-1.16, 1.49, 0.41 | rot -0.0, 0.4, -8.0 | `#BA9254` | Slate | 0.00 collide true query true touch false |
| `-/Wing2` | 1.90 x 0.10 x 1.50 | @1.14, 1.49, 0.39 | rot -0.0, 0.4, 8.0 | `#BA9254` | Slate | 0.00 collide true query true touch false |

### `creature-crab-v1`

Exemplar `HG_Creature_W02_03_crab`, 11 parts. Attributes: `Kind` `"crab"`, `MaxHP` 40.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Body` | 2.60 x 0.90 x 2.20 | @-0.03, 0.62, 0.30 | rot -0.0, -0.5, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Head` | 1.00 x 0.60 x 0.80 | @-0.02, 0.77, -1.10 | rot -0.0, -0.5, -0.0 | `#7C543A` | Slate | 0.00 collide true query true touch false |
| `-/Crest` | 0.50 x 0.70 x 0.25 | @-0.02, 1.27, -1.00 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Eye` | 0.22 x 0.22 x 0.10 | @-0.24, 0.90, -1.50 | rot -0.0, -0.5, -0.0 | `#78E0E6` | Neon | 0.00 collide true query true touch false |
| `-/EyeLeft` | 0.22 x 0.22 x 0.10 | @0.20, 0.90, -1.50 | rot -0.0, -0.5, -0.0 | `#78E0E6` | Neon | 0.00 collide true query true touch false |
| `-/Leg1` | 0.20 x 0.16 x 1.20 | @-1.78, 0.17, -0.27 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Leg2` | 0.20 x 0.16 x 1.20 | @1.72, 0.17, -0.24 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Leg3` | 0.20 x 0.16 x 1.20 | @-1.79, 0.17, 0.83 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Leg4` | 0.20 x 0.16 x 1.20 | @1.71, 0.17, 0.86 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Claw1` | 0.90 x 0.60 x 1.00 | @-1.82, 0.52, -0.62 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |
| `-/Claw2` | 0.90 x 0.60 x 1.00 | @1.78, 0.52, -0.59 | rot -0.0, -0.5, -0.0 | `#84827C` | Slate | 0.00 collide true query true touch false |

### `creature-bat-v1`

Exemplar `HG_Creature_W02_04_bat`, 9 parts, 0.35 studs above the floor. Attributes: `Kind` `"bat"`, `MaxHP` 40.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Body` | 1.00 x 0.90 x 1.20 | @0.06, 0.91, 0.41 | rot -0.0, -0.1, -0.0 | `#262228` | Slate | 0.00 collide true query true touch false |
| `-/Head` | 0.70 x 0.60 x 0.60 | @0.06, 1.06, -0.49 | rot -0.0, -0.1, -0.0 | `#262228` | Slate | 0.00 collide true query true touch false |
| `-/Crest` | 0.35 x 0.70 x 0.25 | @0.06, 1.56, -0.39 | rot -0.0, -0.1, -0.0 | `#A06842` | Slate | 0.00 collide true query true touch false |
| `-/Eye` | 0.22 x 0.22 x 0.10 | @-0.16, 1.19, -0.89 | rot -0.0, -0.1, -0.0 | `#78E0E6` | Neon | 0.00 collide true query true touch false |
| `-/EyeLeft` | 0.22 x 0.22 x 0.10 | @0.28, 1.19, -0.89 | rot -0.0, -0.1, -0.0 | `#78E0E6` | Neon | 0.00 collide true query true touch false |
| `-/Leg1` | 0.12 x 0.12 x 0.60 | @-0.59, 0.46, 0.11 | rot -0.0, -0.1, -0.0 | `#A06842` | Slate | 0.00 collide true query true touch false |
| `-/Leg2` | 0.12 x 0.12 x 0.60 | @0.71, 0.46, 0.11 | rot -0.0, -0.1, -0.0 | `#A06842` | Slate | 0.00 collide true query true touch false |
| `-/Wing1` | 1.50 x 0.10 x 0.90 | @-0.89, 1.36, 0.41 | rot -0.0, -0.1, -8.0 | `#A06842` | Slate | 0.00 collide true query true touch false |
| `-/Wing2` | 1.50 x 0.10 x 0.90 | @1.01, 1.36, 0.41 | rot -0.0, -0.1, 8.0 | `#A06842` | Slate | 0.00 collide true query true touch false |

### `deadtree-v1`

Exemplar `HG_Prop_W02_DeadTree_01`, 4 parts. Wood #604630 on W02, #6E5238 on W03.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Trunk` | 0.90 x 4.60 x 0.90 | @-0.19, 2.38, -0.05 | rot 5.6, 0.1, 2.0 | `#604630` | Wood | 0.00 collide true query true touch false |
| `-/BranchA` | 0.45 x 2.20 x 0.45 | @0.50, 3.89, 0.20 | rot 5.6, 0.1, -32.0 | `#604630` | Wood | 0.00 collide true query true touch false |
| `-/BranchB` | 0.40 x 1.70 x 0.40 | @-0.86, 4.17, -0.07 | rot 17.6, 0.5, 32.0 | `#604630` | Wood | 0.00 collide true query true touch false |
| `-/Stump` | 1.50 x 0.50 x 1.50 | @-0.12, 0.44, -0.24 | rot 5.6, 0.1, 2.0 | `#604630` | Wood | 0.00 collide true query true touch false |

### `rock-v1`

Exemplar `HG_Prop_W02_Rock_02`, 2 parts. Slate #283042 on W02, #968C78 on W03.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Boulder` | 3.40 x 2.20 x 3.00 | @-0.36, 1.21, -0.04 | rot -0.0, 0.0, -0.0 | `#283042` | Slate | 0.00 collide true query true touch false |
| `-/Pebble` | 1.00 x 0.60 x 0.90 | @1.54, 0.66, 0.86 | rot -0.0, 0.0, -0.0 | `#283042` | Slate | 0.00 collide false query true touch false |

### `lantern-v1`

Exemplar `HG_Prop_W02_LanternPost_03`, 4 parts and one PointLight in the lamp. The lamp colour is the
map's own: **W02 green-teal #26D6AA**, **W03 blue-violet #7C60EC**.

| parent / part | size x.y.z | offset from ground point | rotation (deg) | colour | material | transparency, CanCollide, CanQuery, CanTouch |
|---|---|---|---|---|---|---|
| `-/Base` | 1.30 x 0.40 x 1.30 | @-0.50, 0.29, 0.00 | rot -0.0, 0.0, -0.0 | `#18181C` | Metal | 0.00 collide true query true touch false |
| `-/Post` | 0.55 x 6.20 x 0.55 | @-0.50, 3.39, 0.00 | rot -0.0, 0.0, -0.0 | `#1E1E22` | Metal | 0.00 collide true query true touch false |
| `-/Arm` | 1.50 x 0.30 x 0.30 | @0.05, 6.39, 0.00 | rot -0.0, 0.0, -0.0 | `#1E1E22` | Metal | 0.00 collide true query true touch false |
| `-/Lamp` | 0.95 x 1.15 x 0.95 | @0.65, 5.89, 0.00 | rot -0.0, 0.0, -0.0 | `#26D6AA` | Neon | 0.00 collide false query true touch false |
| `light/Lamp` + PointLight | - | - | - | `#26D6AA` | - | brightness 1.6, range 22.0, shadows false |

## 3. To save after the lock

`SAVE-LOCK.md` belongs to the build chat. Do not save either map until the lock is free: holder
`nobody`, or past its `EXPIRES`. Take the lock for one map at a time, write your name and an expiry 20
minutes ahead, and save **one map per lock**. Do not publish.

### Order

1. **W02 first.** Read the window title: it must say Hollow Lanterns, place `107283362385679`. If the
   window that held this work is gone, rebuild both folders from this file before you save anything.
2. Run every check below on W02.
3. Save W02 once, with the note `p139 ore, creatures, props`.
4. Set `HOLDER` back to `nobody`, then take the lock again for W03.
5. **W03.** The same checks on place `86033568702773`, then one save, same note.
6. Set `HOLDER` back to `nobody` and say on the board what was saved and when.

### Checks before each save

| check | W02 must read | W03 must read |
|---|---|---|
| BaseParts in `Workspace` | **1,804** | **2,348** |
| objects in `HG_Ore_<map>` | 6 | 6 |
| objects in `HG_Creature_<map>` | 4 | 4 |
| objects in `HG_Props_<map>` | 11 | 11 |
| instances in the three folders | 150 / 44 / 50 | 150 / 44 / 50 |
| creature kinds, one of each | beetle, moth, crab, bat | beetle, moth, crab, bat |
| nodes with a letter `Grade` and `DamageStage` 0 | 6 of 6 | 6 of 6 |
| node bases within 0.6 studs of a real floor | 6 of 6 | 6 of 6 |
| names containing `P139_` | **0** | **0** |

The part counts are what the two windows read after this pass. A different count means the window is
not the one this file describes: find the difference first, do not save over it.

The two checks that matter most:

```
-- no capture leftovers
local n = 0 for _, x in ipairs(game:GetDescendants()) do if x.Name:find("P139_") then n += 1 end end print("P139", n)
-- six nodes, letter grades, each on a real floor
for _, m in ipairs(workspace["HG_Ore_" .. map]:GetChildren()) do local cf, s = m:GetBoundingBox()
  local h = workspace:Raycast(Vector3.new(cf.X, cf.Y + s.Y / 2 + 3, cf.Z), Vector3.new(0, -420, 0), RaycastParams.new())
  print(m.Name, m:GetAttribute("Grade"), m:GetAttribute("DamageStage"), h and (cf.Y - s.Y / 2) - h.Position.Y or "no floor") end
```

A node is on ground the player can reach when the walk fill in `captures/p139/W02-W03-DRESS.md` reaches
it: node 1 is 45 studs from the spawn pad and nodes 2 to 6 sit on the walk at 105 to 700 studs. If a
rebuild changes a node's x or z, walk it again before the save.

## 4. Nodes that break the grade rule: a word instead of a letter

The rule is one line per node with a grade letter `I` to `V`, and `Star` is not in the code. The nodes
below carry a `Grade` attribute with a word in it. This pass did not change them.

**The words are in the `Grade` attribute, not in the object names.** `Star` and `Outcrop` are the
commonest, and both maps keep a store of them in `ServerStorage` that the build drops in. Each of these
models also has a child `Trigger` part that carries a copy of the same word, so a fix must change both.

### Hollow Lanterns W02 - 39 nodes: Ashe 1, Lumi 2, Nyx 2, Outcrop 20, Star 14

| node | word grade | position x, y, z |
|---|---|---|
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_01` | **Star** | -123.1, -171.0, -142.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_02` | **Star** | -23.3, -171.0, -284.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_03` | **Outcrop** | -63.6, -106.0, -56.1 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_04` | **Outcrop** | 87.8, -106.0, -236.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_05` | **Star** | -413.1, -171.0, -498.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_06` | **Star** | -212.2, -106.0, -382.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_07` | **Outcrop** | -262.0, -106.0, -567.8 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_08` | **Star** | 78.3, -171.0, -773.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_09` | **Star** | 273.9, -106.0, -676.4 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_10` | **Outcrop** | 52.6, -106.0, -595.8 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_01` | **Outcrop** | 3.0, -236.0, -115.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_02` | **Outcrop** | -126.0, -236.0, -190.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_03` | **Star** | 3.0, -236.0, -264.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_04` | **Outcrop** | 50.2, -171.0, -157.2 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_05` | **Star** | -144.2, -106.0, -277.4 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_06` | **Outcrop** | -244.0, -236.0, -450.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_07` | **Outcrop** | -373.0, -236.1, -375.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_08` | **Star** | -373.0, -236.1, -524.5 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_09` | **Outcrop** | -330.0, -171.0, -354.0 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_10` | **Outcrop** | 200.8, -236.2, -639.2 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_11` | **Outcrop** | 56.9, -236.0, -677.7 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_12` | **Star** | 162.3, -236.1, -783.1 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_13` | **Outcrop** | 224.7, -236.0, -714.9 |
| `ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_14` | **Outcrop** | 107.2, -171.0, -609.8 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_01` | **Outcrop** | -200.0, -280.0, -862.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_02` | **Star** | -262.0, -280.0, -872.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_03` | **Outcrop** | -345.0, -280.0, -880.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_04` | **Star** | -200.0, -280.0, -664.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_05` | **Outcrop** | -300.0, -280.0, -662.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_06` | **Outcrop** | -370.0, -280.0, -720.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_07` | **Star** | -215.0, -229.0, -876.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_08` | **Outcrop** | -263.0, -229.0, -671.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_09` | **Star** | -369.0, -229.0, -800.0 |
| `Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_10` | **Outcrop** | -157.0, -229.0, -800.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_01` | **Lumi** | -215.0, -18.6, -360.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_02` | **Nyx** | 205.1, -237.1, -680.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_03` | **Nyx** | -395.1, -237.4, -460.0 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_04` | **Ashe** | 32.0, -237.1, -298.5 |
| `Workspace.HG_Mushroom_Ore.HG_Mushroom_05` | **Lumi** | -80.8, -105.1, -403.7 |

### Lost Meridian W03 - 64 nodes: Orin 5, Outcrop 34, Star 22, Vesper 3

| node | word grade | position x, y, z |
|---|---|---|
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_01` | **Outcrop** | -90.0, -288.0, -1445.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_02` | **Star** | -90.0, -288.0, -1492.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_03` | **Outcrop** | -90.0, -288.0, -1539.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_04` | **Star** | -90.0, -288.0, -1586.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_05` | **Outcrop** | -90.0, -288.0, -1633.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_06` | **Outcrop** | 85.0, -288.0, -1520.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_07` | **Star** | 85.0, -288.0, -1567.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_08` | **Star** | 85.0, -288.0, -1614.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_09` | **Star** | -40.0, -288.0, -1655.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Deep_10` | **Outcrop** | 40.0, -288.0, -1655.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_01` | **Star** | -13.0, -25.5, -202.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_02` | **Outcrop** | 20.0, -28.0, -192.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_03` | **Outcrop** | -23.0, -28.0, -174.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_04` | **Outcrop** | 24.0, -28.1, -166.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_05` | **Outcrop** | -48.0, 6.4, -148.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_06` | **Star** | 60.0, 6.4, -146.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_07` | **Star** | 16.0, -28.0, -142.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_08` | **Outcrop** | -13.0, -28.1, -140.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_09` | **Outcrop** | -34.0, -28.0, -124.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_10` | **Outcrop** | 29.0, -28.0, -114.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_11` | **Outcrop** | -12.0, -27.4, -112.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_12` | **Outcrop** | -52.0, 6.4, -106.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_13` | **Outcrop** | 62.0, 6.4, -96.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_15` | **Outcrop** | 64.0, 6.4, -64.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_16` | **Outcrop** | -50.0, 6.6, -32.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_17` | **Star** | 68.0, 6.6, -8.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_18` | **Star** | -40.0, 6.6, -6.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_19` | **Star** | -14.0, 3.1, 16.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_21` | **Star** | 14.0, 3.1, 18.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_22` | **Outcrop** | 68.0, 6.6, 20.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Field_24` | **Star** | -28.0, 6.6, 38.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_01` | **Star** | 0.0, -248.0, -770.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_02` | **Star** | -215.0, -188.0, -640.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_03` | **Outcrop** | 215.0, -188.0, -560.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_04` | **Star** | -215.0, -188.0, -1140.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_05` | **Star** | 215.0, -188.0, -1060.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_06` | **Star** | 620.0, -248.0, -760.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_07` | **Star** | 305.0, -188.0, -560.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Gem_08` | **Outcrop** | 715.0, -188.0, -660.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_01` | **Outcrop** | -195.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_02` | **Outcrop** | -150.0, -248.0, -760.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_03` | **Outcrop** | -195.0, -248.0, -540.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_04` | **Star** | 195.0, -248.0, -680.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_05` | **Outcrop** | 160.0, -245.0, -400.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_06` | **Outcrop** | 60.0, -248.0, -345.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_07` | **Outcrop** | -195.0, -248.0, -1190.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_08` | **Outcrop** | -150.0, -248.0, -1260.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_09` | **Outcrop** | 195.0, -248.0, -1190.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_10` | **Star** | 195.0, -248.0, -940.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_11` | **Outcrop** | 60.0, -248.0, -1270.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_12` | **Outcrop** | 150.0, -248.0, -920.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_13` | **Outcrop** | 320.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_14` | **Outcrop** | 320.0, -248.0, -420.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_15` | **Star** | 730.0, -248.0, -690.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_16` | **Outcrop** | 730.0, -248.0, -420.0 |
| `ServerStorage.HG_OreNodes.HG_Ore_Shard_17` | **Outcrop** | 400.0, -248.0, -760.0 |
| `Workspace.HG_Geodes.HG_Geode_01` | **Orin** | -70.0, 5.1, -233.1 |
| `Workspace.HG_Geodes.HG_Geode_02` | **Orin** | 76.0, 5.1, -189.9 |
| `Workspace.HG_Geodes.HG_Geode_03` | **Orin** | -170.1, -249.3, -900.0 |
| `Workspace.HG_Geodes.HG_Geode_04` | **Vesper** | -100.1, -289.3, -1500.1 |
| `Workspace.HG_Geodes.HG_Geode_05` | **Vesper** | 33.0, -29.4, -195.0 |
| `Workspace.HG_Geodes.HG_Geode_06` | **Orin** | -33.1, -29.3, -192.0 |
| `Workspace.HG_Geodes.HG_Geode_07` | **Vesper** | -16.0, -29.3, -209.1 |
| `Workspace.HG_Geodes.HG_Geode_08` | **Orin** | 47.1, -29.3, -86.0 |

## 5. Where a capture light had to stand: W02 only

W02 is near-black away from its lamps. Four stills in `captures/p139/w02-w03-dress/` needed one
temporary invisible `PointLight` at the camera (brightness 5-6, range 34-48, `Shadows` off). All four
were deleted after the shots and no `P139_` part is left in either place. These are the spots the light
fix has to cover:

| still | camera position | light position | what must be readable there |
|---|---|---|---|
| `w02-01-walk` | 2, 3, -18 | 2, 4, -18 | the spawn walk: rocks, a dead tree, the lantern at z -38 |
| `w02-02-node1` | 7, 6, -29 | 7, 7, -29 | ore node 1 at -2.3, 2.3, -42.6 |
| `w02-03-node3` | -6, 1.5, -228 | -6, 3, -228 | ore node 3 at -17.4, -6.0, -240.2 |
| `w02-04-node6` | 14, -57, -478 | 14, -55.5, -478 | ore node 6 at 5.1, -62.1, -489.8 |

W03 needed no added light: its own ambient and lamps lit all four of its stills.

## 6. What is still not proven

- The seams are the right hierarchy built from parts, not BETA's rock and crystal meshes.
- The creatures are anchored shells: no walk, call or flee behaviour runs in these places.
- Nothing here has been seen in Play; it was measured and shot in Edit.
- Neither map is saved, so the only copies of this work are in the two windows and in this file.
