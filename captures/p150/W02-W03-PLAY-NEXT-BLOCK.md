# Pass 150 - W02 and W03 in Play, and W02's next block of floaters

Place versions: **W02 v33** (SAVE ACK). **W03 v39** already stood from pass 149; nothing else saved.
BETA was **not opened** (it is at v386 from the build side and this job did not need it).
Nothing published. Lock held by BUFFY, released to `nobody`.

---

## 1. W02 in Play: the gill walk and the deep hall

Character `Mundane_Lion`, state **Running**, WalkSpeed **16**, spawned at (0, 5, 10).

| walk | studs | stalls | lowest headroom | drops over 2 |
|---|---|---|---|---|
| the gill area, from the floor near (-20, -350) | **36.2** | **0** | no ceiling within 25 of the head | 0 |
| the deep hall, `HallFloor` at y -282 | **83.1** | **0 stops over 0.6 s** | **20.67** | 0 |

### The five gills, as a player finds them

Each of the five now reads **2.50 thick** with its **top 1.00 inside the stem** - there is no gap to
see. But standing 8 studs to the side on the floor, every one of the five is **blocked** by the cap
and the stem: a player next to the mushroom does not see the gill face at all. So the honest reading
is that the join is closed, not that a player sees a closed disc.

| gill | position | thickness | seam | from a floor stand 8 studs away |
|---|---|---|---|---|
| 1 | 139.9, -2.6, -64.3 | 2.50 | top 1.00 inside the stem | blocked |
| 2 | 30.5, 9.6, -501.6 | 2.50 | top 1.00 inside the stem | blocked |
| 3 | -71.0, -4.8, -129.7 | 2.50 | top 1.00 inside the stem | blocked |
| 4 | -18.7, -20.8, -359.5 | 2.50 | top 1.00 inside the stem | blocked |
| 5 | -44.7, 29.3, -373.0 | 2.50 | top 1.00 inside the stem | blocked |

### The five lamps, from the floor

A player stands 12 studs in front of each one, on the hall floor at y -279.

| lamp | at | light | wall gap | seen |
|---|---|---|---|---|
| `CoolWallLamp1` | -380, -280.5, -800 | PointLight **1.5**, range **30** | 0.01 | **in sight** |
| `CoolWallLamp2` | -380, -280.5, -700 | PointLight 1.5, range 30 | 0.01 | **in sight** |
| `CoolWallLamp3` | -146, -280.5, -820 | PointLight 1.5, range 30 | 0.01 | **in sight** |
| `CoolWallLamp4` | -160, -280.5, -678.5 | PointLight 1.5, range 30 | 0.01 | **in sight** |
| `CoolWallLamp5` | -263, -280.5, -875.8 | PointLight 1.5, range 30 | 0.01 | **in sight** |

**Lights a player can count from the floor: 5 of 5.**

## 2. W03 in Play: the sealed shaft

Character spawned at (0, 4.1, 10), `Running`, speed 16. It walks north on `AlcoveFloor` from
(0, -27, -225) and **stops at (0, -29.4, -243.5)**: 19.3 studs, **0 stops over 0.8 s**, the `WallN`
face **0.44** in front of the body.

| test | result |
|---|---|
| `WallN` parts in Play | **6**: the four local bands x -93..97, z -252.9 .. -255.1, bottoms -53 / -31 / -9 / 13, depth 18; plus the two far slabs at z -795 and -1295, depth 10 |
| rays across the wall, x -60..60, heights +1 / +2.5 / +4 | **0 of 75 pass through** - no hole, no invisible gap |
| down-rays in front of the wall at z -246 | 10 of 13 find no floor, but that is **behind** the wall: the sealed shaft, which the player cannot reach |
| a hole a player can fall into on the near side | **none**: the walk stops on `AlcoveFloor` |

The wall reads sealed from the player's side: solid at the four band heights, no way through, no pit
on the near side.

## 3. The 19 floaters are deliberate

Recorded in `docs/PLACE-CONTRACT.md` under **Checked and deliberate**, one line, so nobody re-opens
them: W02's 19 parts 40 to 120 studs above their nearest surface are layout, by the owner's word of
13 Dec 2026. The same section now records the `WallN` depth as **10 by decision** and withdraws the
note that the two architraves cut the roof.

## 4. W02's next block of floaters: v33

Rule, unchanged from pass 148: a decoration part with nothing under it, touching nothing at a 0.12
box, no neighbour within 2.5, and a real surface **3 to 6 studs** below is set down onto it.
Nothing walkable is moved, and a part with parts in its landing box is refused with the count.

- candidates this block: **23**
- seated: **17**, by **3.6 to 6.3 studs**, onto `Terrain` (15) and `Terrace` (2)
- refused: **2** - `RootClump` at (197.1, -202.3, -665), 3 parts in the landing; `Rod` at
  (-74.4, -165.6, -269.6), 1 part in the landing
- floating and touching nothing: **231 -> 227**

**Why the count fell by 4 and not 17.** These rods are wide models (4.8 to 12 studs across) on sloped
`Terrain`: the centre now sits at gap 0.00, but the corner probes still hang over ground that falls
away, so the strict five-probe test still calls 13 of them floating. They need a rock or a level pad,
which is a layout call, not a clean-up.

Save: **W02 v33**, SAVE ACK, 73-part sample, **2 moved** (`Rod#2`, `Rod#3`), 0 added, 0 removed,
0 resized. The sample takes every 25th part, so it catches 2 of the 17.
