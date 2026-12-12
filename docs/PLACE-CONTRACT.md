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
| well-lip | 0.30 | projects/hidden-gems-beta/src/server/DeepWell.luau | 323 | height of `Portal step` (its top above `Ring foot`) | locked |
| mouth-headroom | 7.35 | projects/hidden-gems-beta/src/server/VillageCavern.luau | 799 | top of `Landing` up to the underside of the lowest overhang at the mouth (`Stone course` row 3, `Chipped lintel`, `Lintel chip`) | locked |
| door-adopt | adopted | projects/hidden-gems-beta/src/server/TravelDoors.luau | 182 | `buildDoor` must set `TravelPlaceId` on a door that already exists, not return it untouched | locked |

## Why these four

Boofy, 14:55 entry: both travel doors gave 2.9 studs clear where 7.4 is needed, the
0.8-stud `Portal step` stopped a walking player at z 795.8, and the mine mouth he measured
at 3.0 had 7.35 of headroom. Master agreed 8.00 clear, 0.30 lip and 7.35 at the mouth, so
the numbers here are the agreed ones. Pass 132-135 (`cda8b36`) wrote all four into
`src`, so every row is `locked` and the test holds them.

`door-adopt` has no number: `Doors.start()` skipped a door that already exists by name, so a
door baked into the place was never given its travel attributes. The fix is that the existing
door is adopted.

## When a row turns `locked`

Change `open` to `locked` in the table on the same commit that lands the fix. The test then
holds the number, and a rebuild from `origin/main` cannot put the old one back without a red
suite.
