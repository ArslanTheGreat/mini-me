# p126 - the mines stills

Shot 12 Dec 2026 in **Play** on BETA `102583151469622`, through the hub bridge, player
`Mundane_Lion`, viewport 2554 x 1192. Third person: the character stands in frame in every shot.
The HUD was switched off for the shots (Play only). No part was edited, nothing was saved.

- `mines-01.jpg` - the mine mouth at the surface: the timber portal framed in a sandstone pit, with
  her standing in front of it. The frame is readable, but the shot is mostly wall.
- `mines-02.jpg` - inside the timber tier: brown timber walls and beams, a dark seam body at the
  left, and a bright yellow light slab that passes through the wall at the top left. This is the
  best single picture of what is wrong in the tiers.
- `mines-03.jpg` - the dark tier: almost black. One lit doorway and one yellow light panel are the
  only things that read; no seam face can be seen from here.
- `mines-04.jpg` - the deep trail: a timber wall with beams, loose beam ends in the air at the left,
  and her with the pickaxe on the walkway.

## How the stills were taken

A client `task.spawn` loop held the camera and the character from workspace attributes, because
`execute_luau` puts `CameraType` back to `Custom` when the call ends. Each shot set the pose and
waited three seconds. BETA reloaded the place several times during the job and stopped Play; each
shot was retaken after a restart and its pose checked before the capture.

## What this job could not do

- The dark tier is dark by design and there is no light to raise, so `mines-03` is near black. It
  is the honest picture of the room.
- The tier rooms are low and full of walls, so a wide camera 10 studs behind the character often
  ends up inside rock. Each shot was moved until the camera was inside the room.
- No seam face is lit well enough to photograph in the dark or vault tier; the sunken seams are
  measured, not shown.
