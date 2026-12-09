# S8-BUST — Gem Muse Bust (Blender 7-step model)

## 0. Reference read

R-005 shows one bright focal object inside a round frame; R-007 shows uneven faceted
shards with pale tips and dark seams; R-008 shows the dark courtyard where a pale face
and a gem-coloured ring separate from the background. The bust keeps one pale face, six
uneven hair shards and one bright chest gem. No reference mesh, texture or character is
copied.

## 1. Overview and bounding box

1.70 wide x 2.13 high x 1.47 deep studs. Bust only: head, face, hair, shoulders, chest
gem, collar and plinth. No legs, arms or rig.

## 2. Proportions

Head 34%, hair 26%, shoulders 15%, face 6%, collar and chest gem 9%, plinth 10%.

## 3. Parts list

16 parts: Head, Face, EyeL, EyeR, HairCap, HairShard1..6, Neck, Shoulders, Collar,
ChestGem, Plinth. The Blender script is `scripts/blender/muse_bust.py`; the GLB is
`assets/original/muses/gem_muse_bust.glb`.

## 4. Palette

Skin `#E8C4A8`, hair `#7FE8D8`, dress `#1E5A50`, gem `#8FF4E4`, gold `#FFD684`,
stone `#1A2430`, eyes `#101624`. Materials: skin and hair smooth, dress matte, gem
glossy, gold metallic, stone rough.

## 5. Glow

Chest gem emission strength 2.5. No lights and no particles in the asset.

## 6. Moving parts

None. The bust is static. The live game girl stays part-built and keeps the server-owned
follow loop; this GLB is a gallery hero asset, not a replacement rig.

## 7. Conflict rule

The Hero view is ground truth. If a shard, the collar or the gem breaks the one-face,
one-gem read, the Hero view wins and the conflicting value changes.
