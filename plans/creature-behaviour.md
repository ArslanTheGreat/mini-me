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

## The walk, measured in Play (server, 12 Dec 2026)

Three seconds after boot, `creatures=7` and six moved:

| kind | moved in 3 s | `HG_Walk` |
|---|---|---|
| `RockBeetle` | 5.20 studs | 5.5 |
| `GlowMoth` (3 of 3) | 2.48, 4.51, 6.37 studs | 8.8 |
| `CaveBat` (2 of 2) | 13.68 studs each | 15.4 |
| `Mundane_Lion` | 0.02 studs | 0, `HG_Fled` 1 |

So the walk is real on the six anchored creatures. The lion is the one that does not move: it is a jointed
rig and `Model:PivotTo` cannot slide it past its joints. Its `HG_Fled` went to 1, so the flee rule fired,
but the body stayed put. That is the first thing to fix in the next pass.

## Still open

- A call sound per kind (needs an upload).
- The bat and the moth need a ceiling path, not a floor one: the walk keeps their height, so they glide at
  their spawn height.
- The lion has joints, so its walk should be a leg animation, not a `PivotTo` slide.
- The cap models must be named consistently before the cap rule can find them.

## Pass 141 - the lion walks, the call, the moth cap

- The lion is an R15 rig of 18 unanchored parts whose joints are `AnimationConstraint`s, `Root` wired
  Part0 = HumanoidRootPart, Part1 = LowerTorso. `Model:PivotTo` cannot move it: a 3 stud write moved 0.60.
  `Humanoid:MoveTo` for 2 s moved 0.02 (state Running, HipHeight 1.998).
- The second cause was our own flee target: the player spawns on the lion, the away vector was zero, and the
  target then became `home`, which is where the lion stood - so `HG_Fled` rose and `HG_Walk` stayed 0. A
  random direction now breaks the tie.
- The fix: `RootDrive`, one explicit Motor6D from HumanoidRootPart to LowerTorso, in place of the animated
  `Root` joint (which is disabled, not deleted); `EvaluateStateMachine = false`; the root anchored; only the
  root written each tick. The other joints stay exactly as they were.
- Measured in Play, 3.0 s: **18.00 studs of path, 3.48 net, 0 of 30 samples still, `HG_Walk` +18.00**.
  Same window, same probe as the others: beetle 6.90, moths 5.25 / 12.58 / 1.33, bats 15.04 each, 7 of 7.
- The call: one `Sound` per creature, `rbxasset://sounds/bass.wav`, `Play()` only when `not IsPlaying`.
  A real roar still needs an uploaded id.
- The moth cap: `MOTH_MAX = 6`, counted at runtime, printed once as
  `lantern moths: 3 of a hard max of 6 (0 hidden)`; a moth over the cap is hidden and not stepped.
- `HG_Goal` (distance to the current target) was added because the first stubborn symptom was a creature that
  believed it had arrived; it is the quickest read when a walk stops.

## Pass 145 - the mind: flee at 8, the area, the seam, the player

The owner's four rules for a creature: flee at **8 studs**, never block a seam, never leave its own area,
one behaviour loop for each kind. One `step()` and one `Heartbeat` drive every kind, so the four rules are
written once.

- **Flee at 8.** `FLEE_RANGE` is 8, down from 12. Measured: the player was set 7.9 studs from a `GlowMoth`
  and `HG_Fled` went **0 to 1**.
- **Its own area.** `inArea(home, point, range)` clamps the **target and the step**, so a body cannot be
  outside its range for a tick. Measured over 2 s: the moth walked **3.89 studs** at speed 4 and sat
  **3.7 studs** from home of a range of 8; the worst body over 3 s was a `CaveBat` at **11.55 of 12**.
- **Never blocks a seam.** Every model with `SeamTier` is a seam; 52 were found. A waypoint within
  **4 studs** of one is refused, and a flee point is checked the same way. Measured: the closest body to a
  seam was **4.2 studs** (`RockBeetle`).
- **The player is never a creature.** Pass 143's bug: `KINDS[model.Name]` matched the player's own
  character (`Mundane_Lion`), and `prepareRig` froze it. `belongsToPlayer()` refuses a player's character in
  both `collect()` and `prepareRig()`, and **`scripts/test/test_creature_mind.py`** fails if either path
  loses that check, if the flee range leaves 8, if the step loses its clamp, or if the seam guard goes.
- `HG_Home`, `HG_Range` and `HG_Area` are on each model, so the area rule can be read from outside.

The names the owner listed (lantern moth, cave crab, sand skitter, geode grub) are not the names in the
place yet: the four kinds that exist are `CaveBat`, `GlowMoth`, `RockBeetle` and `Mundane_Lion`. The loop is
written by kind, so a renamed or new kind needs one row in `KINDS`, nothing else.

## Pass 146 — the owner's four kinds, one loop, and the two guards

The owner names four kinds: **lantern moth, cave crab, sand skitter, geode grub**. They are now the rows of
`KINDS`, and a kind is found by its `Kind` attribute first, then by the model name, so the same loop runs a
model called `GlowMoth` in BETA and one called `HG_Creature_W02_02_moth` on a map.

| owner's kind | row | speed | range | lift | the place's name for it |
|---|---|---|---|---|---|
| lantern moth | `LanternMoth` | 4 | 8 | 2.5 | `GlowMoth` (`Kind` = moth) |
| cave crab | `CaveCrab` | 3 | 7 | 0.7 | `CrystalCrab` (`Kind` = crab) |
| sand skitter | `SandSkitter` | 5 | 9 | 0.0 | no model in BETA yet |
| geode grub | `GeodeGrub` | 2.5 | 6 | 0.6 | `RockBeetle` (`Kind` = beetle) |

The bat is not one of the owner's four and keeps its own row (`CaveBat`, speed 7, range 12, lift 4).

Two guards were added after measurement, not before:

* **The area is kept on the body that results.** The old clamp held the *target* and the *step*, and a bat
  was still measured 34 studs from home with a range of 12 (something else had moved it). After the move the
  body's own pivot is read; if it is outside the range it is set back on the edge, and its waypoint is
  cleared.
* **A seam is never covered.** A step that lands inside the 4 stud clearance is not taken: the body holds
  and picks a new waypoint. The pull-back also walks the body in toward home until it is clear, so a body is
  never parked on a seam.

### Measured in one Play run (pass 146)

```
LanternMoth (GlowMoth):  walk +7.60 studs in 2 s, fled +1 at 3.68 studs, area 8.00 of 8
CaveCrab (CrystalCrab):  walk +5.70 studs in 2 s, fled +1 at 6.55 studs, area 7.00 of 7
SandSkitter (stand-in):  walk +9.50 studs in 2 s, fled +1 at 7.09 studs, area 7.87 of 9
GeodeGrub (RockBeetle):  walk +4.75 studs in 2 s, fled +1 at 6.94 studs, area 6.00 of 6
area over 3 s: worst body over its range by 0.00
seam over 3 s: closest body 3.90 studs, clearance 4
player: HG_Kind = nil, walkSpeed 18 (a player is never a creature)
```

The sand skitter has no model in BETA, so its loop was proved on one clone of the crab named
`SandSkitter_stand_in` with `Kind = "sand skitter"`. The clone is made in Play only and is not saved. The
real sand skitter model is still needed.

## Pass 147 — the step is a choice, not a stop

Pass 146 left a body **3.90 studs** from a seam, 0.10 inside the 4.00 rule, because a refused step simply
held position. Two things were wrong: holding is a stop, and the area pull-back could walk a body across a
seam (2.99 studs measured after a teleport put a body outside its area).

`src/server/SeamWalk.luau` now chooses, in the owner's order:

1. the wanted step,
2. a slide along the seam, one way,
3. a slide along the seam, the other way,
4. a step away, toward home,
5. the clearest of eight directions (the escape), still inside the body's own area,
6. hold, and then `HG_Held` counts the frame.

After everything that can move a body (the walk, the pull back into the area, a call hop) the last word is
`SeamWalk.pullOut`: rings outward from where the body stands, 16 directions a ring, half a stud a ring, and
the nearest clear point wins. A straight line toward home was not enough - with seams on both sides the whole
line can stay inside 4.00 (14 of 96 measured cases).

### Measured in Play, pass 147 (BETA v396)

All seven bodies, the mine's 52 seams, 12 s of samples every 0.1 s:

```
closest body to a seam over 12 s: 4.017 studs; rule 4.00
moves by kind: step 827, slide 3, escape 1; frames held by any one body at the end: 0
```

One body forced to the far side of a seam from its own home (a grub, its nearest seam 3.10 studs from home):

```
closest to the seam over 4 s: 4.041 studs; frames held 24
```

`scripts/test/test_seam_walk.py` runs `SeamWalk` headless: 6,744 single steps over random seam fields and 96
pull-out cases, and it fails on any point under 4.00 or outside the body's area. It also checks the order of
the six choices from the source.
