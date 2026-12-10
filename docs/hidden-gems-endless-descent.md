# The Endless Descent

A deep mine shaft in the quarry courtyard. It is the first slice of the underground
world: the hole the player can see from the rim, eight floors of cut stone below it,
and a plan that keeps producing floors past the authored set.

## Shape

- **Mouth**: a round hole at `(20, 0, -15)` in the quarry courtyard, 17 studs across.
  It sits clear of the six quarry veins, the shop pad and the expedition gates. A stone
  collar, a timber headframe with a winch, two lanterns and a lit approach plate mark
  it. The plate prompt sends a player to floor 1.
- **Floors**: each floor is a ring room around the same open shaft. The floor ring
  leaves a 4.6-stud hole in the middle; a player who walks off the lip falls to the next
  floor. Every floor also has a `DEEPER` lift pad and a `SURFACE` return pad.
- **Depth**: floor 1 is at y = -150; each floor is 118 studs lower. Floor 8 is at
  y = -976. The floor radius tapers from 30 to 20 studs, so the shaft narrows as it
  goes down.
- **End**: floor 8 has a sealed plug and a `SEALED` sign. Its `DEEPER` lift says the
  next cut is still being made. The hole is visibly endless, but a player cannot fall
  out of the world.
- **Seams**: three per floor, 24 in total, placed on the walkable ring by
  `DescentPlan`, at least 8 studs clear of the landing and lift pads. They go through
  `make_deposit`, so HP bars, mining authority and payouts are the same code path as the
  surface. Depth chooses the rarity tier: floor 1–3 `ember`, floor 4–6 `grotto`, floor
  7–8 `core`. The seams use the `meridian` territory id, so the cards they drop join the
  Lost Meridian Atlas roster until the descent gets its own collection.

- **Open shaft**: the tube from floor n ends exactly at the top of floor n+1 and its inner
  face sits outside the 5.5-stud hole, so no floor is sealed by a rock collar.
- **Dry shaft**: the Abyss water column fills y=-2 to y=-1080 under the map. The build
  carves each room and the shaft with Terrain air fills after the water exists, so a
  player stands on the stone instead of swimming through the floors.

## Why the plan is separate

`src/shared/DescentPlan.luau` is pure Luau. The server module turns its numbers into
parts; the headless spec runs in CI without Studio. The plan generates a valid floor for
any index, so cutting more floors means building more of them, not redesigning the data:

```lua
local floor = DescentPlan.floor_for_index(9) -- name, y, radius, accent, 3 seam spots
```

## Scope of this slice

Built: the hole, the mouth dressing, eight floors, the fall, the lifts, the seams, the
sealed end.

Not built yet: per-floor hazard gimmicks, a boss floor, ore tiers that only appear
below a set depth, a client-side darkness/fog curve, and floors past eight. Floor 8 is
the writing on the wall for those.

## Checks

- `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test`
  runs the strict analyzer and `tests/DescentPlan.spec.luau`.
- `scripts/roblox/diagnose.luau` expects 96 veins after boot (72 surface + 24 descent),
  eight floors, a depth at or below y = -900 and 24 descent seams.
