# p133 - what the entry plate looks like from inside

Read-only in Play, BETA `102583151469622`, 12 Dec 2026. No edit, no save, no publish. HUD off for
the stills. Play is off.

The plate is 12 x 1 x 12 tiles at y -18.5, z 828 to 884. It is solid: 0 missing cells out of 2,628
(p132), and 4 of 5 columns below it have nothing down to y -419.

## What fills the view

Two Scriptable-camera stills, both with the camera inside the space above the plate.

**At (4360, -18.5, 850), looking down and west.** The frame is filled edge to edge with flat rock
faces: tan and grey planes overlapping at shallow angles, a few dark straight edges where one plane
ends and the next starts. No sky, no black void, no opening. The camera sits inside the rock
envelope that the `Spur foundation` blocks make around the mine, and every direction shows that rock.

**At (4360, -18.5, 870), looking down and south.** A wide tan rock floor plane fills the lower two
thirds of the frame. A thin dark seam runs across the frame where the floor plane ends. Under the
seam there is a narrow dark band - near-black rock and dark wood planks at the left edge - and then
the frame is cut by the next plane. To the left and right, wooden planks and a plank wall with a
timber prop sit at the edge of the floor.

## Answer in two lines

The player does not see a slab floating over dark, and does not see a wall of rock either: they see
a rock floor that ends in a thin dark seam, with a narrow band of darkness under its edge.
The 400 studs of nothing are not visible from the plate - the rock envelope hides them - so the void
is a strip at the floor edge, not an open drop.

## What it needs

**A rock skirt**, to close the thin seam where the plate edge meets the dark band. Pillars are not
needed: nothing under the plate is visible, and the rock around it already reads as solid.

## Files

- `captures/p133/slab-850.jpg` - the plate at z 850, view filled with rock.
- `captures/p133/slab-870.jpg` - the plate at z 870, the seam and the dark band.
- `captures/p133/bag-still.jpg` - the same area from the bag attempt; the bag itself is not in frame,
  see the note in the card file.

## Note on the bag

The bag at 320 px is in `projects/hidden-gems-beta/captures/p114/card-320.txt`. Studio Play ran at
2554 x 1192 and the bridge has no viewport or device control, so no 320 px window could be opened.
The panel is 340 x 284 px in fixed offset, so at 320 px it is 20 px too wide: that is measured, not
estimated. The bag still has no bag in it because the capture helper turns the HUD off.
