# Pickaxe ladder

Runtime: `src/server/Pickaxe.luau` builds a single `Tool` named **Pickaxe**; the tier is an
attribute and a glow colour, so a player never has to re-equip a second tool after an
upgrade. Five project-owned Blender meshes are the art path; the primitive fallback below is
the contract if a mesh does not load.

## Shared dimensions

- Overall length: **3.9 studs** (mesh path and fallback). The authored GLB is 3.91; the
  runtime scales the longest extent to 3.9.
- Handle: **0.23 diameter × 3.28 long**, grip centre at **Y = −0.35** in tool space.
- Handle bottom: **Y = −2.28**; collar: **Y = +1.04**; head centre: **Y = +1.32**.
- Head: a forward crescent **2.08 long (Y) × 0.54 tall (Z) × 0.44 thick (X)**. The pick
  point is **−Z** (the swing plane); the counterweight is **+Z**.
- Grip: `CFrame.new(0, −0.35, 0.05) * CFrame.Angles(−18°, 0, −4°)`; the handle axis measures
  **18.4° from vertical**.
- Collision: none on the held tool. `CanBeDropped = false`.
- LOD: one mesh at 0–45 studs; the server keeps the same Tool at all distances.

## Three views (fallback)

| View | Extent | What must read |
| --- | --- | --- |
| Front (−Z) | X 0.60, Y 3.91 | narrow handle, pick point aimed at the viewer, collar below the head |
| Side (+X) | Y 2.08, Y 3.91 | full crescent, long front point, short back point, hand at the balance point |
| Top (+Y) | X 0.60, Y 2.08 | blade length along the swing plane, head centred on the shaft |

## Seven landmark points

1. **Grip centre** — `(0, −0.35, 0.05)`, the hand weld.
2. **Handle bottom** — `(0, −2.28, 0.05)`, clears the wrist by 0.3 studs.
3. **Handle top** — `(0, 1.00, 0.05)`, meets the head collar.
4. **Head centre** — `(0, 1.32, 0.00)`.
5. **Pick tip** — `(0, 1.18, −1.08)`; the business end for the swing arc.
6. **Counterweight** — `(0, 1.22, 1.00)`, reads as the back of the pick.
7. **Glow origin** — `(0, 1.32, 0.00)`, a `PointLight` range **4 + level × 0.35** and
   brightness **0.18 + level × 0.035**.

## Hero view

Three-quarter front-right, handle toward the lower-left and the pick point toward the
viewer. The Hero silhouette is a long wrapped shaft with a compact crescent across the top;
the pick tip is the forward-most point and the counterweight is the rear-most point. Read at
28 studs, the handle must remain one clean line and the head must not look like a hammer.

## Turnaround view

| View | Extent | Read |
| --- | --- | --- |
| Front (−Z) | X 0.60, Y 3.91 | pick point centred, handle width 0.23 |
| Side (+X) | Y 2.08, Y 3.91 | crescent length 2.08, hand below the head |
| Top (+Y) | X 0.60, Y 2.08 | blade lies in the swing plane, not across the body |

## Exploded structural view

The handle and crescent separate along Y at the collar. The fallback is a handle, six
crescent segments, a collar, a butt cap, three grip bands and a front core; the mesh path is
five MeshParts plus the invisible handle. The PointLight and ParticleEmitter are VFX nodes,
not structural parts.

## Seven-point numerical build

1. **Overview** — `Tool_Pickaxe`, held mining tool, **0.60 × 2.08 × 3.91 studs** (scaled to
   3.9 at load).
2. **Proportions** — handle **84%**, head **14%**, VFX **2%** of the silhouette.
3. **Parts** — fallback **13 BaseParts** (`Handle`, six crescent segments, `Collar`,
   `ButtCap`, three `GripBand`, `Core`) + **2 VFX instances**; mesh path **5 MeshParts**
   + 1 invisible `Handle` + the same 2 VFX instances.
4. **Palette** — handle `#6E4C30` Fabric; head `#AABECD` Metal; edge `#DDE6EA` Metal;
   collar `#C69A55` Metal; core `#F2B35C` Neon; upgrade glow `#FFD66E` PointLight.
5. **Emissive** — `PickaxeGlow` PointLight range `4 + level × 0.35`, brightness
   `0.18 + level × 0.035`; `PickaxeMotes` ParticleEmitter rate `0.8 + level × 0.25`,
   lifetime 0.25–0.55 s, LightEmission 1.
6. **Articulation** — `Handle` is the root; every head part is welded; `Tool.Grip` is
   `CFrame.new(0, −0.35, 0.05) * CFrame.Angles(−18°, 0, −4°)`. No free hinge.
7. **Conflict rule** — the Hero pick-tip alignment and 18.4° grip angle override any
   turnaround or exploded measurement that disagrees.

## Tier key

| Tier | Pickaxe level | Head colour | Glow behaviour |
| --- | --- | --- | --- |
| Stone | 1 | `#9EAAB2` | warm amber, low |
| Hardened Steel | 3 | `#AABECD` | pale amber |
| Titanium | 6 | `#BCD6E6` | pale cyan edge |
| Obsidian | 9 | `#6E5CA8` | violet edge |
| Void-Forged | 12 | `#50E2F5` | cyan core, highest sparkle rate |

The tier table changes only colour and VFX rate; the Hero geometry and the seven
landmarks remain fixed.

The server also stamps `PickaxeLevel` and `PickaxeTier` on the Tool. Upgrade pads replace the
attribute and call the same `Pickaxe.new` factory, so a hot-swapped mesh never changes the
damage formula in `Mining`.

## Motion and VFX

- Swing: three authored variants selected by a server-owned sequence; the existing default
  Roblox slash remains the fallback when an animation is unavailable.
- On hit: hit-stop **18–34 ms** from `Juice.hitstop(power)`, directional shake, material cue,
  and a short spark burst. All are client-local.
- On upgrade: a 0.1 s head scale pulse and the pad ring flash; no paid asset.
