# Pass 17 — the bay fix is in the repo, and the live place did not run it

## What shipped

`VehicleBay.register_bay(spec, pad)`, `VehicleBay.sweep_bays()`, `VehicleBay.bay_count()`, and a
sweep at `start()` plus a second sweep three seconds later. The pad part is now the source of
truth, so a `GaragePad_*` built by any builder registers itself by name. Build gate: **ok, true**.

## What the live session did

Injected the new `VehicleBay` source into `ServerScriptService.Server.VehicleBay` in Edit mode
(readback `VehicleBay 44736`), started Play, clicked PLAY, pinned daylight, then probed:

```
type=table sweep=nil count=nil register=nil
```

**The running module is the old copy.** It is the same table the game uses (it answers
`inspect_build` and `quick_summon`), but it has none of the new functions. So the Play session
built the world with the old module and the bay fix never ran. The earlier probe failed with
`attempt to call a nil value` on `Bay.bay_count()` for the same reason, not because of a bug in the
new code.

## Consequence

* Crossing: **not driven.** No positions, no seconds, no frames.
* Respawn-after-destruction: not added; it cannot be tested while no boat spawns.
* Sub: not dived. No oxygen numbers.
* Cards and miners, sea mark, lens helper, hut and market trim: not attempted.

## Why the injection did not reach Play, and the fix

Earlier passes moved the island by editing `VolcanoIsle` in Edit mode and Play did use it, so
Edit-to-Play injection has worked. For `VehicleBay` it did not. The difference is that `VehicleBay`
is required by the server boot at startup, so whichever instance the boot holds is the one that
matters, and the replaced source sat on an instance that was already loaded.

The reliable path is to set the source on the instance the running server actually holds, or to
restart Studio so the module cache is empty, then start Play. That is the first step next pass.

## The check that is still missing

A unit check that `quick_summon` finds a bay once the archipelago has built. That needs the bay
list readable from a test, which `bay_count()` now gives.
