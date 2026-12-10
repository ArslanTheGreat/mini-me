# Pass 5 captures — 2026-12-10, one Studio Play session

Play ran the owner's open place with scripts injected over the bridge. Nothing was published.

## Ember Isle look

| file | verdict |
| --- | --- |
| `31-ember-air-1.jpg` | Air view from 600 studs at clock 14. The cone now reads as a dark mountain with a broken ridge (the shoulder and spurs show), not one warm mass. **Still washed grey by fog** at that range: fogEnd at dusk was 660 in the day cycle, so only a day-time frame keeps the basalt colour. |
| `30-ember-from-harbour-1.jpg` | Harbour view, 1100 studs. The island is fogged to a pale silhouette. This is the finding that produced the `DayCycle` fog change. |

The measured build line this session: `blocks=236, seams=10, CraterRimTop=48.5, CraterFloorTop=42.5`
(236 blocks, up from 221, is the six spurs, the shoulder ridge and the eight rim boulders).

## Hut and market

| file | verdict |
| --- | --- |
| `32-hut-front-1.jpg` | **Wrong frame.** The lens height was taken as 334.5, but the hut wall runs 331.2 to 336, so the camera sat above the door and looked along the terrace rim. Trees and deck planks are visible; the trim is not judged. |
| `33-market-medallion-1.jpg` | Captured from 8 studs. Not judged. |

The lens and target are now computed from the nine `hut(market, ...)` placements parsed out of
`CrownIsle.luau` with the plaza offset, instead of by hand, but the height constant was wrong.

## Walk proof on Ember Isle

Positions reached by real walking (`Humanoid:MoveTo`, no teleport after the landing):

| moment | position | health |
| --- | --- | --- |
| landed on the beach | (1712, 5.6, -811) | 100 |
| first terrace | (1802, 35.5, -853) | 100 |
| top of the climb, stuck | (1856, 45.5, -879) | 100 |
| crater floor | (1899, 45.5, -899) | 95 |
| after 6 s of heat | (1899, 45.5, -899) | 93 |
| walk out | (1851, 45.9, -877) | 100 |

**Two problems the walk found:**
1. The climb stops at (1856, 45.5, -879). The player repeated that position for six seconds,
   so the direct line from the beach to the rim is a dead end at that terrace.
2. The walk out did not return to the beach; it stopped on the same terrace.
   There is no cooling exit on the line the climb uses, which is the dead end the brief forbids.
3. No `HeatWarning` or `HeatLevel` attribute exists on the character, so the warning the heat
   zone was supposed to raise is not readable. Damage did apply (100 to 93), and it healed back
   to 100 on leaving.

## Ladder on a real vein

**Not proven.** Sixteen real left clicks at the on-screen centre of
`VolcanoIsle/VolcanoSeams/VolcanoSeam_1/CrystalVein_1`, taken from 13 studs with the camera
aimed at the vein, did not break it. Gems stayed at 331425 and `HiddenGemsReveal` never
appeared. `34-ladder-mid-1.jpg` and `35-ladder-late-1.jpg` are frames of that attempt, not of a
ladder, and `36-card-1.jpg` is not a card. They are kept only as evidence of the attempt.

## Not done

* Boats and submersibles: not started this pass.
* Trim fixes on the hut and market: not judged, so not fixed.
