# p124 - the BETA swing, the HUD at spawn and the tool in hand

Proof job on BETA `102583151469622` (universe `10783977372`), through the hub bridge, session
`ad08a4a4-b86f-4ad8-9203-de108bdc0a36`, player `Mundane_Lion`, Play only. No part was edited and
nothing was saved. Viewport 2554 x 1192.

- `swing-01.jpg` - at rest, camera behind her in third person: the pickaxe stands in the right
  hand, haft up, pale block head at shoulder height. Looks right for a tool at rest.
- `swing-02.jpg` - the strike, 0.20 s into the track (pitch 78 deg): the head is now level with
  the hand and past it, pointing to her right. The tool reads as thrown forward, but the arm is
  still hanging down: only the pickaxe turns, the shoulder and body do not move.
- `swing-03.jpg` - the follow-through, 0.27 s in (pitch 44 deg): the head is a little above level
  and short of the strike. It reads as the same turn easing back, again with no arm motion.
- `swing-04.jpg` - after the return, 0.40 s in (pitch 0): the pickaxe is back where it started,
  so the picture matches `swing-01`. Looks right: the track ends where it began.
- `swing.mp4` - three real swings, one 0.4 s track each, fired by pressing F three times
  (`[Swing] arc aim` and `[MineLife] swing ... hits 0` in the log each time). 5.9 s, 2544 x 1184,
  camera 4.96 studs behind her. The recorder runs at about 10 frames a second, so each swing is
  only about 4 frames; the motion reads, but short. The pickaxe turns in a full arc at the hand
  and the arm stays still.
- `hud-spawn.jpg` - the whole screen right after spawn, day. No card is open: the collection
  panel is not in `PlayerGui` at all. 7 buttons are drawn (BAG, GEMS, PARTY, MAP, SHOP, SET and
  PICK LOADOUT) of 44 button objects under `PlayerGui`; none is off screen. The middle of the
  screen is clear: the centre point is the character, with no GUI panel over it. A Mica Vale card
  floats in the world beside her (`GirlCompanions/Card anchor 1`, 6.4 studs from her), not over the
  centre. Two labels collide at the top left - "BREAK YOUR FIRST SEAM" and "NEXT: TIMBER
  WORKINGS 0/11", with `Shards 200` behind them.
- `tool-hand.jpg` - the right hand and the pickaxe from the front, 2.9 studs out, 45 deg lens.
  The head is a plain pale block about one stud across with a small collar and a wood-textured
  haft. It reads as a wooden mallet, not a pickaxe: no point, no metal, no edge.

## How the stills were taken

A swing lasts 0.40 s, which is faster than a screenshot can be timed. For the four stills I
stopped the swing loop and wrote the offset the live swing writes at that moment
(`PickaxeSwing.frame("swing", t)` through `PickaxeSwing.offset`, onto the tool's `RightGrip.C0`),
then took the picture of that pose held. The clip is the real track, unmodified, played by real key
presses.

Client-side changes for the shoot only, all lost when Play stopped: the camera was placed
behind her, `Lighting.ClockTime` was set to 13 for daylight, three closed HUD panels were forced
off, and the held tool pose above. Nothing was saved.

## What this job could not do

- The place reloaded twice while I worked and Play restarted with it; the HUD in the pictures is
  the toolbar build (BAG / GEMS / PARTY / MAP / SHOP / SET) from the last session.
- A night picture: `Lighting.ClockTime = 22` did not hold; the map's own day cycle brought the
  light back within seconds, so there is no night still.
- A closer read of the swing: the recorder's 10 frames a second is too slow for a 0.4 s move. A
  higher frame rate, or a slower track, would show the arc better.
