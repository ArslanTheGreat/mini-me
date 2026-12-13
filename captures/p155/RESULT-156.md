# Pass 156 - the pickaxe grip and the swing, measured

## Calls
- `python3 tools/beta_bridge.py luau --dm Server --code-file ...` for every pose read (the client copy does
  not own the character, so joint writes there never moved the rig: all keys read identical on Client).
- `python3 tools/p155_grip.py shot captures/p155/grip-markers.png` - `screen_capture` with `capture_id` and
  `studio_id` only.

## Grip
The placed MeshPart carries the head at **-X** (marker proof: `grip-markers.png`, `grip-markers-zoom.png`,
`grip-zoom.png`). Fist on the butt: **fist -> butt 0.39 studs, fist -> head 2.91**, head **+2.31 up over the
fist**. `C0` candidates at the rest pose, head end's offset from the fist:
old frame 2.91 ahead / 0 up; its mirror 2.91 down; the frame in the place **2.91 up / 0 ahead**.

## Swing (rest base, ahead = dot with LookVector, up = over the root)
| key | old keys | new keys |
| --- | --- | --- |
| frame 4 chamber | +2.38 ahead, +2.77 up | -1.50 ahead, +0.41 up |
| frame 7 contact | -3.18 ahead, -1.60 up | +0.90 ahead, +1.07 up |
| frame 12 follow | -3.45 ahead, -1.20 up | +1.05 ahead, +0.84 up |

The sign flip alone was measured and was worse (contact 2.46 behind, 2.53 up), so the keys were retargeted
instead: `120/0/-7`, `0/-5/9`, `-12/-5/9`.

## Save
BETA **v406**, "Saved to Roblox", `SAVE ACK - nothing removed, held by BUFFY until 2026-12-13 06:33`.
20,910 parts before and after: 0 added, 0 removed, 0 moved, 0 resized.

## Open
The chamber is low behind the hip (+0.41 up), not cocked high over the shoulder. The owner should see it in
his hands before the angle changes again.
