# Pass 11 — the player camera is the right tool, and why the aim did not hold

## What was tried

Play was started and the character was moved to the shore near the harbour, twice:

1. Server teleport: `hrp.CFrame = CFrame.lookAt((40,8,330), EmberColumn)`. Result:
   `char=(40,-3,330)`, camera `(39.9,-1.8,317.6)`, look `(0.00,-0.04,1.00)`, beacon off screen.
2. Client pivot (the client owns the character): `char:PivotTo(CFrame.lookAt((30,6,320), EmberColumn))`.
   Result: `char=(30,2,320)`, camera `(30.0,4.3,307.5)`, look `(0.00,-0.04,1.00)`, beacon off screen.

In both cases the camera sat behind the character at the right height and looked due south (+Z),
not at the island.

## Why

With `CameraType = Custom`, the **character follows the camera**, not the other way round: the
humanoid auto-rotate turns the body to face wherever the camera looks. So rotating the body with
`PivotTo` is undone in the same frame, and the view stays where the player last pointed it.

Aiming the player camera therefore needs a **real mouse drag**, which is player input, not a
script write. That is the missing step.

## Next action, measured

From the shore at (30, 320) the island at (1900, -900) is 1870 studs east and 1220 studs north,
so the camera needs a yaw of about 123 degrees from its current due-south facing, then a small
downward tilt. One `user_mouse_input` drag with that yaw, then a capture, opens the gate.

`90-gate-harbour-1.jpg` and `91-gate-harbour-1.jpg` are the two attempts: both show the harbour
looking south, with no island in frame.

## Not done

Harbour read, hut trim, boats, sub, cards: unchanged.
