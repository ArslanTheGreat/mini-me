# Pass 8 — where things really are, and the camera bug behind every bad still

## Measured in the live place (not guessed)

* `VolcanoIsle` is a Folder under `HiddenGemsWorld`, with children VolcanoBody, VolcanoCrater,
  VolcanoBeach, VolcanoShore, VolcanoTrail, VolcanoBeacon, VolcanoSeams and ten CrystalVein.
* `EmberColumn` at (1900, 218, -900), size 38 x 300 x 38, transparency 0.55.
* `EmberCore` at (1900, 218, -900), size 11 x 320 x 11.
* `CraterHalo` at (1900, 82, -900), size 0 x 176 x 176.
* Ray from the harbour lens (150, 52, 235) to the beacon: **clear**. Nothing in between.
* Huts: `CloudMarket` holds the cluster. First hut `HutWall` at (-1453, 336, -42), size
  22 x 9 x 16, so the wall runs y 331.5 to 340.5 with its front face at z = -50; roof to y 344.
  Nine huts sit around (-1453 to -1333, 331, -42 to +42).

## The real bug behind passes 5 to 7

Every still since pass 5 was the **player camera**, not the lens I asked for.
`ActionCamera` writes the camera every frame, so a scripted camera is overwritten before the
capture. Disabling `Main` to stop it drops the client to the title screen, which is why one
frame came back as a menu and another as black.

Fixed in code: `ActionCamera` now stands down while the Player attribute `StillCamera` is
true, and the still helper sets it. Committed and gated.

## Frames

| file | verdict |
| --- | --- |
| `60-ember-harbour-1.jpg` | Black. Night, before the clock was pinned. |
| `62-ember-harbour-1.jpg` | Title screen. Main was disabled. |
| `63-ember-harbour-1.jpg` | Title screen again, same cause. |
| `64-ember-harbour-1.jpg` | Daylight and in play, but still the player camera: beach in front, a faint pale shape on the horizon. **The volcano does not read.** |

## Not done in this pass

* The harbour read is not proven. Beacon size is not the cause (measured above), the ray is
  clear, so the remaining suspect is the camera and the fog, and the fix for the camera is
  only now in place.
* Hut trim: not viewed, not fixed.
* Boats: not driven. The lost-vehicle return, skiff water mode and rescue are code only.
* Sub oxygen: not tested.
* Dual 3D cards and live miners: not started.
