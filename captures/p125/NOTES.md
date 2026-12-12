# p125 - Hollow Lanterns (W02) and Lost Meridian (W03) stills

Shot 12 Dec 2026 in **Play**, one Studio window per place, through the hub bridge. Player
`Mundane_Lion`, viewport 2554 x 1192. Third person: the character stands in frame in every shot,
and the camera is behind her. No part was edited, nothing was saved, nothing was published.

- `w02-01.jpg` - the arrival bowl from behind her: the travel doors and the HOLLOW LANTERNS board
  on the right, the black shard field on the left, and the big pink-capped lantern fungus glowing
  through the opening ahead. This is the first thing a player sees after the door.
- `w02-02.jpg` - the main hollow, wide: tan floor, blue-black rock, two lantern fungi with pink
  gill discs, black jagged shards across the floor, a pale stone column stump in the middle, and
  small bright green mushroom clumps at the right. The place reads as a cave, not a room.
- `w02-03.jpg` - the wooden haul deck and its lamp posts, seen from the rock lip beside it. Blue
  haze fills the far opening, the deck runs down to the left, and the basin and lamp line sit
  below. The deck is the one built thing in the map that looks used.
- `w02-04.jpg` - the shaft landing at y -24: she stands on dark rock in front of fallen black
  slabs, with shard shapes and green fungus on the ledge above. Very dark; only the fog line
  behind her gives the shape of the space.
- `w03-01.jpg` - the arrival terrace from behind her: two dark gate pillars with pale cube lamps,
  the yellow, blue and violet crystal fans on the ledges, the spoked sun disc cut into the paving,
  and the bright doorway of the avenue ahead. The clearest arrival shot of the two maps.
- `w03-02.jpg` - the avenue, wide: sandstone walls and ceiling, square black columns with
  capitals, yellow and violet crystal fans on the floor, fallen blocks, and the sun disc at the
  far end. Tight, straight, and lit in pools.
- `w03-03.jpg` - the gallery shaft at x 170: she stands on the L3 deck between two ranks of black
  columns, with the decks stacked below her and the dark wall behind. The vertical stack of the
  place is plain here.
- `w03-04.jpg` - the great hall at y -250 from the water: a wide flooded floor, black boulders and
  a rock mass on each side, the colonnade and its lintels above, and the pale end wall. This is
  the largest single space in either map.

## How the stills were taken

A still needs the camera to stay put: `execute_luau` puts `CameraType` back to `Custom` when the
call ends. So one client `task.spawn` loop held both the camera CFrame and the character's position
from workspace attributes, and each shot only set those attributes, waited, and captured. The pose
is a Play-only client action; it is not in the place file.

## What this job could not do

- Both maps are dark by design, and the two shots at y -24 and y -250 are as dark as the maps are.
  Nothing was brightened, so those two show the real light level.
- Some wide shots had to be aimed by ray cast rather than by eye, because moving the camera far from
  the character puts it inside rock. Each shot was checked and re-taken when the camera clipped.
- The character is held in place, so she stands still; this is not a walk-through.
