# p136 - how a player moves inside W02 and W03

Read-only. Survey in Studio Edit mode (Play streaming hides parts), stills in Play. No edit, no
save, no publish. Play is off.

## Correction to p135 first

The p135 reach percentages (0.6% and 11.5%) were anchored to the wrong cell. The sweep can only see
the first floor under the top of the map, and in both places a big flat roof covers the spawn pad,
so the flood started on that roof, not at the spawn. With the spawn pad included:

| Map | Start cell | Cells reached on foot |
|-----|-----------|-----------------------|
| W02 | (0, 2.0, 8) the spawn pad | **2 cells, 128 sq studs** |
| W03 | (-1, 4.6, 36) a shelf by the spawn | **37 cells, 2,368 sq studs** |

The spawn pad in each map is an island: the mine or the cave is 20 to 160 studs below it and joined
by the beta link (a warp), not by a walk. So treat the percentages in p135 as void.

## How the levels were found

A 8-stud grid over each map. Each column fires up to three downward rays, each ray ignoring the part
the one above it hit, so stacked floors under a roof are seen. A surface counts when it faces up and
has 7 studs of clear space above it. Area = cell count x 64.

Limits, stated plainly: three surfaces per column, so a fourth stacked floor is missed; a cell is a
standable spot, not a walked path; and the "stair" column is geometry (a step of a few studs between
the two nearest edges of two levels), not a walked test.

## 1. The levels

### W02 Hollow Lanterns - 31 levels

| y | x | z | cells | area (sq studs) | to the level above |
|---|-----|-----|-------|-----------------|--------------------|
| **161.6** | -400..240 | -600..32 | 6,414 | 410,496 | top of the map (a roof slab) |
| -16.3 | -72..40 | -408..-168 | 14 | 896 | nothing: the roof is 178 up |
| -23.5 | -72..40 | -472..-296 | 50 | 3,200 | stair, rise 7.2 at (8,-408) |
| -28.4 | -80..24 | -504..-392 | 102 | 6,528 | stair, rise 4.9 at (0,-408) |
| **-38.3** | -432..-40 | -824..-232 | 1,038 | 66,432 | stair, rise 9.9 at (-80,-448) |
| -47.1 | -104..0 | -528..-448 | 34 | 2,176 | stair, rise 8.8 at (-80,-512) |
| **-55.3** | -432..128 | -824..-272 | 209 | 13,376 | stair, rise 8.1 at (0,-512) |
| -64.2 | -40..184 | -784..-152 | 38 | 2,432 | stair, rise 8.9 at (128,-776) |
| -78.2 | -88..168 | -768..-160 | 36 | 2,304 | drop, 14.0 at (128,-768) |
| -87.4 | -104..184 | -736..-440 | 19 | 1,216 | stair, rise 9.2 at (168,-712) |
| -103.5 | -336..152 | -704..-24 | 25 | 1,600 | nothing: 23 studs across, 16 up |
| **-108.1** | -432..240 | -824..0 | 2,425 | 155,200 | stair, rise 4.6 at (152,-648) |
| -118.6 | -368..176 | -824..-64 | 50 | 3,200 | stair, rise 10.5 at (152,-640) |
| -126.6 | -392..200 | -816..-72 | 58 | 3,712 | stair, rise 8.0 at (128,-776) |
| -133.5 | -408..216 | -808..-80 | 47 | 3,008 | stair, rise 7.0 at (24,-96) |
| -141.3 | -424..232 | -792..-96 | 43 | 2,752 | stair, rise 7.8 at (-120,-272) |
| -149.4 | -432..240 | -776..-120 | 66 | 4,224 | stair, rise 8.1 at (56,-120) |
| -158.8 | -432..240 | -752..-144 | 37 | 2,368 | stair, rise 9.4 at (96,-712) |
| -166.7 | -216..184 | -728..-168 | 34 | 2,176 | stair, rise 7.9 at (104,-712) |
| **-173.0** | -432..240 | -824..-64 | 1,273 | 81,472 | stair, rise 6.2 at (-160,-216) |
| **-182.0** | -384..200 | -824..-112 | 792 | 50,688 | stair, rise 9.0 at (-296,-528) |
| -193.0 | -360..168 | -784..-104 | 82 | 5,248 | stair, rise 11.1 at (-328,-432) |
| -200.8 | -360..192 | -784..-104 | 59 | 3,776 | stair, rise 7.7 at (-336,-464) |
| -207.8 | -368..184 | -784..-112 | 58 | 3,712 | stair, rise 7.0 at (-352,-520) |
| -215.8 | -392..200 | -768..-120 | 53 | 3,392 | stair, rise 8.0 at (8,-120) |
| -223.6 | -408..216 | -800..-136 | 86 | 5,504 | stair, rise 7.9 at (-368,-448) |
| -231.1 | -416..224 | -824..-152 | 215 | 13,760 | stair, rise 7.4 at (-80,-192) |
| **-238.0** | -432..240 | -824..-48 | 1,702 | 108,928 | stair, rise 7.0 at (64,-728) |
| -251.2 | -88..48 | -760..-672 | 12 | 768 | drop, 13.2 at (8,-680) |
| **-282.0** | -376..48 | -824..-656 | 553 | 35,392 | drop, 30.8 at (0,-696) |
| -296.0 | -24..8 | -744..-704 | 27 | 1,728 | drop, 14.0 at (-8,-704) |

Seven levels hold most of the map: 161.6, -38.3, -55.3, -108.1, -173.0, -182.0 and -238.0. The
rest are ledges of 12 to 102 cells.

### W03 Lost Meridian - 31 levels

| y | x | z | cells | area (sq studs) | to the level above |
|---|-----|-----|-------|-----------------|--------------------|
| 91.0 | -89..95 | -260..36 | 192 | 12,288 | top of the map |
| 71.8 | -89..95 | -260..36 | 819 | 52,416 | drop, 19.2 at (87,-172) |
| 61.1 | -89..87 | -260..36 | 838 | 53,632 | stair, rise 10.7 at (15,-28) |
| 15.0 | -97..103 | -268..-244 | 27 | 1,728 | drop, 46.1 at (71,-244) |
| 4.5 | -89..79 | -260..36 | 159 | 10,176 | stair, rise 10.5 at (79,-244) |
| **-2.3** | -225..231 | -300..36 | 1,618 | 103,552 | stair, rise 6.8 at (79,-164) |
| **-64.0** | -225..671 | -1300..-292 | 10,209 | 653,376 | drop, 61.7 at (-9,-292) |
| -74.0 | -209..663 | -1268..-268 | 444 | 28,416 | stair, rise 10.0 at (55,-356) |
| -87.5 | -17..551 | -1076..-532 | 50 | 3,200 | not measured (ladder error) |
| -93.8 | -9..87 | -660..-316 | 38 | 2,432 | not measured (ladder error) |
| -124.8 | -185..311 | -1268..-300 | 62 | 3,968 | drop, 31.0 at (71,-628) |
| **-129.9** | -225..671 | -1284..-308 | 4,006 | 256,384 | stair, rise 5.1 at (303,-468) |
| -135.6 | -177..415 | -964..-268 | 42 | 2,688 | stair, rise 5.8 at (415,-380) |
| -143.8 | -177..431 | -980..-380 | 33 | 2,112 | stair, rise 8.1 at (-169,-476) |
| -151.3 | -177..455 | -1004..-380 | 33 | 2,112 | stair, rise 7.5 at (-65,-388) |
| -158.7 | -177..471 | -1020..-380 | 32 | 2,048 | stair, rise 7.5 at (463,-388) |
| -166.4 | -177..487 | -1044..-380 | 36 | 2,304 | stair, rise 7.7 at (343,-532) |
| **-174.0** | -177..511 | -1556..-380 | 801 | 51,264 | stair, rise 7.6 at (-177,-1052) |
| -182.4 | -177..527 | -1076..-380 | 33 | 2,112 | stair, rise 8.3 at (-169,-572) |
| **-189.9** | -225..671 | -1284..-332 | 3,799 | 243,136 | stair, rise 7.6 at (7,-876) |
| -196.4 | -73..615 | -1236..-564 | 21 | 1,344 | stair, rise 6.5 at (175,-564) |
| -202.9 | 79..599 | -1236..-548 | 20 | 1,280 | stair, rise 6.4 at (175,-556) |
| -209.4 | -145..583 | -1236..-532 | 24 | 1,536 | stair, rise 6.5 at (175,-540) |
| -215.8 | 47..567 | -1236..-516 | 21 | 1,344 | stair, rise 6.4 at (175,-524) |
| -222.1 | 39..551 | -1236..-508 | 24 | 1,536 | stair, rise 6.4 at (167,-508) |
| -227.7 | -121..535 | -1556..-412 | 477 | 30,528 | stair, rise 5.5 at (535,-724) |
| -241.7 | -129..503 | -1460..-452 | 23 | 1,472 | drop, 14.0 at (79,-1132) |
| **-249.2** | -225..671 | -1452..-324 | 5,589 | 357,696 | stair, rise 7.5 at (167,-460) |
| -283.7 | -1..519 | -1412..-604 | 26 | 1,664 | drop, 34.5 at (463,-620) |
| **-290.2** | -137..543 | -1556..-404 | 746 | 47,744 | stair, rise 6.5 at (-1,-1364) |
| -330.2 | 463..575 | -724..-388 | 460 | 29,440 | drop, 40.0 at (503,-460) |

Six levels hold the map: -2.3, -64.0, -129.9, -174.0, -189.9 and -249.2.

## 2. The links that are missing

A level has no walk in when the nearest point of the level above is more than 12 studs away
horizontally, or more than 12 studs up with no step.

| Map | Level | Why no walk | Distance to the nearest walkable level | Direction |
|-----|-------|-------------|----------------------------------------|-----------|
| W02 | spawn pad | it is a 128 sq stud island, 110 studs over the map | nearest floor is -108.1 at (0,-108,-8), 110 down | 16 studs to -Z, then straight down |
| W02 | -16.3 | roof 178 above, nothing between | nearest floor on foot: the spawn pad at (0,2,8) | 176+ studs to -Z |
| W02 | -78.2 | drop of 14 from the level above | 14 up | level above at (128,-768) |
| W02 | -103.5 | 23 studs across, 16 up | 16 up, 23 across | toward (152,-648) |
| W02 | -251.2 | drop of 13.2 | 13 up | at (8,-680) |
| W02 | -282.0 | drop of 30.8 | 31 up | at (0,-696) |
| W02 | -296.0 | drop of 14 | 14 up | at (-8,-704) |
| W03 | spawn shelf | a pocket of 37 cells | the terrace -2.3 is 6.8 down by stair at (79,-164), but only 6 cells of it are joined | toward (79,-164) |
| W03 | 71.8 | drop of 19.2 | 19 up | at (87,-172) |
| W03 | 15.0 | drop of 46.1 | 46 up | at (71,-244) |
| W03 | -64.0 | **drop of 61.7 - this is the big one** | 62 up to the -2.3 terrace | at (-9,-292), straight down |
| W03 | -124.8 | drop of 31 | 31 up | at (71,-628) |
| W03 | -241.7 | drop of 14 | 14 up | at (79,-1132) |
| W03 | -283.7 | drop of 34.5 | 35 up | at (463,-620) |
| W03 | -330.2 | drop of 40 | 40 up | at (503,-460) |

**Levels with no walk in: 6 in W02 and 7 in W03, plus the spawn pad itself in W02.** That is 14 of
the 62 levels. The other 48 have a step of 5 to 11 studs to the level above and are joined.

The one that matters most is W03's -64.0 floor: 653,376 sq studs, the largest single floor in either
map, hanging 61.7 studs under the -2.3 terrace with no step. Everything below it (-129.9, -189.9,
-249.2) is reached only through it.

## 3. Where a door would go

Two pairs per map. Each pair is one column where both floors exist, measured with a downward ray and
an upward ray. "Head" is clear space above the floor.

| Pair | Where | Lower floor | Head below | Upper floor | Head above | Vertical gap |
|------|-------|-------------|------------|-------------|------------|--------------|
| **W02-A** | (48, -704) | -282.1 `Terrain` | 39.1 | -238.0 `Landing` | 40+ | **44.1** |
| **W02-B** | (-24, -148) | -238.0 `IceLake` | 7.1 | -113.0 `Spire` | 40+ | **125.0** |
| **W03-A** | (96, -880) | -250.0 `Floor` | 40+ | -187.0 `R_L2_S_3` | 40+ | **63.0** |
| **W03-B** | (96, -880) | -187.0 `R_L2_S_3` | 40+ | -127.0 `R_L3_S_3` | 40+ | **60.0** |

What fits:

- **W02-A** is the only pair a stair can serve: 44 studs is three flights of 15. It joins the lantern
  level (-238) to the bottom floor (-282) at the north end of the map.
- **W02-B** cannot be a door. Head below is 7.1 studs, so a frame does not fit, and the gap is 125.
  Move the lower end west off the ice, or make it a lift.
- **W03-A and W03-B are the same column** (96, -880), 60 and 63 studs apart, and their names say the
  build already thinks in R_L2 and R_L3. A door does not fit either gap; a lift shaft or two
  switchback stairs do. This column is the natural place for a vertical core.

The honest answer to "a stair or a door": **one stair fits (W02-A). The other three need a lift or a
shaft, because 60 to 125 studs is not a doorway.**

## 4. The lighting, one line per level

Mean luminance of each still (0 to 255), and whether a seam or a path reads at all.

| Map | Level | Mean | Seam or path visible? |
|-----|-------|------|------------------------|
| W02 | 161.6 (roof) | 16.8 | no: flat rock, edges fade |
| W02 | -38.3 | 19.3 | barely: rock shapes, no seam |
| W02 | -108.1 | 3.8 | no: near black |
| W02 | -173.0 | 24.1 | yes: cavern walls and a ledge read faintly |
| W02 | -238.0 (lanterns) | 1.3 | no: black |
| W03 | -2.3 (terrace) | 13.3 | barely: terrace edge |
| W03 | -64.0 | 134.8 | yes: bright, the sky is in frame |
| W03 | -129.9 | 90.0 | yes |
| W03 | -189.9 | 10.0 | no: dark |
| W03 | -249.2 | 26.8 | yes, faintly |

W02 is the problem: 1.3 at the lantern hall and 3.8 at its biggest floor. The lighting pass should
aim at 25 to 40 mean, which is where the readable W02 level (-173.0, 24.1) and the faint W03 floor
(-249.2, 26.8) already sit.

## Which stills exist

On foot, from spawn, only two floors can be reached: the W02 spawn pad (128 sq studs) and the W03
terrace pocket (2,368 sq studs). Nothing else can be walked to, so "one still per level you can
reach" would be two frames. Instead I put a free camera (Scriptable, no character, no walking) over
the five largest levels of each map, which is what the lighting pass needs. Every camera reported
`Scriptable` at the stated point before the shot.

- `w02-L161.jpg`, `w02-L-38.jpg`, `w02-L-108.jpg`, `w02-L-173.jpg`, `w02-L-238.jpg`
- `w03-L-2.jpg`, `w03-L-64.jpg`, `w03-L-130.jpg`, `w03-L-190.jpg`, `w03-L-249.jpg`

No frame is empty sky: each shows rock, floor or terrace geometry. I looked at w02-L-238, w02-L-173
and w03-L-64 myself; the other seven are checked by colour count and spread only (all above 119
distinct colours, so not a flat frame).

![W02 lantern level, mean 1.3](w02-L-238.jpg)
![W02 -173 floor, mean 24.1](w02-L-173.jpg)
![W03 -64 floor, mean 134.8](w03-L-64.jpg)
