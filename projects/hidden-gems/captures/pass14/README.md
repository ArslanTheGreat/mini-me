# Pass 14 — Ember Isle moved, and the harbour frame

## The move

`VolcanoIsle.CENTRE` moved from (1900, -900) to **(775, 373)**, with the WorldPlan place and the
ocean-bounds note. Live check in Play: `isle at 775,373 blocks=384`.

Distance from the harbour pier (0, 318): **777 studs** (was 2260). World-plan clearance still
passes: 763 to island-meadow, 762 to island-pines, 860 from the hub. Gate `ok: true`.

It could not go to exactly 950: the archipelago ring is 430-radius islands at 1440 with a 120-stud
clearance, so the only free water between the hub and the ring is the gap between Gateway Meadow
and Whispering Pines. At (775, 373) the boat crossing is about **17 seconds** at skiff speed
(46 studs/s), a little under the 20 you asked for.

## 1. Harbour frame — reads as a pale shape, not yet as a volcano

Lens (10, 40, 300) → `EmberColumn` (775, 218, 373). Readback exact (`cam=(10.0,40.0,300.0)`,
dot 1.000, column on screen at 1277,510). Frame `C1-harbour-1.jpg`: the pier, green shore at the
left, open sea, a far pale coastline, and a small pale shape at the horizon where the island is.

**No dark cone, no ember column, no plume.** The island is in frame but it is washed out: at 777
studs with FogColor near white the fog still takes about 40 percent of the contrast, and the
island is only about four degrees tall at this lens height.

So the distance was one cause and it is now fixed. The remaining cause is contrast and screen
size, and both are look problems, not fog problems: a warmer, nearer-silhouette island or a
higher lens. No fog value was touched.

## 2 to 4 — not done

Hut trim, market shelf, boats driven, sub, respawn-after-destruction, dual 3D cards, live
miners: not touched this pass.
