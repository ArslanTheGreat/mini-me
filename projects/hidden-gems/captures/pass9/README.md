# Pass 9 — camera proof, and the two measured reasons the harbour shot is empty

## 1. Camera proof

Set the Player attribute `StillCamera`, set the lens, waited 0.8 s, then read the camera back:

```
want=(150.0,60.0,235.0)  got=(150.0,60.0,235.0)  posdiff=0.00  lookdot=1.000  onScreen=true at 1277,582
```

The readback is exact. **But the captured frame does not match it.** `70-camera-proof-1.jpg`
shows the quarry plaza with the character's back in the middle and "CRYSTAL MINE" signage, not
a 1100-stud sea view. So the camera CFrame holds while the picture does not come from it.
That is a capture-path fault, and it is the thing to fix next; it is not the island.

## 2. Fog, measured at shot time

```
FogStart 0   FogEnd 669   FogColor (160,183,205)   Atmosphere Density 0.166   Haze 1.140
Workspace.StreamingEnabled = true
```

Two facts follow:
* At 1100 studs the island is **431 studs past the fog end**, so it cannot read in daylight.
  This is the fog answer: the day cycle closes at 669 studs at that moment.
* `StreamingEnabled` is on, so parts 1100 studs from the camera may not even be loaded.

I did not finish the no-fog comparison shot: the second camera write read back as
(-9.7, 4.6, 24.3), the player position, so `StillCamera` had already been cleared and the
frame is invalid. `71-nofog-1.jpg` proves nothing and is kept only as evidence.

I did not ship a fog change. Raising the floor is a real candidate, but a spec pins the
per-phase fog values and I will not move them blind without the no-fog frame to justify it.

## 3 to 5 — not done

* Hut frame: not taken.
* Boats: not driven.
* Sub: not tested.
* Dual 3D cards and live miners: not started.
