# Pass 7 captures — 2026-12-10, one Studio Play session

Play ran the owner's open place with scripts injected over the bridge. Nothing was published.

## Harbour in daylight — still does not read

The day cycle was pinned for the shot (a server loop set ClockTime 13.2, FogEnd 2600,
haze 0.28 every 0.05 s, because the DayNight module cannot be disabled from outside).

| file | verdict |
| --- | --- |
| `50-ember-harbour-day-1.jpg` | Daylight, 1100 studs, small beacon. **No volcano visible.** |
| `52-ember-harbour-day-1.jpg` | Daylight, same lens, **enlarged beacon** (blocks 384, beacon top 372.5). **Still no volcano visible.** |

Both frames show the Verdant beach in the foreground and open sea to the horizon. Neither
shows a cone, an ember column, a plume or a rim glow. The beacon was doubled and the read
still fails, so the cause is not beacon size. It is either the camera line (the island is
not where the lens is pointing) or something between the lens and the island, and this
pass did not find out which.

## Hut trim — still not framed

| file | verdict |
| --- | --- |
| `51-hut-333-1.jpg` | Lens at y=333. **The hut is not in frame.** The camera sits beside grey boulders on a terrace rim with trees to the left. The positions parsed from `CrownIsle.luau` do not match the built huts, so the trim is still unjudged. |

## Not tested this pass

* The boat run (harbour to Ember Isle, land, walk off, return) was not driven.
* The sub dive and surface were not tested.
* Only the code for both was written and gated.
