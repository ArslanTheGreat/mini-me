# The Abyssal Warden

Runtime: `build_warden` in `src/server/CinderCore.luau`, placed at the Molten Abyssal Core
landmark `(1200, −800, −4)` and anchored. The current boss is a readable primitive statue; a
mesh replacement must hit the same seven landmarks and preserve the **Dormant** attribute,
the `Boss` attribute and the 18-stud `WardenPrompt` on the torso.

## Three views

| View | Extent | Read |
| --- | --- | --- |
| Front (+Z) | X 24, Y 34 | broad torso, two magma eyes, hanging arms |
| Side (+X) | Z 10, Y 34 | 18-stud torso depth; head juts 1 stud forward |
| Top (+Y) | X 24, Z 10 | shoulder span is wider than the hips; chest crystal forward |

## Dimensions

- Torso **15 × 18 × 10** at `(0, +16, 0)`; chest crystal **8 × 7 × 1.4** at `(0, +18, +5.2)`.
- Head **9 × 7 × 8** at `(0, +29, 0)`; eyes **1.2 × 1.2 × 0.8** at `(±2.4, +30, +4)`.
- Arms **4.5 × 18 × 4.5** at `(±11, +15, 0)`; legs **5 × 14 × 5** at `(±4.5, +4, 0)`.
- Each part is rotated **−8° on Y** so the silhouette faces the arena approach.

## Seven landmark points

1. **Feet / floor contact** — `(±4.5, −3, 0)`; the statue is anchored at the arena floor.
2. **Hip line** — `(0, +4, 0)`; legs hang from here.
3. **Chest crystal** — `(0, +18, +5.2)`, the magma light and the WardenPrompt parent.
4. **Left shoulder** — `(−11, +24, 0)`.
5. **Right shoulder** — `(+11, +24, 0)`.
6. **Head centre** — `(0, +29, 0)`; eyes are the read at 100+ studs.
7. **Arena centre** — `(0, 0, 0)`; the 34-stud arena ring and all camera shots frame this point.

## Hero view

Three-quarter front-left from the arena approach. The Hero read is a broad basalt torso
with a magma chest crystal, two bright eyes and hanging arms. The head must jut one stud
forward so the eyes catch the chest light.

## Turnaround view

| View | Extent | Read |
| --- | --- | --- |
| Front (+Z) | X 24, Y 34 | shoulder span, chest crystal, two eyes |
| Side (+X) | Z 10, Y 34 | 18-stud torso depth, head forward |
| Top (+Y) | X 24, Z 10 | shoulders wider than hips, crystal forward |

## Exploded structural view

The torso is the root. Chest crystal, head, eyes, arms and legs are separate anchored
parts. There are no free joints: the statue is a dormant landmark until the server
triggers the entrance.

## Seven-point numerical build

1. **Overview** — `AbyssalWarden`, boss landmark, **24 × 34 × 10 studs** around the core
   arena centre at `(1200, −804, −4)`.
2. **Proportions** — torso **48%**, head **16%**, arms **22%**, legs **12%**, chest/eyes
   **2%** of the silhouette.
3. **Parts** — exactly **9 BaseParts**: Torso, MagmaChest, Head, EyeLeft, EyeRight,
   ArmLeft, ArmRight, LegLeft, LegRight; plus **1 PointLight**. Total **10 instances**.
4. **Palette** — basalt `#302C30` Rock; head `#4B4346` Rock; magma `#FF582E` Neon;
   eye light `#FFB652` Neon.
5. **Emissive** — chest PointLight range 22, brightness 1.6, warm, no shadows; both
   eyes are Neon and read at 100+ studs.
6. **Articulation** — none. All nine parts are anchored; the WardenPrompt is parented to
   the chest and the `Dormant` attribute is the only state change.
7. **Conflict rule** — the Hero chest-crystal position and forward head jut override any
   turnaround depth or exploded offset.

## Materials and light

- Body **Basalt #302C30** (`Enum.Material.Rock`).
- Chest **Magma #FF582E**, eyes **MagmaLight #FFB652**, both Neon.
- Chest `PointLight` range **22**, brightness **1.6**, warm; no shadows.
- The core chamber uses the client-local depth atmosphere; the Warden does not change
  global Lighting.

## Behavior / cutscene

- `Dormant = true` until the prompt fires. The server checks the player is in the core tier,
  then sets `Dormant = false` and fires `LavaGolem`.
- The cutscene is three shots: wide establishing (2.5 s), low close-up (2.8 s), final
  three-quarter push (1.8 s). Camera shake is **0.4 / 1.6 / 1.1**, skippable with Space/E.
- The Warden has no client-authoritative damage path. Any future fight must resolve on the
  server and publish rewards through the same `award_deposit` gate as a vein.
