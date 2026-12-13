# The cutting house on the street, the W03 walk, the ten W02 spots

Pass 147, 13 Dec 2026. One save: **W02 version 30**, `SAVE ACK`. BETA and W03 were not saved
(nothing there changed by hand). Nothing published. `src`, the cards and the bag were not touched.

## 1. The cutting house down to the street: measured, then stopped on a wall cut

`HG_CuttingHouse` is built at runtime by `BetaServer.CuttingHouse`, so there is no house in Edit to
move. I built it in Edit with its own builder at both heights, measured, and destroyed it again, so
the place keeps no copy.

Measurements, Edit, BETA place `102583151469622`. The street probe skipped the **215** `Find *` NPC
patches, so it read the surface a player walks on and not the pads:

| measurement | before (what the place builds now) | after (house on the street) |
| --- | ---: | ---: |
| street under the house | `StreetFloor` top **0.030** | `StreetFloor` top **0.030** |
| plinth bottom | **12.600** | **0.030** |
| floor gap under the plinth | **+12.570** | **+0.000** |
| bench top | **14.250** | **1.680** |
| step from the street to the bench | **14.220** | **1.650** |
| seam `plinth / bench` (Y) | 0.450 | **0.450** |
| seam `leg / tray` (X) | 0.350 | **0.350** |
| seam `anvil / block` (X) | 0.750 | **0.750** |
| seam `block / tray` (Z) | 0.200 | **0.200** |

The four seams are rigid with the house: they read the same before and after, **change 0.00**. The
0.43 / 0.33 / 0.73 / 0.18 gaps the pass-145 Play nudges left are still not in the place.
There is no door on this model; the step at the bench is the closest thing, so that is the number
given, **1.650** from the street to the bench top.

**What blocks it: the building to its east.** At its own x (4148) the 5.20-wide plinth reaches
x 4150.60, and the building east of it starts at x 4150.00. Sitting on the street it cuts **4** of
its parts:

| part | x range | height | cut |
| --- | --- | ---: | ---: |
| `SideWall` | 4150.0 to 4151.2 | 25.00 | 0.60 |
| `BackWall` | 4150.0 to 4190.0 | 25.00 | 0.60 |
| `CornerPost` | 4150.2 to 4151.8 | 25.40 | 0.40 |
| `Foundation` | 4150.0 to 4190.0, top 1.00 | 1.00 | 0.60 |

The house already cuts the three walls today at 12.60 (3 cuts, same 0.4 to 0.6); the drop to the
street adds the `Foundation` and removes the 8 `Find` patches from the cut list (11 cuts before, 4
after). **So it cannot sit on the street at its own x without cutting into the wall, and I stopped
there**, as asked.

**A clean seat is one small shift away, and I did not take it:** at **x 4147.4** (0.6 west) the same
seat gives **0 cuts** and all five probes under the plinth land on `StreetFloor` (top 0.030); at
4147.0 and 4146.4 it is also 0 cuts. A lateral move is a layout change, so it is the owner's call.

## 2. W03 Lost Meridian: one Play walk through the colonnade

Play mode, the real player character, placed at the head of the stair at (0, -11, -38) and walked
with `Humanoid:MoveTo`. One walk, one proof.

| measurement | value |
| --- | --- |
| parts in the place (Play) | **2,003** |
| route | (0.0, -11.0, -38.0) down the stair to (0.0, -27.0, -121.1), then west to **(-18.7, -27.0, -109.2)** |
| travel | **105.8 studs** |
| Y | -10.99 to -27.00; biggest one-step rise **+1.19**, drop **-2.48** (the stair) |
| stalls | **0 on the route.** The 11 "stalls" in the log are the deliberate press into the west row |
| lowest headroom | **1.12** above the sample point, under `ScreenLintel` at z -86.8 |
| the same as a height over the floor | `ScreenLintel` bottom **-24.20** over `ScreenFoot` top **-28.80** = **4.60** |
| columns that caught the player | **none** |

The avenue itself is open: a scan of 126 floor points at x 0 and x ±8 from z -40 to -122 found
**0 places with less than 12 studs** of headroom. The one tight point is the screen across the
avenue at z -86.8: 4.60 of clearance, and the character passed it with its head 0.8 under the
lintel, no stall.

**What stopped the player at the end was Terrain, not a column.** With the character at
(-18.7, -27.0, -109.2), rays west, north and south hit `Terrain` at y -25.97, **1.58** and **1.26**
studs from the body; the nearest column part was **2.07** away (`Architrave_W_7`). So the columns
stand clear of the walked line and no column catches a player on it.

## 3. W02 Hollow Lanterns: the ten worst floating spots, and the fix

**The rule, stated before it ran:** a part that (a) has no support within 3 studs under its bottom
at the centre or the four bottom corners, (b) touches nothing at a 0.12 box, (c) has no neighbour
within 2.5 studs sideways, and (d) has a surface **3 to 40** studs below, is set down onto that
surface. Every part moved is `CanCollide = false` decoration, so **nothing a player walks on was
moved, resized or added to.**

W02 in Edit: **1,804 parts**, of which **251** float and touch nothing. Ranked by the air under
them, the ten worst spots (15 parts) and what happened:

| # | spot | parts | was | air under it | now |
| --- | --- | ---: | --- | ---: | --- |
| 1 | `Crystal` cluster (231.9, -790.2) | 3 | bottom ~-134 | **37.7** | bottom **-173.00** on `Terrace` |
| 2 | `Crystal` cluster (119.5, -826.0) | 4 | bottom ~-147 | **27.9** | bottom **-173.00** on `Terrace` |
| 3 | `Rod` (91.8, -50.6) | 1 | bottom -74.6 | **33.4** | bottom **-108.00** on `Terrace` |
| 4 | `GlowCaps` (-11.4, -157.0) | 1 | bottom -6.25 | **22.8** | bottom **-29.05** on `Terrain` |
| 5 | `CoolWallLamp1` (-372, -800) | 1 | bottom -263.5 | **18.5** | bottom **-282.00** on `HallFloor` |
| 6 | `CoolWallLamp2` (-372, -700) | 1 | bottom -263.5 | **18.5** | bottom **-282.00** on `HallFloor` |
| 7 | `CoolWallLamp3` (-160, -820) | 1 | bottom -263.5 | **18.5** | bottom **-282.00** on `HallFloor` |
| 8 | `CoolWallLamp4` (-160, -690) | 1 | bottom -263.5 | **18.5** | bottom **-282.00** on `HallFloor` |
| 9 | `CoolWallLamp5` (-263, -880) | 1 | bottom -263.5 | **18.5** | bottom **-282.00** on `HallFloor` |
| 10 | `FarLight` (-193.9, -450.0) | 1 | bottom -91.5 | **16.5** | bottom **-108.00** on `Terrace` |

**Re-measured after the moves:** a ray from 2 above each bottom, the part excluded, lands at the
bottom for **15 of 15**, gap **-0.000**. The whole place reads **241** parts floating and touching
nothing with the same 3-stud test. That count was not taken before this pass, so I do not claim a
drop from it; the proof here is the 15 contact measurements.

`Rod` at (91.84, -72.98, -50.63) was one of three rods at that x/z. My first pass matched by name and
x/z only and moved the wrong one (the rod at y 2.07, which was 0.47 over its floor). It was put back
to y **2.071** before anything else, and the rod that the list named (33.42 of air) was set down
afterwards, re-measured gap -0.000. That is the one wrong move of the pass, and it is undone.

### Left for the owner, one line each

- **42 parts have nothing under them within 40 studs** — mostly `Crystal` and `RootClump` in
  `HG_Hollow_Deep`; a crystal needs rock to grow from, so they are a builder call, not a nudge.
- **`HG_Hollow_SporePod_A` at (-31.5, 162.2, -203.1)** floats 162 studs up with nothing near it.
- **`Stem` (`LanternFungus`) at (-23.3, 65.9, -181.9)**, 27 studs tall, with a cap 28.8 above it.
- **`GlowCaps` at (105.2, -2.0, -29.3)** sits 18.4 under a hanger, so the up-first rule leaves it.
- **`VolumeAnchor` parts** in `HG_Hollow_Deep` are invisible script volumes; they read as floaters
  and should stay.
- **The five `CoolWallLamp`s are now on the hall floor.** If they were meant to be on a wall, say
  which wall and they go back up.
- **The 3 pieces with no floor under them** from pass 144 (two `LanternFungus`,
  `Sign_ToHollowLanterns`) are unchanged.
- **The 318 strict seam pairs over 34 models** (mostly mushroom gills) are unchanged.

## Saves and what broke

- **W02 version 30**: `SAVE ACK`, lock held by BUFFY from 02:15 to 02:55, before snapshot at
  02:15:52, after at 02:17:34. The 73-part sample read 0 added, 0 removed, 0 moved, 0 resized. **The
  sample missed every moved prop**, so the diff proves only that nothing was removed; the change is
  proved by the 15 contact measurements above.
- **BETA: not saved.** No part was left changed (the house was built and destroyed in Edit).
- **W03: not saved.** Play only; no part was changed.
- **Broke:** the wrong `Rod` was moved first and was put back before the save; see section 3.

## Play showed / Edit only

**Play (W03):** the 105.8-stud walk, the stair descent, the screen at 4.60, the Terrain stop and
the 2.07 to the nearest column.
**Edit only:** the cutting-house seat at both heights, its four seams and the four-part blocker
list; the W02 ten spots, the moves and the 15 contact re-measures.

## Needs from the owner

1. **The cutting house.** Sit it at x 4148 and accept the 0.4 to 0.6 cut into the wall east of it
   (3 cuts today, 4 on the street), or let me shift it **0.6 west** to x 4147.4, where it sits on
   `StreetFloor` with **0 cuts** and a floor gap of **0.000**.
2. Nothing else. The BETA spawn stays with the build chat; I did not start a BETA Play session.
