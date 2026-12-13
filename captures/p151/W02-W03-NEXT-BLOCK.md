# Pass 151 - W02's next block seated, W02 in Play at v35, W03's band empty of props

Place versions: **W02 v35** (SAVE ACK). **W03 not saved** this pass: nothing changed, **v39** stands.
Nothing published. Lock held by BUFFY, released to `nobody`. BETA was **not opened** (v390 is the
build side's).

Owner's answers used: the 13 slope rods are **rock** and stop being counted; the four
`test_travel_doors` failures are the build side's and `src` is not touched; this push carries a
heading that names **`64c246b`**.

---

## 1. W02's next block: 227 -> 224, **v35**

Rule, unchanged: a decoration part with nothing under it, touching nothing at a 0.12 box, no
neighbour within 2.5, and a real surface under it is set down onto that surface. Nothing walkable is
moved. A part with another part in its landing box is refused and named.

| run | band | candidates | seated | refused |
|---|---|---|---|---|
| 1 | 3 to 6 studs | 6 | **3** (3.24, 3.35, 5.74) | 2 |
| 2 | 3 to 12 studs | 8 | **3** (6.73, 7.70, 8.40) | 4 |
| 3 | 3 to 40 studs | 6 | **0** | 5 |

Totals: **6 seated**, **5 refused**, floating and touching nothing **227 -> 224**.

| refused | at | gap | parts in the landing box |
|---|---|---|---|
| `FarLight` | 7.6, -90.0, -700.0 | 16.50 | 2 |
| `GlowCaps` | -6.6, -47.6, -510.4 | 9.96 | 1 |
| `Rod` | -44.0, -13.5, -473.2 | 12.16 | 2 |
| `RootClump` | 197.1, -202.3, -665.0 | 18.23 | 3 |
| `Rod` | -74.4, -165.6, -269.6 | 41.04 | 1 |

Save: **W02 v35**, SAVE ACK, 73-part sample, 0 added / 0 removed / 0 moved / 0 resized (the sample
takes every 25th part and these are deep props; the six moves are in the table above).

## 2. W02 in Play at v35: the lamps and the gills

Character `Mundane_Lion`, `Running`, WalkSpeed 16. A player stands on the hall floor and looks at
what is there.

| what | reading |
|---|---|
| lamps a player can see from the floor | **5 of 5**, each from a floor stand 12 studs in front |
| each lamp's light | `PointLight`, **brightness 1.5, range 30**, **0.01** from its wall |
| the five closed gills seen from the floor | **0 of 5** |
| why | each gill sits only **0.6 to 1.6 studs above the ground** and the stem is between the player's eye and the disc |

So the gills are **closed** (thickness 2.50, top 1.00 inside the stem from pass 149) but a player never
sees the gill face: it is part of the mushroom's base, at the floor. The join is right, and it is not
a thing a player reads from standing height. That is a fact about where the gills sit, not a fault in
the fix.

## 3. W03's block: the band holds no props

| reading | value |
|---|---|
| parts that float and touch nothing | **25** |
| parts 3 to 40 studs above a surface | **10** |
| what those 10 are | **five `WallWash`** (y -150), **three `ShaftSource`** (y 6), **one `DustVolume`** (y -2) |
| seated with those names excluded | **0** of **0** candidates |
| W03 saved? | **no** - nothing changed |

The first run moved all 10 (6 `WallWash` down 39.50, 3 `ShaftSource` down 33.0 to 35.6, 1
`DustVolume` down 25.94). That is wrong: a wash and a shaft source are placed by design to light a
height. The run was **undone in full**: 2,348 parts, `ShaftSource` back at y 6, every `WallWash` back
at y -150.

**The rule this adds:** a seating pass must not move a part whose name holds `Volume`, `Source`,
`Wash`, `Anchor` or `Light`. It is written in `docs/PLACE-CONTRACT.md`.

## 4. Recorded as closed by the owner

The 13 rods seated on sloped `Terrain` (pass 150) are **rock**: a rod on a slope reads as part of the
rock, and it is not a floating part a player cares about. They are closed and are not counted again.
