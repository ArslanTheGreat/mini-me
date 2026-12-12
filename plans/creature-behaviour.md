# Creature behaviour: the plan and the inventory

Pass 140 starts the creature job from `plans/QUEUE-BUILD.md` NOW. This file is the map of it: what the
four kinds are, what already moves them, and what the first code does.

## What is placed

Four kinds, found in `workspace` under `VillageCavern` (counted in Play by `CreatureIdle`):

| kind | how many | where it lives | body |
|---|---|---|---|
| `CaveBat` | 2 | vault workings, near the ceiling | anchored parts, `Body` and `Wing` |
| `GlowMoth` | 2 | timber workings, in the air | anchored parts, `Body` and `Wing` |
| `RockBeetle` | 1 | dark workings, on the floor | anchored parts, `Body` and `Leg` |
| `Mundane_Lion` | 1 | village | R15-style rig with `AnimationConstraint` joints |

The parts are **anchored**, so the model is the thing that moves (`Model:PivotTo`), not a `Humanoid`.

## What already moves them

- `src/server/CreatureShells.luau` gives each creature a `NeckPivot` part and a `HeadTurn` Motor6D, so a
  head turn carries the crest, the eyes and the antennae.
- `src/client/CreatureIdle.luau` breathes, turns the head and sways a wing or a leg on a 0.12 s client
  tick: 14 motions on 7 models. It is client-only, so nothing replicates.
- Before pass 140 that sway wrote a **frozen** `CFrame` per part, so any move of the model would be undone
  on the next tick. Pass 140 changes it to write the sway relative to the model pivot.

## What pass 140 adds: `src/server/CreatureLife.luau`

Server side, one tick of 0.1 s, so the movement replicates to every player.

- **Walk.** Each creature has a home point, taken at start. It walks to a waypoint 35 to 100 per cent of
  its range from home, at its own speed, and picks a new waypoint when it arrives. It faces the way it walks.
- **Flee.** When a player comes inside 12 studs it runs for 3 s to a point its range away from the player,
  then goes home. `HG_Fled` counts the runs.
- **Call.** Every 11 to 16 s it turns to the nearest player and hops once. `HG_Calls` counts the calls.
  **No sound yet:** the place has no uploaded call sound, and a real call needs one id per kind.
- **The lantern cap.** A model named like `Fungus` with a `Cap` part shuts its cap 75 degrees when a player
  is within 9 studs, and opens it again when they walk away.
- `HG_Walk` reports the studs walked, so a proof can read it without watching.

## The first proof to take

In Play, on the server: list the creatures, wait 3 s, and read how far each model moved and what `HG_Walk`
says. Then walk the player to within 12 studs of one and read `HG_Fled`. A walk and a flee are the two
behaviours to prove before the cap and the call.

## Still open

- A call sound per kind (needs an upload).
- The bat and the moth need a ceiling path, not a floor one: the walk keeps their height, so they glide at
  their spawn height.
- The lion has joints, so its walk should be a leg animation, not a `PivotTo` slide.
- The cap models must be named consistently before the cap rule can find them.
