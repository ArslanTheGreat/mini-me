# Pass 6 captures — 2026-12-10, one Studio Play session

Play ran the owner's open place with scripts injected over the bridge. Nothing was published.

## Ladder and card — proven

`44-ladder-b-1.jpg` is the proof this pass was for. It shows the five-rung ladder
(NORMAL · LUCKY · INSANE · GODLY · MIRACLE) with the marker on INSANE, the
"RARE VEIN SIGNAL" title, and the portrait card over the settled reveal:
**Auric, EPIC, POWER x74.7, CLAIM, SPACE OR CLICK TO CONTINUE**, cards 9/12.
The HUD gems read 491229 in the same frame.

Measured swings on `VolcanoIsle.CrystalVein` from 7 studs flat:
`HitsRemaining 4 → 3 → 2 → 1 → 0`, then the reveal appeared inside 0.25 s.
Gems went 411327 → 491229 across the two veins mined this session.

Pass 5 failed for a plain reason: the player stood 13.0 studs away, which is exactly
`Configs.mineRange`, and the click was aimed at the model pivot instead of the vein's
`Core` part. From 7 studs with the camera on the core, every swing lands.

| file | verdict |
| --- | --- |
| `43-ladder-a-1.jpg` | First frame after the break, ladder still climbing. |
| `44-ladder-b-1.jpg` | **The proof.** Ladder at INSANE plus the Auric card. |
| `45-card-1.jpg` | Card after the ladder settled. |

## Trail walk

Real walking (`Humanoid:MoveTo` along the built treads), every leg somewhere new:

| moment | position |
| --- | --- |
| beach | (2086, 9.2, -975) |
| tread 12 | (2031, 21.5, -822) |
| tread 24 | (1869, 39.0, -799) |
| tread 36 | (1810, 39.5, -945) |
| tread 48 | (1940, 41.5, -987) |
| tread 60 | (1970, 51.2, -877) |
| crater rim | (1936, 53.2, -849) |
| back down | (1967, 51.2), (1948, 42.3), (1800, 34.4), (1793, 26.4), (1957, 25.5) |
| beach again | (2084, 9.1, -972) |

The first build of the trail did **not** work: every tread took its height from a smooth
cone, so most sat under the next terrace and the walk blocked at y=45.9. After the fix
(each tread reads the terrace that owns its radius) the climb reaches the rim at 53.2
and comes back to the beach.

## Heat

`VolcanoHeat` sampled every 0.5 s while standing in the crater:
`0/false, 0/false, 37/true, 37/true, 74/true, 74/true, 100/false (burning), …`
Damage starts only at 100. Health went 100 → 98, and the player healed on the way out.
`HiddenGemsHeat` was present in the GUI list while burning.

## Stills

| file | verdict |
| --- | --- |
| `47-ember-harbour-1.jpg` | **Not judged.** The frame came out at night through the day cycle, so the island is dark. The beacon cannot be judged from it. |
| `49-hut-1.jpg` | Lens at y=333 as asked. Not viewed before this pass closed. |

## Boats — read, not built

`Vehicles.luau` has seven specs. The boat is `skiff` — "Glass Skiff", mode `hover`,
maxSpeed 44, 2 seats — so it has no water-specific behaviour and no depth rating.
There is **no** respawn, auto-return or lost-vehicle handling anywhere in
`Vehicles.luau` or `VehicleBay.luau`: the grep for respawn/auto_return/return_home/lost
returns nothing. Untested this pass: whether the skiff reaches Ember Isle, and whether
the sub carries its own oxygen.
