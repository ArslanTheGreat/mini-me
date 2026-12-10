# Pass 24 — water launch, two attempts, still no boat

## What shipped (build gate ok)

A `launch_point(pad)` helper steps seaward from the pad two studs at a time up to 60 and returns the
first point where the downward ray finds sea, at surface + 1.6. Both the pad prompt and
`quick_summon` use it; if no sea is found the prompt reads "No water to launch" and nothing spawns.

## Attempt 1 — failed on my own mistake

`launch_point` was declared **after** `quick_summon`, so the call resolved to a nil global:

```
ServerScriptService.Server.VehicleBay:722: attempt to call a nil value
```

Fixed by forward declaring it beside the module state. Gate green.

## Attempt 2 — the boat does not spawn at all

```
VehicleBay 49333
summon=false   no skiff
```

`launch_point` found **no water within 60 studs** of `GaragePad_skiff` at (-120, 0, 98), so the new
rule correctly refused to launch — and that is the whole finding: **the skiff pad is more than 60
studs from water.** The old `pad + radial*38` put a hull on rock for the same reason. The pad is on
the hub plateau, not at the harbour edge.

So the water rule works, and it exposes the real defect: the pad is in the wrong place. No boat, no
crossing, no landing, no pier frame — nothing captured, so nothing to view.

## Boat work is stopped, as instructed

Two attempts made. Items 3 were not shipped either, because the budget for this pass went on the
two launch attempts and the diagnosis.

## The fix for next pass, one line each

1. Move `GaragePad_skiff` (and sub, ferry) to the harbour water edge, or raise the seaward search to
   200 studs.
2. Then the launch proof: water under the hull, then three seconds of 30+ studs/s.
3. Then dock, land, reboard, home, and the owed frame.
