# MOVEMENT-CLOSE-READ — what the owner's clips show, and what passes ran 179-180

This page is the close read the movement work is measured against. It started as the owner's own read of his clips,
and the numbers are now joined by what a Play read in Studio showed. **Nothing here is guessed.** Where a number is
still missing, the cell says which frame or which read will fill it.

## 1. The numbers the clips ask for

| measure | target | where it comes from |
| --- | --- | --- |
| run lean | **8-10°** off vertical | owner's close read |
| sprint lean | **30-35°**, only through the acceleration at 26 studs/s | owner's close read |
| knees | lift **50-60°** | owner's close read |
| stride | about **1.4 figure heights** | owner's close read |
| hip bounce | **0.15-0.2 studs** | owner's close read |
| elbows | near **90°** | owner's close read |
| shoulder swing | **32°**, locked to the leg line | owner's close read |
| field of view | **70 → 78**, over 0.4 s, sprint only | owner's close read |
| sprint gear starts | **25.5 studs/s** | `MovePose.SPRINT_GEAR` |
| sprint gear ease | **0.45 s** | `MovePose.EASE.sprint` |
| idle | relaxed, arms down | owner, play pass 173 |

## 2. What pass 179 and 180 measured

**Pass 179 (the foreign clip).** Asset `14366558676` was `Animation1`, the first object inside `Animate.mood` on the
NPC rigs (`Workspace.Mundane_Lion`, `DeepWellGirls.*`, `TownFolk.*`) — 12 copies, built by
`ServerScriptService.BetaServer.People` (line 282). The player's character carried the same `Animate` script, so its
mood track played over our run at weight 1.00. `MovePoseRunner.attach` now destroys the character's `Animate` and
stops every live track. **Read back: no `Animate`, and that asset id plays nowhere.**

**Pass 180 (the speed chain, the two gears).**

- The lean was read off an eased belief that the runner kept for itself. It lagged, and a rebuilt runner restarted
  it at zero: a body held at 26 studs read 22 in the pose, so the sprint gear never opened. The lean now reads the
  **true speed measured from the ground the body covered**, and the eased value is only kept as a report number.
- The forward rows of `MovePose.ANGLES` added a fixed 4° pitch on top of the speed lean, so a run read 13° and a
  sprint 35°. They are **0** now; the speed lean is the whole lean.
- The clip mixer took a state change every frame, which left two and three tracks at weight 1.00 together. The state
  is now played once, when it changes, a losing track goes to weight 0 in the same frame, and a reload can no longer
  drop a track mid-stride.

**What the read showed, sprint held (WalkSpeed 26):**

| read | true speed | sprint amount | lean | hip X | neck X | fov | tracks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| best | **28.5** | 0.38 | **32.0** | 32.0 | **-32.0** | 73.0 | 1: `HG_run 507767714` w1.00 |
| next | 9.7 | 0.25 | 0.0 | 0 | 0 | 72.1 | 1: `HG_walk` w1.00 |
| next | 6.1 | 0.06 | 0.0 | 0 | 0 | 70.8 | 1: `HG_walk` w1.00 |

So the chain is right when the speed is real: 32° at the hip, the neck at exactly -32° (head level), fov moving up.
**The open fault is the speed itself.** The body does not hold any speed: reads across 8 s were 28.5, 22.8, 19.1,
18.1, 17.3, 9.7, 7.5, 6.1 with WalkSpeed held at 26 and `Humanoid:Move` re-issued every 20 ms. Nothing in our code
caps it. The stills confirm it: at a read where our own lean was 0.0 the body was **still tipped forward with the
legs folded under it**, so the remaining fold is not the lean code.

## 3. What is open

1. **The speed does not hold.** Find what perturbs the walk speed or the body's motion (game movement code, a
   stamina or state system, or the character model), and prove 26 held for 8 s.
2. **The character is an NPC rig.** The player's character is named `Mundane_Lion` and carries the lion body, not the
   blocky player rig. Its proportions and its joints are the ones every pose number above is being applied to. This
   is the first suspect for the fold that remains at lean 0.
3. Knee lift, stride, hip bounce, elbow angle and shoulder swing are **not measured yet**. They need the strip table
   in `plans/RUN-CYCLE.md`.
