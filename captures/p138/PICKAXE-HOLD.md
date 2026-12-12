# p138 - the hold: does the pickaxe sit in the hand

Read-only. No edit saved, no publish, no upload to Roblox. The scratch rig was deleted at the end and
`game:GetDescendants()` holds no `P138_` instance any more. Read on 12 Dec 2026, on BETA only
(place `102583151469622`).

## 1. What was built

The five `.glb` files in `projects/hidden-gems/assets/pickaxes/tiers/` (commit `1bbb074`) were read
straight from their own buffers: every triangle of every primitive, welded by position, so the whole
tool is one mesh. Each was turned into one `MeshPart` with `AssetService:CreateEditableMesh` and
`AssetService:CreateMeshPartAsync`, then into a `Tool` whose `Handle` is that one part, with the
grip (the model origin, `0, 0, 0`) as the hold point. **The parts carry no asset id** (`MeshId` is
empty, `MeshContent` is an `EditableMesh` object), which is the proof that nothing was uploaded.

Two things went wrong, and both are part of the answer:

- **The place does not allow the mesh API in Play.** `AssetService:CreateEditableMesh` throws
  *"EditableMesh is not accessible. Go to the Security Tab"*. The rig was therefore built in Edit,
  and in Play the `MeshContent` arrived as `Content{SourceType=None}`, so the part drew as a plain
  block the size of the tool. Only Edit renders the real mesh.
- **A joint pose does not survive in Edit unless the parts are anchored.** With free parts the rig
  fell over when the arm was turned. They are anchored in the stills, so the arms do not sag.

Because of that, the numbers and the stills come from two places, and both are labelled:

- **Play, the real engine hold** - the real R15 player character, a real `Humanoid:EquipTool`, the
  real R15 slash clip `522635514` played on the Animator and frozen at its peak. The clearances
  were computed from the true GLB vertex list mapped through the real `Handle.CFrame`, not from the
  block that was drawn. **These are the numbers to trust.**
- **Edit, the real mesh** - a real R15 model (`Players:CreateHumanoidModelFromUserId`), the real
  `MeshPart` welded to the right hand with the weld the engine makes (`C0` =
  `RightGripAttachment`, `C1` from the grip), standing on a floor at y 51. **These are the stills.**
  The shaft is set vertical, head bar across the forward axis.

## 2. Per tier: the three questions

### The fist

| Tier | Grip point to the hand's grip attachment (Play) | Handle vertices inside the hand box | Handle surface to the hand |
|------|-------------------------------------------------|-------------------------------------|----------------------------|
| Starter | 0.000 | 100 | 0.000 |
| Steel | 0.000 | 100 | 0.000 |
| Titanium | 0.000 | 100 | 0.000 |
| Obsidian | 0.000 | 100 | 0.000 |
| Void | 0.000 | 100 | 0.000 |

**All five sit in the fist when the grip is at the model origin.** In Edit, with the same weld, 124 of
the 124 handle vertices near the grip are inside the hand box for every tier. The handle radius at the
grip is 0.109 studs; the hand is 0.753 x 0.891 x 0.773 studs.

**Without that offset, three of the five float.** The engine holds a `Tool` by its part centre, which
for these meshes is the middle of the bounding box, not `(0,0,0)`. With the plain default grip:

| Tier | Grip point to the hand's grip attachment | Handle vertices in the hand |
|------|------------------------------------------|-----------------------------|
| Starter | 0.067 | 88 |
| Steel | 0.067 | 88 |
| Titanium | **0.638** | **0** |
| Obsidian | **0.357** | 50 (the wrist, not the fist) |
| Void | **0.445** | 18 (the fingers only) |

Titanium's handle axis passes 0.64 studs from the fist: it is carried beside the hand, not in it.

### The head and the body

| Tier | Idle, head to nearest body part (Play) | Vertices inside the body | Strike at 76 deg: head to body | Vertices inside |
|------|----------------------------------------|--------------------------|-------------------------------|-----------------|
| Starter | 1.146 (Head) | 0 | 1.281 (RightHand) | 0 |
| Steel | 1.129 (Head) | 0 | 1.281 | 0 |
| Titanium | 1.139 (Head) | 0 | 1.281 | 0 |
| Obsidian | 1.136 (Head) | 0 | 1.281 | 0 |
| Void | 1.080 (Head) | 0 | 1.281 | 0 |

**The head clears the body in the engine's hold.** The closest part is the character's own Head at rest
(1.08 to 1.15 studs) and the right hand at the strike (1.28). No tier puts one vertex inside a body
part.

**But the clearance depends on the hold angle.** In the Edit rig with the shaft exactly vertical, the
head bar (2.26 studs wide at 1.66 above the grip) fouls the right upper arm: gap 0.000 and 40 to 91 head
vertices inside it (Starter 40, Steel 44, Titanium 60, Obsidian 66, Void 91). So the grip needs a
**rotation**, not only an offset.

### The ground at the strike

| Tier | Head lowest, above the floor (Play) | Handle butt, above the floor (Play) | Head above floor (Edit, vertical) | Butt above floor (Edit) |
|------|------------------------------------|-------------------------------------|-----------------------------------|--------------------------|
| Starter | 2.171 | 1.273 | 2.683 | 2.633 |
| Steel | 2.229 | 1.282 | 3.281 | 2.408 |
| Titanium | 3.177 | **0.906** | 3.258 | 2.708 |
| Obsidian | 2.777 | 1.035 | 3.264 | 2.708 |
| Void | 2.298 | 1.258 | 3.178 | 2.708 |

**Nothing goes through the ground at the strike in the engine's hold.** The tightest is Titanium's butt
at 0.906 studs. At the strike the peak of the clip measured 76.1 deg on Starter and 79.2 deg on the
other four (the arm angle was sampled from the clip's start pose, which moves a little).

**In the idle hold with a vertical shaft the butt goes through the floor**: in the Edit rig the hand
sits 1.85 studs above the floor and the butt reaches 0.598 studs below it, because the grip origin is
2.405 studs above the butt. On a hanging arm the hand is about that low.

## 3. Triangles and texture memory, as Studio read them

| Tier | Ladder triangles | Studio faces in the part | Budget | Share of budget | Texture memory read by Studio |
|------|------------------|--------------------------|--------|-----------------|-------------------------------|
| Starter | 888 | **888** | 3,000 | 30% | 0 MB |
| Steel | 1,028 | **1,028** | 4,200 | 24% | 0 MB |
| Titanium | 1,076 | **1,076** | 5,400 | 20% | 0 MB |
| Obsidian | 1,188 | **1,188** | 6,600 | 18% | 0 MB |
| Void | 1,408 | **1,408** | 8,000 | 18% | 0 MB |

**The face counts match `docs/PICKAXE-LADDER.md` exactly, all five tiers.** **No tier is over its
triangle budget**; the whole ladder stays between 18% and 30% of it.

**Texture memory is 0 MB because Studio never loaded a texture.** No upload was allowed, so the mesh
was rebuilt from geometry alone and the part has no texture asset. That is the one number the job
asked for that this pass cannot give. For the reader's sake, and clearly marked as derived rather
than read: each GLB holds two 1024 x 1024 PNGs (colour and normal), which at 4 bytes per pixel with
mipmaps costs about 5.3 MB each, about **10.7 MB per tier**. The ladder sets no texture budget, so
nothing is over or under one yet.

## 4. One line per tier

- **Starter - keep as is.** In the fist, 1.15 clear of the head at rest, 2.17 above the ground at the strike.
- **Steel - keep as is.** Same, with more butt clearance (1.28).
- **Titanium - add the grip offset X -0.635**, or move the model origin to the bounding-box centre at
  export; without it the handle floats 0.64 studs beside the fist, and its butt is the lowest at the
  strike (0.906).
- **Obsidian - add the grip offset X -0.351**; its default hold puts the handle at the wrist, not the fist.
- **Void - add the grip offset X -0.441**, and tilt the grip so the head bar leans forward: its 2.77-stud
  head is the widest of the five and overlaps the upper arm on 91 vertices when the shaft is vertical.

All five also need a grip **rotation** if the shaft is to hang vertically: with the shaft exactly up,
every head bar fouls the right upper arm.

## 5. What this does not prove

- **No tier has been seen with its texture.** Colour, the normal map and the gem glow are not in any
  still; the rig parts are flat-tinted so the shape reads. Upload is the only way to see them in Studio.
- **No still shows the engine's own hold.** Play draws a block for these parts, so the stills are the
  Edit rig with a vertical shaft. The two disagree on head clearance (1.08 to 1.15 in Play, 0 in Edit),
  and that disagreement is the finding, not an error in either.
- **The idle pose is the R15 rig's rest pose**, not the game's idle animation: animation tracks need Play.
- **The strike is the arm turned 76.1 deg**, the peak of the R15 slash clip measured in pass 130. The
  tool keeps one fixed grip through the swing; the game's grip overlay (up to 18 deg) is not applied.
- The live pickaxe was not touched. In Play the player had no tool equipped; each rig tool was cloned
  into the Backpack, equipped, measured and destroyed, and the scratch folders are gone.

## Files

Ten stills in `captures/p138/pickaxe-hold/`: `<tier>-idle.jpg` and `<tier>-strike.jpg`.

![Starter in the fist, idle hold](pickaxe-hold/starter-idle.jpg)
![Titanium at the strike, 76 degrees](pickaxe-hold/titanium-strike.jpg)
