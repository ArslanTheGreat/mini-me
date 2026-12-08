# Cinder Descent and the v53 systems

This page is the operator summary for build 53. The machine-readable numbers live in
`src/shared/Deepworks.luau`, `Cards.luau`, `ToolCatalog.luau` and `Vehicles.luau`; the authored
geometry lives in `assets/specs/`.

## Shape of the pass

The existing three Atlas territories and their twelve gems stay intact. The Cinder Descent is a
fourth **landmark expedition**, not a fourth Atlas roster. That choice keeps every old save,
collection count and gate working while giving the endgame a new place to go.

Three separated chambers:

| Tier | Y | Radius | Read | Seams / anchors |
| --- | --- | --- | --- | --- |
| Ember Shelf | −40 | 72 | warm basalt, crystal bluffs | 6 / 2 |
| Glasswater Grotto | −300 | 64 | teal bioluminescence | 6 / 2 |
| Molten Abyssal Core | −800 | 72 | black basalt, magma, geode | 6 / 2 |

Lifts are explicit server-owned pads, not a single fall. The surface gate is a sixth expedition
gate and requires pickaxe **Lv 8**. `watch_falls` has a per-tier floor, so being at Y −800 does
not trip the old surface fall check.

## Cards

The twelve gems become cards with levels **1–100** and fusion 0–5; a rank-5 card presents as
**Transcendent**. A three-card party gives 100% of the leader's stats and active, and 50% of each
support's stats and passive; every equipped card also adds a coloured trail follower. The only
client write is a validated `HiddenGemsAction` RemoteEvent:

- `SetDeck` — at most three distinct owned ids, server checks discovery.
- `UpgradeCard` — server recomputes the cost from the owned level.
- `FuseCard` — level 5 minimum and a server-owned cost.
- `UseActive` — only the leader's active, with a server-owned duration and cooldown.

The UI is `src/client/CardDeck.luau`: a 4×3 grid, three party slots, a `ViewportFrame` avatar
with pointer orbit and a holofoil frame. It never creates a world part.

## Tools, vehicles and the body

- `ToolCatalog` owns five pickaxe tiers and six utility tools. `ToolFactory` builds primitives;
  `Boot` owns drill ticks, scanner highlight, charge fuse, grapple impulse, lantern light and
  flare lifetime.
- `Vehicles`/`VehicleBay` own the buggy, hover skiff and drill rig. The server reads the seat's
  throttle/steer, writes chassis velocity and hinge angular velocity, and cleans idle vehicles.
- `HitFeedback.luau` consumes the packed `LastHitEvent` and applies an 18–34 ms local
  camera hold, Juice shake duration/frequency, a material-coloured flash and an impact glyph.
- `CharacterIK.luau` adds R15 foot targets and a 25-stud/75-degree look-at cone; it caps the
  look weight at **0.98** to avoid neck twist.
- `CutsceneController.luau` plays `CinderDescent`, `LavaGolem` and `LegendaryFind`, hides every
  other `ScreenGui` (not only the HUD), offers Space/E only after a first viewing,
  collision-checks the camera and eases the lens home over 0.6 s. `LegendaryFind` is offset to
  the actual gem, not the world origin.
- `ZoneSoundscape.luau` layers local wind, drip and rumble beds by depth. `ToolAnimator.luau`
  gives the scanner, charge, grapple, flare and drill distinct local grip poses.

## Deliberate limits

- No new uploaded assets; every new model is primitives plus the existing CC0 kit.
- No new currency. Deep seams feed the same `award_deposit` gate.
- Client-local depth atmosphere, so two players on different tiers do not fight over Lighting.
  The module creates or changes nothing until a player enters Cinder, and it reuses the
  DayNight Atmosphere rather than stacking a second one.
- No client-authoritative vehicle, deck or reward writes.
- No v53 live publish or viewport playtest was performed in this workspace. The 3D specs and
  the source-level checks are the evidence boundary.
