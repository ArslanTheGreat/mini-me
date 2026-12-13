# The Blender knowledge, on one page

The owner asked for **our combined Blender knowledge** on both builds. It was spread over the documents
in the table below, and no chat read them all. This page is the join, not a copy: each section gives the
rule, the number, and the document that owns the detail. Read the owner document before you change a
number; this page says where it lives and which number wins.

**How to keep it honest.** A rule here is only here because a document holds it. If two documents
disagree, the section "Where the documents disagree" says which wins and why. If nothing holds a rule,
the page does not invent one. `scripts/test/test_blender_knowledge.py` fails when a `docs/` page whose
name or title says Blender is not named on this page.

## The documents this page joins

| document | what it owns |
| --- | --- |
| `docs/blender-standard.md` | the build standard: budget, blockout, bevels, UVs, bake, LODs, export, review |
| `docs/blender-cookbook.md` | the measured fast route for 22 modelling operations |
| `docs/BLENDER-ANIMATIONS.md` | the rig, the pose tables, the `.rbxmx` export, the checker, the render check |
| `docs/BLENDER-AND-TRENDS.md` | the technique research: R15 rig, plugin vs FBX, the walk grid, the idle loop |
| `docs/CLIP-POSES.md` | what a clip can give: timing and pose order, never joint angles |
| `docs/MOVE-CLIPS.md` | the p172 clips, the still limit, the grip reading |
| `docs/MOVE-POSE.md` | the eight directions, the lean, the ease, the sprint beat |
| `docs/SWING-RETIME.md` | the retime of pass 166, why it was taken out, the tier gap |
| `docs/FOOT-IK.md` | foot planting on stairs |
| `docs/LANDING.md` | landing tiers, fall damage, the health flash |
| `docs/PARKOUR.md` | slide, roll, vault, dash, boost, wall run |
| `docs/PICKAXE-SWING-BLOCKER.md` | why a key table cannot pose this rig, and what route C proved |

## 1. The triangle budget and the blockout order

**Rule:** state the triangle budget before you model. A budget written after the mesh is a description,
not a budget. Build the silhouette from primitives first, look at it from 10 m, and only then add plates,
rivets and wear.
**Number:** a pickaxe under **8,000** triangles; the tideferry under **20,000**; the forge under
**30,000**. Each LOD is **half**, then **a quarter**, of that.
**Owner:** `docs/blender-standard.md`, rules 1 and 2.

The cookbook's 10,804-face mesh is a benchmark for timing, not a budget for an asset
(`docs/blender-cookbook.md`).

## 2. Edge loops, thickness, bevels and weighted normals

**Rule:** one extra ring where a shape bends. Give anything sharp real thickness. Bevel every hard
corner, then put a Weighted Normal modifier last so the flat faces stay flat. Apply the same weighted
normals after a decimate, so the bevel still reads.
**Number:** **1 to 2 cm** bevel on a pickaxe, **3 cm** on the forge. The cookbook bevels the edges whose
face angle is over **30°**. Real thickness means `SOLIDIFY` or an extrusion; no zero-thickness shells.
**Owner:** `docs/blender-standard.md` rules 3-5 and 9; `docs/blender-cookbook.md` (bevel with weighted
normals, loop cut, extrude along normals, solidify).

Use the measured fast route: one `bmesh.ops` call over the whole mesh, not one operator call per element.
A loop cut done as an operator cost **5.670 s** against **0.003 s** the BMesh way on the 10k mesh.

## 3. UVs, opaque only, bake and LODs

**Rule:** UVs inside **0-1**, no overlaps, **16 px padding at 1024**. Smart UV Project for plates; box or
cylinder projection for a barrel, a post or a rope. **Opaque textures only**: no alpha on a Roblox
surface asset, because the engine sorts transparent surfaces badly and the prop draws twice. Bake normal
and AO high-to-low; the low mesh carries the maps.
**Number:** base colour, roughness and normal at **1024**, at **2048** for a hero asset, packed into the
GLB. LODs at about **50%** and **25%**, each decimated from the full mesh, never from the previous LOD.
**Owner:** `docs/blender-standard.md` rules 6-9.

## 4. The export settings for Roblox

**Rule, models:** apply the transforms, put the origin at ground level, one mesh per asset, one GLB,
textures packed, tangents on, vertex colours on, **Y-up**. Nothing is uploaded and nothing is published
without the operator; the pipeline stops at the GLB.
**Rule, animations:** write the pose table to a `KeyframeSequence` `.rbxmx` with
`tools/pose_to_rbxmx.py`, then read it back with `tools/check_rbxmx.py` before it leaves. Priority
**Action** by default (`Action2` and the rest of the Roblox list work); `Loop` off, because a swing plays
once. Two ways to reach the place: upload the asset with the Open Cloud key (a person's step), or drop the
`KeyframeSequence` in and let an `Animator` load it.
**Number:** the GLB carries the maps; the `.rbxmx` holds one `Keyframe` per key at `Time = frame / fps`.
**Owner:** `docs/blender-standard.md` rules 10-11; `docs/BLENDER-ANIMATIONS.md` (export and the two ways
to reach the game).

These are two export paths for two asset kinds, not two rules for one file. For animation the research
says do **not** use FBX: use the Blender Animations plugin, pinned on both sides, because the FBX route
loses clips and a custom rig is the case the plugin handles
(`docs/BLENDER-AND-TRENDS.md` sections 1.1-1.2).

## 5. Render at every stage, the 10 m and arm's-length test

**Rule:** render **front, side, back, three-quarter and one close-up** after the blockout, after the
detail, after the bake and after the LODs. Name the three weakest things, fix them, look again, and write
the three in the capture notes even when they are small. Judge the silhouette from **10 m** and the
detail at **arm's length**.
**Number:** for an animation check, Cycles on the CPU at **8 samples**, **640 x 640**, about **5 s** a
frame. Put the render beside the owner's frame at the same moment and look at the hands, the feet and
which way the chest faces. Change a table, not the render.
**Owner:** `docs/blender-standard.md` rules 12-14; `docs/BLENDER-ANIMATIONS.md` (render a check frame).

## 6. Animation frame counts, the contact frame, pose tables and the `.rbxmx` checker

**Rule:** one number, one place. `PickaxeClip` owns the frame count, the contact frame and the fps; the
pose table and the exporter follow it, and the exporter refuses a table that disagrees. A pose table is
`part -> (rx, ry, rz)` in degrees, an **XYZ euler**: X first, then Y, then Z (the matrix `Rz * Ry * Rx`).
A part the table leaves out is written at zero.
**Number:** the swing is **20 frames at 30 fps = 0.667 s**, contact on **frame 7 (0.2333 s)**, keys on
**0 / 4 / 7 / 12 / 20**. Phases: wind-up 4, strike 3, follow 5, recover 8. The checker refuses a wrong
root, loop or priority, an off-grid key time, two keys at one time, a key past the last frame, a missing
table key, a pose that is not an R15 part, a missing part, an angle more than **0.01°** off the table, and
a contact key not on frame 7. It prints every fault and exits 1.
**Owner:** `docs/BLENDER-ANIMATIONS.md` (the table, export, check); `docs/SWING-RETIME.md` (the live
numbers and the files that read them).

## 7. What a clip can and cannot give us

**Rule:** a clip gives the **timing** and the **pose order**. It does not give the joint angles or the
depth. A cut is not a swing. Burned-in text is not a limb. Measure one move at a time, and a person
confirms every suggested label.
**Number:** a frame where **55% or more** of the picture changes is a cut. The motion is read in the
middle **60% of the height** and **80% of the width** by default. The labels are suggestions; a still clip
or a still segment prints `no motion found` and exits 3.
**Owner:** `docs/CLIP-POSES.md`.

**The still limit for our own clips:** one still costs about **1.35 s** through the bridge, so the fastest
honest clip is **0.74 stills a second**. A 0.667 s swing falls between two stills; do not slow a clip down
to look smooth (`docs/MOVE-CLIPS.md`).

## 8. The movement pose angles

**Rule:** one pose per frame from `Shared/MovePose`; the class holds the numbers and plays no clip. Yaw is
where the body ends up, positive to the character's left. Lean is positive tipping forward, bank positive
rolling left, waist positive turning the chest left. Ease every angle; never snap.
**Number:** yaw **0 / 45 / 90 / 135 / 180 / -135 / -90 / -45**. Bank at most **8°**, waist at most
**10°**, stride kept **1.00 / 0.95 / 0.85 / 0.80 / 0.75**. Shoulder Z **0** in every direction. Lean
**0° at the walk (the code) and 8° at sprint 26**. Ease to 90% in **0.18 s** (facing), **0.14 s** (speed),
**0.10 s** (each angle), **0.20 s** (sprint amount). The sprint beat is **+3°** in and **-2°** out over
**0.25 s**. Walk **18**, sprint **26** studs/s.
**Owner:** `docs/MOVE-POSE.md`; the target table is `plans/CLIP-SPEC-v2.md` section 1, and
`scripts/test/test_clip_spec.py` pins the eight directions and the swing keys to it.

The spec's own newest note says a 25 fps study supersedes the **walk's** elbow column (**10-20°**, not
78-84) and its shoulder column (**±18° walk / ±32° run**); the build tables in
`plans/MOVEMENT-VFX-BUILD.md` carry those and are the build truth. The spec keeps its rows as the earlier
read.

The body cannot be tilted by script on this rig. The `AnimationConstraint` joints refuse the write, and
`IKControl` on the torso moved the head **0.019** studs. The lean needs an uploaded animation
(`docs/MOVE-POSE.md`, "What cannot move this rig").

## 9. The swing retime and why it was taken out

**Rule:** the owner's spec wins. The tier shortens the **gap** between swings, never the clip.
**Number:** pass 166 stretched the swing to a longer clip, with the contact moved later; the record of
those numbers is `docs/SWING-RETIME.md`, and it is the only page allowed to quote them. The owner
repeated **20 frames, contact 7**, so the retime came out in pass 167. Live: **0.667 s on every rung**. The gap runs from **0.900 s** (Wood, speed 1.00) to **0.703 s**
(Uranium, 1.28), floored at **0.70 s**, past the clip's own 0.667 s.
**Owner:** `docs/SWING-RETIME.md`.

A key table still cannot pose the arm on this rig: a script write moved the hand **0.02** studs, and a
`KeyframeSequence` built from our keys loads **0.000 s**. Do not call the swing fixed until a real track
plays those keys (`docs/PICKAXE-SWING-BLOCKER.md`).

## 10. Foot IK on stairs

**Rule:** one `IKControl` of type `Transform` per leg chain, one invisible anchored target per control.
Move only the target's height, so the foot keeps the animation's sideways place. The hips never move: do
not touch `HipHeight`, the root or the character's height.
**Number:** ray **6.0** studs; tolerance **0.05** (inside it, nothing is written); step up **1.20**; step
down **0.80**; sole fallback **0.15** (the real sole is `foot.Size.Y * 0.5`); fade **0.12 s**. The mine
mouth's two rises are **1.00** and **1.14**, and 1.14 clears the 1.20 by 0.06.
**Owner:** `docs/FOOT-IK.md`.

## 11. Landing tiers and fall damage

**Rule:** classify by the speed down, and make one module own the tier, the damage and the flash. One red
pulse per drop in health, on the health bar's colour, and nothing on a heal or at full health. The death
counter is a field on the saved profile, not a second store.
**Number:** small under **50** (settle 0.12 s); medium **50-86** (0.28 s, crouch 1.2, 1 puff); heavy
**87 and over** (0.55 s, crouch 3.0, 2 puffs, camera dip 0.9). Damage starts at **87**: **5** at the line,
**0.5** per stud per second above it, capped at **60**, reached at **207** studs/s (about a 109 stud
fall). Flash **0.45 s**, weakest **0.35**, strength the drop over 40, colour **255, 60, 54**. Respawn after
**4.0 s**. One fall cannot kill a player at full health.
**Owner:** `docs/LANDING.md`.

## 12. The parkour set

**Rule:** every move has its own switch, and all switches off does nothing at all. A move in progress
blocks the rest, so no two moves own the speed at once. The module returns a plan and touches no limb, no
joint, no part and no camera.
**Number:** base walk **18**, sprint **26**, clamp **18-60**. Slide starts at **24** while sprinting,
speed **30**, decay **12**/s, **0.85 s**, floor **20**, cooldown **0.35 s**; slide jump lift **34**. Roll
**26**, **0.55 s**, cooldown **0.9 s**, starts on landing above **40** or a press at **20**. Vault: top no
higher than **4.0**, within **5.0**, **4.5** clear above, speed **24**, **0.45 s**, cooldown **0.6 s**,
starts at **16**. Dash **60**, **0.18 s**, cooldown **1.2 s**, **2** uses refilled on landing. Boost top
**36**, drain **0.4**/s, refill **0.2**/s, restart line **0.25**. Wall run at **22** or more, **1.1 s**,
stick **0.9**, push **8**, cooldown **0.5 s**. Start order: **vault, dash, slide, roll, wall run**.
**Owner:** `docs/PARKOUR.md`.

Ship order from that page: slide, slide jump, dash and vault **on**; roll, boost and wall run **off**
until their pose, HUD or camera tilt exists.

## Where the documents disagree, and who wins

1. **The read distance: 10 m or 15 m.** `docs/blender-standard.md` judges the silhouette at **10 m**.
   `docs/BLENDER-AND-TRENDS.md` section 1.3 takes a walk that "reads at 15 m" from a video. **The standard
   wins**, 10 m: it is our own review rule and the distance a player stands in the mine and the town. The
   15 m is a research claim about someone else's clip, not a bar for our captures.
2. **The swing length.** `docs/CLIP-POSES.md` says a swing copied from a clip should be that clip's length,
   and the owner's seraph swing is **1.0-1.2 s** (25-37 frames). `docs/SWING-RETIME.md` and
   `plans/CLIP-SPEC-v2.md` hold **20 frames, 0.667 s, contact 7**. **The owner's spec wins**: he repeated
   the number after the retime was tried and taken out in pass 167. `CLIP-POSES` says the numbers
   are his call.
3. **The arms in a strafe: open or closed.** `docs/MOVE-POSE.md` still prints **4-12°** of arm open. The
   new table in `plans/CLIP-SPEC-v2.md` section 1 reads the shoulder's Z as **0 in every direction**, and
   the code now holds 0. **The new spec wins**: the open was read as the fold, and the clip's strafe does
   not open the arms. `MOVE-POSE` stays the record of what was built.
4. **The walk lean: 3° or 0°.** `plans/CLIP-SPEC-v2.md` section 1 asks for one lean number, **3° at the
   walk**, and drops the per-direction lean. `docs/MOVE-POSE.md` and the code hold **0° at the walk** plus
   a per-direction lean of 4° forward. **The spec wins as the target, but it is not built.** The pose test
   still pins 0, so a change has to be a visible edit, not a quiet drift.
5. **The stair step: 1.20 or 0.55.** `docs/FOOT-IK.md` steps a foot up **1.20** studs. The new spec reads
   the clip's tread at about **0.55** and says the build is more than twice as generous. **No one wins
   yet:** the spec itself defers the change until the owed 60 fps strip measures the sole height, so
   `FOOT-IK`'s 1.20 stays live.

## Where the new spec may break a rule

- **The walk lean of 3° breaks "each direction has its own lean".** `docs/MOVE-POSE.md` gives the four
  torso angles per direction and its test pins them. A single lean number is a different model.
- **A 16° sprint lean breaks the fold lesson.** The spec's 16° is the clip's own maximum at a sprint
  start; it asks the build to take **8**. Building 16 would repeat the **20°** fold the owner called "a
  fall", and this rig cannot tilt the body by script at all (`docs/MOVE-POSE.md`).
- **An uploaded lean animation breaks "no new assets".** `docs/MOVE-POSE.md` says the module needs no
  clip, no id and no upload; the only route left for the lean is exactly an uploaded animation.
- **A 20-frame stride replaces the stock walk.** `docs/MOVE-POSE.md` keeps `LocomotionSet`'s idle, walk,
  run, jump and fall as they are; the spec's 20-row walk table is a new clip, not a pose added to the
  stock one.
- **The 0.55 stair tread breaks the 1.14 rise.** `docs/FOOT-IK.md` sizes the step-up at 1.20 so the mine
  mouth's 1.14 rise clears. A 0.55 step-up cannot climb that stair. The spec defers it, and the strip is
  owed.
- **The 0.667 s swing breaks "a copied swing is clip length".** It does, on purpose, and the owner's word
  wins (`docs/CLIP-POSES.md`, `docs/SWING-RETIME.md`).

## The one-line summary

Budget first, block out, bevel and thicken, opaque baked maps, one GLB Y-up, and render every stage at
10 m. For motion: one number in one place, 20 frames and contact 7, the tier shortens the gap, and a clip
gives the order, not the angles.
