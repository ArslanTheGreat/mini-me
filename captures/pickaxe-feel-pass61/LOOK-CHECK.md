# Pass 61 look check and flagged weird items (TEST ONLY, 0 Studio Play frames)

Checked against how the pickaxe is supposed to look in `docs/PICKAXE-SHAPE.md` (section 3 and 5)
and `docs/PICKAXE-FEEL.md` (passes 54-60, tier look table). This VM has no Studio bridge, so the
live BETA Edit datamodel and Play frames were not read; the facts below come from repo records and
source, and the SVG frames are mockups, not screenshots.

## What matches the spec

- Grip frame: the fitted CC0 `starter` MeshPart has its head at `-X` and butt at `+X`, matching
  `C1 = +0.3833 * Size.X` and the R6 right fist on the `+X` side of the handle.
- Shoulder rest: right arm points forward at shoulder height, hand holds the grip at
  `(1.5, 0.5, -1.32)` in torso space, shaft lies on the right shoulder top about
  `(1.5, 1.05, 0)` and head sits above and behind at about `(1.5, 1.62, 1.37)`. The pass 61
  carry terms are additive and small (0.006-0.010 rad); they keep the shaft right of the head
  block and do not gate on movement state.
- Swing: still the 20-frame, 30 fps clip, contact frame 7 (0.233 s), three-swing pattern (down,
  left diagonal, right diagonal), one hit per click, bare hand refused. Upright in the right
  fist with the head above and forward while swinging.
- R6 rules: `Right Shoulder.C0` only, no `Right Shoulder.Transform`, no R15, no `Handle.CFrame`
  write; protected `Pickaxe.luau` unchanged (`153f021c...`).
- Slash: light arc lasting `slashSeconds = 1.0`, draws once per swing, fades out, no Trail, Aura
  or Attachment, no automatic screen shake (`/shake` only), old bloom ball stays off.
- Impact: light star, forked crack, ring, dust, sparks, chips, impact frame, layered tick and
  break knock; ore keeps its warmer gold 1.15x read. Weak spot is visual only.

## Flagged as weird or worth a look

1. **All eight tiers share one silhouette.** Guardian is adding `steel`, `titanium`, `obsidian`
   and `void` as copies of the CC0 `starter` MeshPart (Option A in `docs/PICKAXE-SHAPE.md` 5.5).
   Every tier therefore shows the same curved pick head; they read apart only by tint, wrap,
   collar, pommel and flat Slate on obsidian/uranium. Per-tier blade shapes need Option C
   single-material head-at-`-X` re-exports and uploads.
2. **Obsidian and uranium strip the texture.** `PickaxeTiers.LOOK` sets `flat = true` for
   obsidian and uranium; `Tools.applyPickaxeLook` removes the cloned `SurfaceAppearance` and uses
   `Slate` with tint. Their head and handle read as one flat tone with the trim parts, not the
   CC0 colour map. Expected for the dim hazy look, but it is a visible difference from wood to
   crystal.
3. **The CC0 mesh is thin from the edge.** Its authored Y side is `0.074`, scaled by
   `Pickaxe.fit` to `0.285` studs thick. From the side or edge-on the pickaxe can read as a thin
   plate; that is the true mesh, not a flat placeholder. Raw Size `0.857 x 0.074 x 0.578`,
   empty `TextureID`, grey `Plastic` and the child `SurfaceAppearance` maps are all normal.
4. **Fixed in pass 61 round 11:** `breakDustLift = 0.10` was in `PickaxeJuice.CONFIG` but never
   read by `PickaxeJuiceClient.breakDust`, and the pooled `HG_HitDust` parts were left at their
   drifted position (transparent) after fading. Pass 61 now uses `breakDustLift` as a start lift
   and resets the pooled part to `PARK` and sized `0.22` after the fade.
5. **Watch in Play:** on a breaking blow `onImpact` runs `impactDust` and then `breakDust` in the
   same frame; `breakDust` reuses the same pooled dust slots, so the plain impact puffs are
   replaced by the four break puffs rather than shown together. This is existing pass 60
   behavior (left unchanged to keep pass 60 pins) and is worth a look in Play.

## Not checked here

- Live BETA Studio Edit contents (`ToolMeshes` children, `SurfaceAppearance` map ids) and real
  Play frames. Guardian/Master own those checks; the mine, seams, mine lighting, mine mouth and
  seam colours were not touched, tested, inspected or walked.
