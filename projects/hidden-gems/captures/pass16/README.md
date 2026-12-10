# Pass 16 — the boat could not be boarded, and here is the exact failure

## What was tried, in order

1. `VehicleBay.quick_summon(player)` with the character at the pier (0, 8, 330): returned **false**.
2. Found the real pads: `GaragePad_skiff` at **(22, -1, 314)**, plus ferry at (13, -1, 314), sub at
   (31, -1, 314), and pads on the far islands. Character moved to (22, 8, 314), 9 studs from the
   skiff pad. `quick_summon` again: **false**.
3. Checked the pieces one by one:
   * `VehicleBay.inspect_build("skiff", (22, 2, 350))` → **true**, the model builds.
   * `Vehicles.can_spawn("skiff", 20)` → **true** for a level-20 pickaxe.
   * `Vehicles.by_id("skiff").mode` → **water**.
   * Console has no vehicle warning at all.

So the model builds, the level check passes, and the summon still returns false. `quick_summon`
resolves the nearest entry in the module's own `bays` table, and that table is empty in the live
place even though the `GaragePad_*` parts exist in the workspace. The pads in this world come from
the archipelago builder, not from `VehicleBay.add_bay`, so they never register with the bay list.

**Conclusion: no boat can be spawned or boarded in the live place through the summon path, so the
crossing was not driven. No positions, no seconds.**

## Consequence

The whole of item 1 depends on this one link, so nothing in it was done: no crossing, no landing,
no walk-off, no summon back, no home leg, no sub dive, no oxygen numbers. Respawn-after-destruction
was not added either, because it cannot be tested while no boat can spawn.

## Items 2 to 4

Dual 3D cards and live miners, the pier sea mark, the clear-line lens helper, the hut trim and the
market shelf: not attempted. Item 1 came first by design and did not finish.

## The fix, in one step

Register every `GaragePad_*` part with `VehicleBay` at build time (or have `add_bay` own those
pads), then re-run the crossing test. That is the next commit.
