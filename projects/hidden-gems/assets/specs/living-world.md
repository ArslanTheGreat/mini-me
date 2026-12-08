# Living World 3D specs (v55)

These are build-ready primitive specs for the Field Guide layer. They describe what
`src/server/LivingWorld.luau` builds today and what an artist can replace it with without
changing gameplay. Dimensions are in Roblox studs; +Y is up, +Z is forward unless a part
says otherwise.

The seven-point contract is the same as the rest of the Hidden Gems sheets: overview and
bounding box, proportions, complete part list, hex palette/material, glow and particle
nodes, moving assemblies with limits, and conflict resolution. If a turnaround or
exploded drawing disagrees with the Hero view, the Hero view is absolute.

## Triplet: Waystone

**Hero view.** A five-stud stone plinth with a narrow black-basalt obelisk and a floating
diamond rune. From the trail the coloured rune is the first readable shape; the stone
silhouette is deliberately quiet so 22 markers do not turn the frontier into a carnival.

**Turnaround view.** Front: 5.2-stud base, 2.6-stud plinth, 1.15-stud obelisk, a 0.82-stud
rune set 0.62 studs in front of the obelisk. Side: three glass shards at 1.1, 1.6 and 1.25
studs of height. Top: a square base with a diamond rune and three offset shards.

**Exploded structural view.** Base → plinth → obelisk → three shards → rune → light →
particles → billboard. Every part is anchored, non-collidable and non-query. The base is
one stud below the authored chest-height discovery centre.

- Overview: 5.2 × 4.9 × 5.2 studs; 8 parts including tag.
- Proportions: base 32%, plinth 9%, obelisk 46%, shards 13%.
- Parts: Base, Plinth, Obelisk, Shard_01–03, Rune, BillboardGui/WaystoneTag.
- Palette: slate `#2C343A`, basalt `#1C262E`, marker colour from the entry; Glass shards
  0.16 transparency; Neon rune.
- Glow: PointLight 20 studs, brightness 1.5; sparkle emitter rate 7, speed 1.8.
- Motion: none on the stone. The rune is a local guide light, not a server-moving part.
- Conflict: do not place a waystone inside a mesa, gate or dock post. Discovery radius is
  16–26 studs; the visual base never needs collision. The Quiet Ring is the one exception
  to the eight-part count: it adds seven low standing stones around the base.

## Triplet: Wayfarer

**Hero view.** A hooded, robed traveller with a warm face, glowing eyes, a satchel and a
staff whose orb is the strongest light in the frame. The silhouette is 8.6 studs tall and
reads as a person at 100 studs, not as another crystal.

**Turnaround view.** Front: 5.8-stud base, 2.5 × 3.7-stud robe, 2.15 × 2.4-stud torso,
1.65-stud head, two 0.18-stud eyes, 0.72-stud rune. Side: hood shell, 5.6-stud staff at
x 2.15 and a 1.5 × 1.25-stud satchel behind the robe. Top: a 2.2-stud hood brim, a
1.9-stud square halo and the staff orb clear of the shoulder.

**Exploded structural view.** Base → robe → torso → sash/collar → head → hood shell →
eyes → arms/hands → rune → satchel → staff/grip/orb → halo → prompt → nameplate. The
model is anchored; the only per-frame transform is the model pivot's 0.07-stud bob and
0.018-radian sway. Parts are non-collidable so a player can never be trapped by a
conversation.

- Overview: 5.8 × 8.6 × 5.8 studs; 23 BaseParts per wayfarer plus prompt and tag.
- Proportions: robe 43%, torso 28%, head/hood 22%, staff 7%.
- Parts: Base, Robe, Torso, Sash, Collar, Head, HoodTop/Left/Right/Brim, EyeLeft/Right,
  ArmLeft/Right, HandLeft/Right, Rune, Satchel, Staff, StaffGrip, StaffOrb, Halo,
  HaloInner, ProximityPrompt, BillboardGui/WayfarerTag.
- Palettes: coat and trim per NPC; skin `#E8C6AA`; slate base `#1A222A`; neon eyes/rune.
- Glow: staff PointLight 16 studs at 1.6; mote emitter rate 5.
- Motion: idle bob ±0.07 studs at 1.35 rad/s; sway ±0.018 radians at 0.7 rad/s. No walk,
  no turn-to-player. The prompt is the interaction, not a moving rig.
- Conflict: place the base one stud below the authored talk point; leave 7 studs of clear
  space in front for the player camera. Orin at `(31,1.2,199)`, Nia at `(240,1.95,604)` on
  the Glasswater deck, Vael at `(20,82,612)`.

## Triplet: Aurora, the Frost Stag

**Hero view.** A 3.2-scale stag with a blue-grey body, glowing ice antlers and a moonmark
on the flank. The antler crown is the silhouette; the body stays readable underneath.

**Turnaround view.** Front: 3.4-stud chest, 1.45-stud head, six antler branches, four
0.55-stud legs. Side: 5.2-stud body, 3.1-stud neck, 2.2-stud head length and a 1.35-stud
tail. Top: four legs under a 3.4 × 5.2-stud body, with the antler crown wider than the
head.

**Exploded structural view.** Body → chest → neck → head/muzzle/ears/eyes → four legs and
hooves → six antlers → moonmark → tail → trail. The group is one anchored model moved by
`Model:PivotTo` on an orbit; the leg parts do not articulate. A future rig may replace the
legs if all seven landmarks remain.

- Overview: ~3.6 × 9 × 6 studs; 25 parts; orbit radius 30, speed 3.4, centre
  `(-132,0.45,330)`.
- Palette: body `#58A4E0`, antlers/eyes `#AEF4FF`, hooves neon accent.
- Glow: antler and hoof neon; 10 Hz trail, 20-stud light; outline highlight.
- Motion: 30-stud orbit, ±0.24-stud trot bob, ±0.025-radian body roll.
- Conflict: keep the orbit outside the frozen pond and the frost obelisk; sight radius 44.

## Triplet: The Tidecrown

**Hero view.** A ten-segment sea serpent with a crown plate, two glowing eyes and wide
side fins. It should read as a long ribbon beneath the reef light, not as a wall.

**Turnaround view.** Front: 3.4-stud head, 1.55-stud crown, 0.3-stud eyes. Side: nine
body segments at 2.35-stud spacing, tapering from 2.8 to 1.2 studs. Top: two fins per
segment at 1.65 studs from the spine, a 3.2-stud tail fluke.

**Exploded structural view.** Head/jaw/crown/eyes → eight segments with fins → tail →
trail/light. The parts are anchored and individually placed along a sine wave behind the
head; the head is the model pivot and moves on the orbit.

- Overview: 6 × 3 × 23 studs; 30 parts; orbit radius 34, speed 4.6, centre
  `(345,-16,610)`.
- Palette: body `#268AAE`, fins/eyes `#74FFEE`, crown neon.
- Glow: 12 Hz trail, 20-stud light, outline highlight.
- Motion: ±(0.35–0.8)-stud body wave, ±5° yaw, ±20° fin flutter.
- Conflict: stays below the dock at Y 0.15; sight radius 44 reaches a diver near the dome.

## Triplet: The Aetherwing

**Hero view.** A skywhale with a broad 40-stud wingspan, a grass meadow on its back and a
crown of tiny neon flowers. The wings are the read at any distance; the meadow is the
second look.

**Turnaround view.** Front: 10-stud body, 8-stud head, 16-stud wings each side and two
0.55-stud eyes. Side: 17-stud body, 6.2-stud tail, 4.2-stud body depth. Top: a 40-stud
span with four meadow flowers, five back runes and a 8.5-stud fluke.

**Exploded structural view.** Body → head/brow → meadow/flowers → tail/fluke → left/right
wings and tips → five runes → trail. The body uses `Model:PivotTo`; the wings and tips are
re-placed around the body pivot with a ±14° flap.

- Overview: 40 × 8 × 22 studs; 21 parts; orbit radius 62, speed 7.2, centre
  `(0,101,620)`.
- Palette: body `#E0BA76`, meadow `#68B068`, runes/flowers `#FFF4C6`.
- Glow: 8 Hz trail, 20-stud light, outline highlight.
- Motion: ±2.4-stud altitude, ±2° bank, ±14° wing flap.
- Conflict: cruise at Y 101 over the Y 79–87 islands; sight radius 58 from the high island.

## Echo wisp

A 1.2-stud neon sphere with four glass shards, a point light, motes and a 75-stud
billboard. It bobs ±0.32 studs and rotates; it has no collision. The per-player cooldown is
240 seconds. Eighteen sites are built; the server's `ECHO_COUNT` is the built count.

## Global rules

- One Roblox unit is one stud. Marker and NPC silhouettes must read at 28 studs and at
  720p on a phone.
- Pivot at the ground contact or the head/primary part named above, never at the world
  origin.
- Decoration is non-collidable. Only existing floors, walls, arches and vehicle chassis
  collide.
- No external mesh is required for v55. The primitives are the current runtime; a future
  mesh replacement must keep the seven landmarks and the same server interaction points.
- VFX are server-owned. A client may draw a local highlight or UI reveal, but it must
  never create a reward-bearing part.
