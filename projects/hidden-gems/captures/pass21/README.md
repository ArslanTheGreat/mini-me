# Pass 21 — the bay sweep is not fixed, and here is every number

## What I changed (all committed, build gate ok)

1. `workspace.DescendantAdded` registers any `GaragePad_*` part as it appears.
2. A deferred loop sweeps every 0.25 s up to 240 times until one bay exists.
3. `VehicleBay.build()` now calls `VehicleBay.start()`, because boot only called `build()`.

## What the running place says

```
VehicleBay 46168          (source written in Edit mode)
Game Started / Success / day pinned
bay_count=0  no_manual_sweep
```

Before that, with the same code and no manual sweep: `bay_count=0`.

## Why my three fixes did not move it

`Boot.luau` already does both things: line 2548 `VehicleBay.build(world)` and line 3050
`VehicleBay.start()`. So the module is started at boot, the sweep in `start()` runs, and the
result is still zero bays. The registration never sees a pad.

The contradiction is sharp: in **pass 18** the same `sweep_bays()` code, run on a **freshly created**
module, found **16** pads and filled **16** bays — `before=0 after=16 pads=16`. The running module
finds **0**. Same function, same frame, same workspace. So either the running module's `Vehicles`
lookup returns nil for every `GaragePad_*` name, or the pads it can see are not the pads a fresh
module sees. I did not get to the bottom of that in this pass, and I did not change the code again
without knowing which.

## Consequence

`quick_summon` still needs a hand sweep, so the docking run was not started: **no docking, no
step-off, no walk ashore, no reboard, no return leg, and no pier frame.** That frame is still owed.

## 4 to 8 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the cards and miners, the sea mark, the
clear-line lens helper, the hut and market trim: none attempted.

## The one experiment that settles it

In the running session, print the first three `GaragePad_*` parts and, in the same chunk, call
`Vehicles.by_id` on each name from **that same module**. If the lookup is nil, the running module
holds a stale `Vehicles`; if the lookup works, the pads are not visible through the sweep's iterator.
That is one probe, and it names the cause outright.
