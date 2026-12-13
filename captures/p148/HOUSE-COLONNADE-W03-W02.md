# Pass 148 - the cutting house on the street, W03's way back up, W02's next ten spots

Place versions: **BETA v381** (SAVE ACK), **W02 v31** (SAVE ACK), **W03 not saved** (v35 stands).
Nothing published. Lock held by BUFFY, released to `nobody` at the end of the pass.

Owner's calls used this pass (answered, not asked again): shift the cutting house 0.6 west to
x 4147.4; the spawn is fixed and BETA Play is allowed; a BETA Play session older than an hour is
stale and is stopped.

---

## Job 1 - the cutting house, moved and measured. Closed.

### What changed

The house is built at runtime by `ServerScriptService.BetaServer.CuttingHouse`, so the fix is in the
place's own copy of that ModuleScript (no rebuild - there is no `rojo` binary here):

| line | before | after |
|---|---|---|
| base x | 4148 | **4147.4** |
| seat rays | x 4148 | x **4147.4** |
| deck height | `best + 2.0` | **`best`** |
| seat ray filter | included the `Find *` NPC pads | the pads are excluded |

### Edit, measured through a temporary ModuleScript copy

(Edit keeps the old compiled module after a `Source` write, so the measure runs from a copy in
`ServerStorage`, destroyed afterwards.)

| reading | value |
|---|---|
| plinth x span | **4144.80 .. 4150.00** (east face flush on the wall's west face) |
| plinth bottom | **0.030** |
| `StreetFloor` under it | **0.030** |
| foot gap | **0.000** |
| probes on `StreetFloor` | **5 of 5** |
| cuts into `SideWall` / `BackWall` / `CornerPost` / `Foundation` | **0** (at x 4148 it was 4) |
| bench top | **1.680** |
| bench step | **1.650** |
| four seams | **0.450 / 0.350 / 0.750 / 0.200** - unchanged |

Save: **BETA v381**, SAVE ACK, 527-part sample, 0 added / 0 removed / 0 moved. The sample holds no
house parts because the house is runtime-built; the proof of v381 is the Play run below.

### Play, with the real player character

- Spawn works: character `Running`, **WalkSpeed 18**, at (4000.5, 3.62, 818.9).
- House in Play: plinth x **4147.40**, **0 cuts**, bench top 1.680.
- Walk: **163.4 studs** from the spawn to the house, **0 route stalls**, root stepped up **+1.61**
  (y 3.14 -> 4.75) onto the bench, whose step is 1.65. Lowest overhead **4.53** above the sample
  point, under a `Lintel`, no stall.

**The cutting house is closed.**

---

## Job 2 - W03's way back up

### The answer: the plaza stair is the way up, and it already works

Measured in Play, both directions, 0 falls:

| reading | value |
|---|---|
| route | colonnade (0, -26.95, -100) -> plaza (0, 4.05, 4.4) |
| climbed | **31.0 studs** |
| walked | **302.0 studs** (second pass 293.3) |
| risers, sampled | 12 rises of **1.86 - 2.62** per sample, about **1.21** per step |
| the stair itself | 25 `Step` parts, z -16.6 (top 0.14) to z -62.2 (top -30.00), 1.21 rise / 1.82 run |
| lowest headroom | **4.60** at the screen (z -86.8); 4.66 under `Terrain` on the round walk |
| stalls | 0 |

So **nothing was built**: a stair, a ramp or a lift would be a second way up beside a working one.

### What is really sealed, and why it was not cut

The deeper levels under the avenue are closed by the vault's north wall. `WallN` is four stacked
slabs, 190 x 122 x 18 each, at x -93..97, z -252.9 .. -255.1, bottoms -53 / -31 / -9 / 13. They cross
the zig-zag ramps (`Flight1`, `Flight2`, `Flight3`, 25.4 deg, z -231 .. -308) between z -244.5 and
z -262.5. A character stops at **z -243.9, y -29.6**.

Opening that wall is a doorway 24 wide and 20+ tall in the vault's north wall - a design call, not a
clean-up. I did not cut it.

### What broke, and what was put back

My two attempts at that door damaged the wall. The first filter matched the wrong bands; the second
cut two far wall slabs by name. A union rebuild got their heights wrong, and one `Undo` removed the
rebuilt pieces but could not reach the originals - the undo history does not go back far enough.

Repaired from measurements:

| part | geometry | source |
|---|---|---|
| `WallN` x4 | (2, 8, -253.5), (2, 30, -255.1), (2, 52, -252.87), (2, 74, -253.6), each 190 x 122 x 18 | measured before the cut, exact |
| `WallN` at z -795 | x -12..750, y -250..-70 | x and y from its own pieces |
| `WallN` at z -1295 | x -240..12, y -250..-70 | x and y from its own pieces |

Colour and material now match their neighbours exactly: the four local bands read 148,138,122
Sandstone like `WallN1`/`WallN2`, the two far slabs 150,130,102 Sandstone like `WallN_E` at their own
z. **The two far slabs' depth (10) is copied from `WallN_E`, not measured before the cut.**

**W03 was not saved.** The place on Roblox is still **v35**; the rebuilt parts are in the editor
only (2,348 parts). To have v35 exactly, close the W03 window without saving.

---

## Job 3 - W02's next ten worst spots

Same rule as pass 147, so the two passes add up: a decoration part with nothing under it within 3
studs, touching nothing at a 0.12 box, no neighbour within 2.5, and a surface 3 to 40 below is set
down onto that surface. Nothing walkable is moved, and a part with parts in its landing box is
refused and reported instead of forced.

- candidates this pass: **39**
- set down: **9**, blocked: **3**
- floating and touching nothing: **240 -> 231** (measured with the same test before and after)

| part | at x,z | was y | now y | set down by | onto |
|---|---|---|---|---|---|
| `Crystal` | 231.9, -790.2 | -132.80 | -170.48 | 37.68 | `Terrace` -173.00 |
| `Crystal` | 230.9, -790.9 | -134.40 | -171.44 | 37.04 | `Terrace` -173.00 |
| `Crystal` | 118.8, -827.0 | -145.80 | -170.48 | 24.68 | `Terrace` -173.00 |
| `Crystal` | 117.7, -826.6 | -147.40 | -171.44 | 24.04 | `Terrace` -173.00 |
| `FarLight` | -94.0, -23.8 | -90.00 | -106.50 | 16.50 | `Terrace` -108.00 |
| `Crystal` | -31.8, -61.9 | -155.60 | -170.48 | 14.88 | `Terrace` -173.00 |
| `SwayRoot` | -23.3, -181.9 | -11.52 | -26.00 | 14.48 | `Terrain` -27.00 |
| `SporeField` | -24.0, -168.0 | 6.00 | -5.59 | 11.59 | `Terrain` -6.09 |
| `LightShaft` x2 | -330.0, -450.0 | -103.50 | -112.25 | 8.75 | `GillDisc` -178.75 |

Re-measured after the moves: 8 of the 9 read gap **0.00**, and `SwayRoot` reads **+0.07** on
uneven `Terrain`.

Save: **W02 v31**, SAVE ACK, 73-part sample, 0 added / 0 removed / 0 moved. The 73-part sample does
not include these props (they are deep-hall parts and the sampler takes every 25th part), so the
saved numbers rest on the table above, not on the diff.

### Refused, and why (no design call made)

| part | at | sits | above | why refused |
|---|---|---|---|---|
| `Rod` | -44.0, -13.5, -473.2 | 1.86 | `ShaftCore` | 2 parts in the landing box |
| `FarLight` | 7.6, -90.0, -700.0 | 16.50 | `Terrace` | 2 parts in the landing box |
| `GlowCaps` | -6.6, -47.6, -510.4 | 9.96 | `SpiralStep` | 1 part in the landing box |

---

## Design calls for the owner, one line each

1. **W03's vault doorway:** cut one 24-wide opening through `WallN` at z -253.5 (opening x +-12, from the slab bottom to y -20.5) to open the sealed shaft, or leave the shaft sealed.
2. **W02's `Rod` at (-44, -13.5, -473.2):** 12.16 above `ShaftCore` with 2 parts in the landing - move the 2 parts, or drop the rod aside by hand.
3. **W02's `FarLight` at (7.6, -90, -700):** 16.50 above `Terrace`, landing blocked - hang it, or clear the landing.
4. **W02's `GlowCaps` at (-6.6, -47.6, -510.4):** 9.96 above a `SpiralStep` - a stair needs its lamp on a wall, not on the tread.
5. **The 42 W02 parts with nothing within 40 studs under them** (crystal clusters, root clumps, `HG_Hollow_SporePod_A` at (-31.5, 162.2, -203.1), the `LanternFungus` stem at (-23.3, 65.9, -181.9)): each needs a rock or a layout call before it moves.
6. **The 3 W02 parts with no floor under them at all:** same answer as 5.
7. **318 mushroom-gill seam pairs on W02:** cosmetic, and they need one decision on gill thickness, not 318 moves.
8. **The 5 `CoolWallLamp`s now on the hall floor** of `HG_DeepHall_C`: name the wall and they go back up.
9. **`Architrave_W_7` and `Architrave_E_3`** cut 1.34 and 1.48 through `RoofSlab` and `RoofPortal`: a 1.5-stud move or a builder change.

## Stale Play sessions

Two BETA Play sessions from the earlier pass had been running 16.7 hours. Both were stopped before
Edit work began. No session older than an hour was left running this pass.
