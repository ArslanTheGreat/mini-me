# Pass 12 — the capture gate is open

## Gate: proven

In Play: `StillCamera` set on the local player, `CameraType = Scriptable`, and the lens written
every frame inside `RunService:BindToRenderStep("Still", Camera.Value + 1, ...)`. The character
was moved to (120, 6, 380), out of the shot. Lens (30, 20, 320) aimed at `EmberColumn`.

```
want=(30.0,20.0,320.0)  got=(30.0,20.0,320.0)  posdiff=0.00  dot=1.000  still=true
```

The frame matches: `95-gate-1.jpg` shows the hub island from (30, 20, 320) — the green field,
the Skyreach pillar with its "ASCEND TO SKYREACH" sign, sea to the east and the horizon beyond.
The readback and the picture agree, so a Scriptable camera **is** a valid capture camera in Play.

The earlier failure was two faults together: `ActionCamera` was still writing (fixed in pass 8
with `StillCamera`), and the lens was set once instead of every frame.

## 1. Harbour read — NO

At 1100 studs in daylight with the new fog, **the volcano does not read.** The frame shows the hub
foreground, open sea, and only a faint pale shape on the horizon. No cone, no ember column, no
plume. Two things are wrong with this particular shot, and neither is the fog:

* The lens at (30, 20, 320) looks **across the hub island**, so the hub fills the lower half and
  the far island sits behind the hub's own edge.
* The lens is 20 studs up, close to the water, so a 1100-stud island is compressed against the
  horizon.

The next shot needs the lens past the hub's shoreline and higher, e.g. (420, 90, 250).

## 2 to 4 — not done

Hut trim, boats, sub, cards: unchanged. This pass spent its budget proving the gate.
