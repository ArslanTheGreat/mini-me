# Pass 18 — the boat spawns and moves, and does not steer to the island

## 1. Module freshness, solved

Started Play first, then built a **new** ModuleScript `VehicleBay_live` in the running
`ServerScriptService` from the repo source and required it by reference. Probe:

```
sweep=function  count=function  before=0  after=16  pads=16
```

Sixteen pads in the workspace, sixteen bays after the sweep. That is the check that was missing.

The first attempt still failed on `attempt to call a nil value`: the new functions existed but were
not in the module's `exported` table, so a caller saw `nil`. Fixed by exporting `register_bay`,
`sweep_bays` and `bay_count`. Build gate `ok: true`.

## 2. Summon and drive

* `quick_summon(player)` at the pier returned **true** (it was `false` before this pass).
* `Vehicle_skiff` spawned at **(25, −1, 352)**.
* The character sat in `DriveSeat` and the boat moved under throttle.
* Outward run: board (25, −1, 352) → (−54, −1, 312) in **12.4 s**, 831 studs still to run →
  (−719, −1, 271) after **52.2 s**, distance **1497**.
* Steering test, 8 s each way from (−719, −1, 271) at distance 1497: with `+want` the distance
  **grew to 1645**; with `−want` it **grew to 1570**.

So the boat drives, but my steering does not turn it toward the island: both signs increase the
distance, and the speed is about 11 studs/s, not the 46 the spec claims. **The crossing was not
completed: no landing, no walk-off, no summon back, no return leg.** No frames were kept, because
a frame of a boat heading the wrong way proves nothing.

## 3 to 6 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the dual cards and miners, the sea mark,
the clear-line lens helper and the trim: none attempted. The budget went on the module freshness
work and on the drive.

## What the next pass must do first

Read `driveUpdate` and `build_vehicle` in `VehicleBay.luau` and use the boat the way the code
drives it — the axis convention of the skiff hull, and where speed 46 is applied — instead of
assuming a car-like steer sign. That is the one reading that makes the crossing a single loop.
