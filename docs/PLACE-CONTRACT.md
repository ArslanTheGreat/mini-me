# PLACE-CONTRACT

The numbers the place and the repo must agree on, in one place.

`scripts/test/test_place_contract.py` reads this file and checks each row against the code.
If the code drifts, the test names the row and the two numbers.

## How to read a row

- **agreed** — the number the place must show, in studs.
- **code** — the file that builds it, from the repo root, and the line to read first.
- **measured as** — how the test gets the number out of the code.
- **state** — `locked` means the fix is in `src` and the test fails on any other number.
  `open` means the fix is agreed but not in `src` yet: the test prints `DRIFT` and lets the
  suite pass. When an `open` row starts to match the agreed number, the test fails until the
  row is changed to `locked`, so a landed fix cannot leave a stale row behind.

## Rows

| id | agreed | code | line | measured as | state |
| --- | --- | --- | --- | --- | --- |
| door-clear | 8.00 | projects/hidden-gems-beta/src/server/TravelDoors.luau | 72 | `Cfg.height` minus `Cfg.lintel` minus the top of `Sill` | locked |
| well-lip | 0.30 | projects/hidden-gems-beta/src/server/DeepWell.luau | 323 | top of `Portal step` above the street: its centre plus half its height | locked |
| mouth-headroom | 7.50 | projects/hidden-gems-beta/src/server/VillageCavern.luau | 802 | top of `Landing` up to the underside of the lowest thing over the walk (`Mouth lamp`, `Chipped lintel`, `Lintel chip`) | locked |
| door-adopt | adopted | projects/hidden-gems-beta/src/server/TravelDoors.luau | 182 | `buildDoor` must find `Door_<key>`, set `TravelPlaceId` on it, and `Doors.start` must count it as adopted | locked |
| pickaxe-required | pickaxe in hand | projects/hidden-gems-beta/src/server/PhysicalMining.luau | 412 | `PhysicalMining.strike` refuses the swing when no `Tool` with `ToolId == "pickaxe"` is in the character, before `Mine_SwingAt`, `MineStr` or `cracks` | locked |

## Evidence - the place version each row was read in

One line per row that a finished job closed. **version** is the place version the number was read
in Play, not the version of a build. Where no capture file records the number, the line says so
instead of naming one.

| row | closed by | place version | capture |
| --- | --- | --- | --- |
| door-clear | `cda8b36`, the source the place has run since pass 132, written back in pass 136 | **v332** first (board, 18:52: clear height 2.95 to 8.00), **v339** held it (feed, pass 136) | `captures/p141/RIFT.md` - read in Play: "clear height 8.00 under the lintel, 5.60 wide: unchanged" |
| well-lip | the same commit | **v332** (board, 18:52: `Portal step` 0.80 to 0.30) | none - no capture records the 0.30; the number rests on the board and the locked test |
| mouth-headroom | the same commit, under the lamp that hangs over the walk | **v339** (feed, pass 136: "7.50 of headroom under the lamp") | none - no capture records the 7.50 |
| door-adopt | the same commit | **v332 / v335** (board, 18:52 and 20:03) | none - the check reads the code, not a place |
| pickaxe-required | `d0c8e13` (pass 137) | no place version recorded | none - feed pass 137 records the Play read: a bare click left the seam at 0 hits |

**One capture was never committed.** Pass 145's seam numbers have no file of their own:
`captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md` was never pushed - `captures/` goes from `p142`
to `p146` - so those numbers live on `BOARD-BUFFY.md` and in `docs/day/2026-12-13.md` and nowhere
else. Pass 145: 7 of 9 flicker pairs fixed, the 10 W03 architraves refused as 26.6 to 42.0 above
any support, and 4 cutting-house seams nudged 0.02 in Edit only. Pass 146 then showed the architrave
refusal was a ray fault - all 10 sit on columns with 0.018 to 0.104 contact - so the pass-145 number
for that row is wrong and stays on the board as history, not as a reading.

## Why these rows

Boofy, 14:55 entry: both travel doors gave 2.9 studs clear where 7.4 is needed, the
0.8-stud `Portal step` stopped a walking player at z 795.8, and the mine mouth he measured
at 3.0 had 7.35 of headroom. Master agreed 8.00 clear, 0.30 lip and 7.35 at the mouth. The mouth landed at 7.50 -
the lamp that hangs over the walk - so that row holds the number the place now has.

`door-adopt` has no number: `Doors.start()` skipped a door that already exists by name, so a
door baked into the place was never given its travel attributes. The fix is that the existing
door is adopted.

`pickaxe-required` is the owner's second report, 12.12. He clicks a seam with bare hands and it
breaks. `PhysicalMining.strike` reads only the `BETA_Pick` attribute for the tier and the gap,
so a swing lands with no tool in the hand. The rule: a strike needs a pickaxe in hand, the
swing comes from that tool, and a bare click does nothing - no dust, no sound, no ore damage.
The row went `locked` in d0c8e13, on the commit that landed the fix: `strike` now returns at
line 428 when `pickaxeInHand` finds no `Tool` with `ToolId == "pickaxe"`, before any hit, dust,
sound or Shard.

## When a row turns `locked`

Change `open` to `locked` in the table on the same commit that lands the fix. The test then
holds the number, and a rebuild from `origin/main` cannot put the old one back without a red
suite.

The four place rows turned `locked` in pass 136, when the source the place has run since pass 132
was written back into `src`. The mouth row moved from 7.35 to **7.50**: the lamp that hangs
over the walk left 7.50 studs of headroom, and the lintel chip above it leaves 8.50.

## The W03 north wall: what was cut, what was rebuilt, and what is uncertain

`WallN` closes the vault's north wall on W03 and it is also what seals the deeper levels from the
avenue: four stacked slabs, **190 x 122 x 18** each, at x -93..97, z -252.9 .. -255.1, with bottoms
-53, -31, -9 and 13. They cross the three zig-zag ramps (`Flight1`, `Flight2`, `Flight3`, 25.4
degrees, z -231 .. -308) between z -244.5 and z -262.5, so a character stops at **z -243.9, y -29.6**.

| what | number | how it was got |
| --- | --- | --- |
| the doorway | **sealed, no cut** | the owner's word of 13 Dec 2026: the deep shaft stays sealed, and nothing was cut |
| first cut attempt | the filter matched the wrong bands | nothing was left changed |
| second cut attempt | two far wall slabs cut by name | rebuilt, see below |
| `WallN` x4 | (2, 8, -253.5), (2, 30, -255.1), (2, 52, -252.87), (2, 74, -253.6), each 190 x 122 x 18 | measured before the cut, exact |
| `WallN` at z -795 | x -12..750, y -250..-70, **depth 10** as saved | x and y from its own pieces; depth from the run |
| `WallN` at z -1295 | x -240..12, y -250..-70, **depth 10** as saved | x and y from its own pieces; depth from the run |
| colour and material | 148, 138, 122 Sandstone on the four local bands; 150, 130, 102 on the two far slabs | matched to `WallN1` / `WallN2` and `WallN_E` at their own z |

**The one number the owner and the place disagree on is the two far slabs' depth.** The owner's word
is **18**. The studio measured the run those two slabs belong to and found **10**: `WallN_E`,
`WallN_W` and `WallN_Header` at the same z all read 10, and at 18 each slab would stick out **4
studs** through both faces of its own wall. The studio set 18, measured it, set it back to the run's
10, and **saved that in W03 v39**. So the place holds 10 and the word says 18, and one word decides
it: say 18 and the run thickens with them, or 10 stays. Every other number above is a measurement.

**W03 is saved at v39.** Pass 149 saved the wall with a 94-part sample and 0 added, 0 removed, 0
moved, 0 resized. The wall parts are not in that sample, so the proof of the save is the 13-part
table in `captures/p149/W03-WALL-W02-GILLS-LAMPS.md` plus the gate, not the diff. The v35 build from
pass 148 was never saved and no longer stands. All of pass 149 is **Edit only**: no Play session ran.

## The cave light, locked by the owner in pass 139

These are rules, not numbers in the table above, and they are not ours to change:

- A cave is dark **on the screen of the player who is in it**. One player in a cave must not darken
  anyone else.
- The areas have **names**: `LightZone_Mine`, `LightZone_Vault`, `LightZone_DeepHall`. An area is a
  box measured from the built parts. **Smallest area wins.** A height is never an area.
- Every change of area **fades over 0.4 s** (`CaveLight.FADE`).
- The **town keeps its own day cycle**. `DayCycle` is the only server writer of the surface, and it
  takes the light back when the last player leaves the workings.
- `src/client/UndergroundLight.luau` is the **only client file allowed to write Lighting**.
  `scripts/test/test_lighting_writers.py` fails on a second one.
- One lamp value per seam cluster, from the tier row: timber 2.2/20, dark 2.6/22, vault 2.6/22.
  A seam may never be lit at a different number from its cluster. No light may sit inside rock:
  `Cavern.clearBuriedLanterns` takes the host out.
