# The portal rift: one rule, three colours, ten parts a door

The travel doors are built by `src/server/TravelDoors.luau` at start: two doors in each of the three
places, each in its own frame. The rift is the surface inside that frame. This file fixes its numbers so a
later pass cannot quietly change them.

## The rule

| item | value | why |
|---|---|---|
| colour | the **place the door leads to**: gold `255,196,96` Wellmouth, green-teal `64,214,176` Hollow Lanterns, blue-violet `126,112,255` Lost Meridian | a door is read from across the plaza, and the colour says where it goes |
| turn | 18 degrees a second, **two blades** at the rim, 180 degrees apart | the surface reads as moving. No spiral: the pass-134 three cross-pieces read as a swirl and are set aside, hidden, not deleted |
| brightness | one **step** at **12 studs**: rim `1.2` to `3.0`, floor light `0.6` to `1.8` | a step is visible and costs nothing; a slide would need a write every frame |
| floor light | a `PointLight` on the sill, the rift's own colour, range 20, plus a faint `Spill` disc 4.5 studs in front | the light lands on the floor where a player walks up |
| parts | **10 visible a door**: sill, two posts, lintel, rift, two blades, spill, sign, gem | a phone must not lose frames for a glow |

Nothing is created after the build. One `Heartbeat` turns the blade model once a door (one `PivotTo`); the
brightness and the hum are read four times a second.

## Measured in Play, BETA, 13 Dec 2026

- Both doors in Wellmouth: **10 visible parts**, 2 blades, no `RiftSwirl` left visible.
- `Door_HollowLanterns` turned **36.0 degrees in 2.01 s** (18 a second), 2 blades.
- The whole portal loop used **0.0043 s over 126 ticks**: **0.034 ms a tick** for both doors. That is the
  cost on the frame.
- Brightness step, read on the server: at 70 studs away rim **1.20**, floor **0.60**; with the player
  **7.9 studs** from the door rim **3.00**, floor **1.80**. Colours read `64,214,176` and `126,112,255`.
- The gold rift is on every door back to Wellmouth, in the two map places. BETA is Wellmouth, so its two
  arches show the other two colours.
