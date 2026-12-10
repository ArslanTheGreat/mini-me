# Pass 3 captures — 2026-12-10, one Studio Play session

Scripts were injected over the MCP bridge into the owner's open place (ActionCamera,
ProspectScope, Showcase, Survival, CrownIsle, Archipelago, FloorDress) and Play ran
that place, not the Rojo build. Nothing was published.

| file | what it shows | caveat |
| --- | --- | --- |
| `pass2/11-third-person-orbit-1.jpg` | Character in frame on the quarry floor while the camera is turned by a right-mouse hold and drag. | The big yellow glow is a zone light next to the player, not part of the camera test. |
| `pass2/13-crown-market-1.jpg` | Crown Isle at night, character in third person, dressed lawn with tone patches at the bottom edge, party trail and find ring. | Framed by the walk, not by a still camera; shows the floor, not the hut trim. |
| `pass2/13-hut-1.jpg` | Rejected: the placement landed the lens inside the island, so the frame is dark rock and crystals. | Not evidence of the hut. |
| `pass2/14-market-1.jpg`, `15-lighthouse-1.jpg`, `16-island-edge-1.jpg` | Attempted stills for the market shelf, the harbour lighthouse and the meadow shore. | The same placement problem; not judged. |

## Measured in the session

* `Player.CameraMode` = `Classic` at start, and again after forcing `LockFirstPerson` and
  waiting 0.2 s.
* `Player.CameraMinZoomDistance` = 4 at start; setting it to 0.5 puts it back to 4.
* Camera-to-character distance 13.1 while idle and 14.2 while holding right mouse and
  dragging, so the orbit turns and the character stays in frame.
* Three real veins mined: Quartz x2 at the quarry (+1664 gems each), Kelp Amber in the abyss
  (+1714). The roll stayed below the rare band each time, so the banner path fired and the
  five-rung ladder did not.
* Air change seen working: oxygen fell about one point per second at depth 84 instead of
  draining the tank, and the character never suffocated during the abyss run.

## Not shown

No video (the bridge has no video handler in this session). No mobile or gamepad capture.
No close-up of the new hut, market or lighthouse trim, and no still of the five-rung ladder
on a real mined vein.
