# The parkour set (pass 163)

Step 6 of the owner's order, brought forward because it needs no place and no bridge. **The rules, not the art.**
Every move has its own switch. The poses come later from the same IK path the swing uses.

Module: `src/shared/Parkour.luau`. Tests: `scripts/test/test_parkour.py`.

## The one call

```lua
local Parkour = require(game:GetService("ReplicatedStorage").Shared.Parkour)
local state = Parkour.new()                       -- once per character
local plan = Parkour.step(state, input, dt)       -- every frame
Parkour.clear(state)                              -- on death, respawn or leave
```

`Parkour.step` answers one question: what is the character allowed to do now, and what does the move do to the speed
and the direction. It returns plain numbers and writes nothing else:

| plan field | meaning |
| --- | --- |
| `mode` | `ground`, `air`, `slide`, `roll`, `vault`, `dash`, `wallrun`, or `off` |
| `speed` | the speed to move at, always **18 .. 60** |
| `dir` | unit direction `{x, z}`; the last one is kept when the stick is centred |
| `lift` | upward speed to add this frame (slide jump, wall jump) |
| `height` | how far to crouch or lift the body (`0`, `2.0` slide, `4.0` vault) |
| `jump` / `allowedJump` | a jump starts this frame / a jump may start at all |
| `ended` | the move that ended this frame, or `nil` |

The caller applies it to the humanoid and the animation. The module never touches a limb, a joint, a part or a camera.

## The config, every number

| move | number | value |
| --- | --- | --- |
| base | walk | **18** |
| base | sprint | **26** |
| base | lowest a plan may go | **18** (every plan is clamped to 18 .. 60) |
| base | highest a plan may go | **60** (the dash) |
| slide | on | **true** |
| slide | starts at or above | **24** speed, sprinting, grounded |
| slide | speed | **30** |
| slide | decay | **12** studs/s |
| slide | time | **0.85** s |
| slide | floor | **20** (never decays below it) |
| slide | height | **2.0** studs down |
| slide | cooldown after it ends | **0.35** s |
| slide jump | on | **true** |
| slide jump | lift | **34** studs/s, out of a slide only; no second press |
| roll | on | **true** |
| roll | speed | **26** (momentum kept, never lost) |
| roll | time | **0.55** s |
| roll | cooldown | **0.9** s |
| roll | on landing above | **40** fall speed |
| roll | from a press at or above | **20** speed, or a direction press out of a slide |
| vault | on | **true** |
| vault | obstacle top no higher than | **4.0** studs |
| vault | obstacle within | **5.0** studs |
| vault | free space above the top | **4.5** studs |
| vault | speed | **24** |
| vault | time | **0.45** s |
| vault | cooldown | **0.6** s |
| vault | starts at or above | **16** speed |
| dash | on | **true** |
| dash | speed | **60** |
| dash | time | **0.18** s |
| dash | cooldown | **1.2** s |
| dash | uses | **2**, refilled on landing |
| boost | on | **true** |
| boost | top speed | **36** |
| boost | drain | **0.4** per second (a full tank lasts 2.5 s) |
| boost | refill | **0.2** per second (5 s from empty) |
| boost | restart line | **0.25** (cannot restart until it refills past it) |
| wall run | on | **true** |
| wall run | minimum speed | **22** |
| wall run | time | **1.1** s |
| wall run | stick | **0.9** (how hard the character is held to the wall) |
| wall run | push away | **8** on release |
| wall run | cooldown | **0.5** s |

## The rules, in the order the module checks them

1. **Every flag off does nothing.** `step` returns `mode = "off"` and the base speed, and touches no timer, cooldown,
   energy or height. Tested first, because the owner will ship with some moves off.
2. Cooldowns and timers tick. A landing refills the dash uses and can start a roll above the fall speed.
3. Boost drains while held; at zero it ends, and it cannot start again below the restart line.
4. A move in progress either runs to its end or ends early on its own condition: slide ends on time, on the floor or
   on leaving the ground; roll, vault, dash on their time; wall run on time, on jump or when the wall goes.
5. Only then may a move start, in this priority: **vault, dash, slide, roll, wall run**. A move in progress blocks
   the rest, so no two moves own the speed at once.
6. Boost and the move both apply, the speed is clamped to **18 .. 60**, and the plan goes out.

Nothing can be left behind: `Parkour.clear` wipes the mode, the timers, the height and the boost. Every mode ends by
itself at its time, so the 600 frame random test cannot find a stuck state.

## What I would ship

| move | ship | why |
| --- | --- | --- |
| slide | **on** | it only changes speed and height, and the crouch is one number; it is the base every other ground move reads from |
| slide jump | **on** | it is one lift out of the slide, with no pose of its own, so it cannot look wrong on its own |
| dash | **on** | a burst and a cooldown, no pose needed for a first feel test; two uses refilled on landing are easy to tune |
| roll | **off** | a roll without a rolling pose is a slide on the spot; it needs the IK pose before a player sees it |
| vault | **on** | it is a check and a rise over a low obstacle; it reads even before the pose lands, and the check is conservative (4.0 high, 5.0 away, 4.5 clear) |
| boost | **off** | it holds a speed above sprint for 2.5 s; without a HUD bar or a sound a player cannot tell why they are fast |
| wall run | **off** | it needs a wall normal from the place and a camera tilt to read; untuned, it looks like a fall that stopped |

## Not done

Not wired into a client, never run in the engine, no pose, no picture. The Luau was not executed: the tests read every
number out of the module's `CFG` and mirror `Parkour.step` in Python, as `MovePose` and `FootIK` do. So the rules are
tested; the Luau translation of them is not.
