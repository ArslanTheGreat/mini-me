# Plan: clip to rig

The owner has a pile of gameplay clips. This is the order we build from them, so no chat has to guess
what comes next. Each step names where it comes from and what closes it.

**One rule over the whole plan:** a clip gives timing and pose order, not joint angles. Angles come from
our rig and from the owner's eyes. `docs/CLIP-POSES.md` is the tool that reads a clip into numbers.

| step | what it is | source | closed when |
| --- | --- | --- | --- |
| **P0** | **Playback path.** A second joint chain plays a move while locomotion keeps the body. A swing does not overwrite the walk, and the walk does not drag the arm. | none: engine work that every clip below needs | a move plays over a run with no joint fighting, in Play |
| **P1** | **Locomotion** from the 8-direction and sprint clips: 8 directions, a lean into the turn, ease in and out of every change. Walk stays **18** studs a second and sprint stays **26**. | the owner's 8-direction walk clip and the sprint clip | 8 directions read at 18 and 26, with no foot slide |
| **P2** | **Foot IK on stairs.** A foot lands on the step it is over, not through it. | the stair clips | both feet on their own step through a full flight |
| **P3** | **Pickaxe swing** from the seraph showcase: windup, strike, follow. **33 frames at 30 fps = 1.10 s**, contact at **frame 12 = 0.4000 s** (retimed on pass 166), as locked. | the seraph pickaxe clip, measured with `scripts/clip_poses.py --segment` | the swing in our rig matches the clip's timing and contact |
| **P4** | **Hit juice:** node flash, sparks, dust, damage numbers, rare ore banner. | the hit and seam-breaking clips | every hit shows flash, sparks, dust and a number; a rare ore adds the banner |
| **P5** | **Parkour set**, behind toggles: slide, slide jump, roll, vault, dash, boost, wall run. | the parkour clips | each move plays alone, behind its own toggle |
| **P6** | **Landing tiers and health flash:** a soft landing, a hard landing, a fall that hurts. | the fall and landing clips | each tier reads, and the health flash matches the tier |
| **P7** | **Tier ladder** from the guide clip, **as data only**: no rig change, no animation. | the guide clip | the tiers are a table the game reads |

## Sources, plainly

- **P1 and P5 are the owner's movement clips**: the 8-direction walk, the sprint, and the parkour set.
- **P3 is the seraph pickaxe showcase**, 22.7 s, a phone screen recording. It has cuts and burned-in
  text, so it is measured in segments: the swing at about **14.0 to 15.2 s** and again at about
  **19.6 to 20.4 s**. The tool reports the cuts as cuts (13.73 s and 19.13 s are cuts, not swings) and
  never as a contact.
- **P4, P6 and P7 come from the hit, fall and guide clips.**
- **Two of the owner's clips are not Roblox at all.** They are footage of another game, with another
  rig and another animation system, so they give us nothing: no timing we can copy, no pose order, no
  angles. They are not on this list and nobody should build from them. If one of them looks useful, the
  owner says so and we look again.

## Why the order is this order

P0 first because every move below needs a second chain to play on. P1 and P2 before the swing, because a
swing played on a body that cannot walk or stand on a step reads as a glitch, not a move. P3 is the move
the owner asked for first and the only one with a locked timing (frame 12 at 0.4000 s). P4 makes it feel
like a hit. P5 and P6 are additions behind toggles, so they cannot break the base. P7 is data, so it waits
until the moves are right.

## What every step must carry

- **Timing with frames**, from `scripts/clip_poses.py`, not from memory: seconds, the contact frame, the
  two turnarounds.
- **A named test** that fails if the timing drifts. The locked contact at frame 12 of 33 is the first one.
- **The owner's eyes** on the move, in Play. No report closes a step.

## What this plan does not promise

- It does not promise that a clip gives us joint angles. It does not.
- It does not promise a date. Each step is one pass with its own test.
- It does not promise the two non-Roblox clips can be used later.
