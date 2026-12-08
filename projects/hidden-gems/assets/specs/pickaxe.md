# Pickaxe ladder

Runtime: `src/server/Pickaxe.luau` builds a single `Tool` named **Pickaxe**; the tier is an
attribute and a glow colour, so a player never has to re-equip a second tool after an
upgrade. Existing CC0 KayKit `Pickaxe.glb` is the mesh when it loads; the primitive fallback
below is the contract if it does not.

## Shared dimensions

- Overall length: **3.8 studs** (mesh path and fallback).
- Handle: **0.30 × 2.60 × 0.30**, grip centre at **Y = −0.35** in tool space.
- Head: **1.50 × 0.45 × 0.55**, centre **Y = +1.30**, **Z = +0.20**.
- Grip: `CFrame.new(0, −0.35, 0.05) * CFrame.Angles(−14°, 0, −8°)`; the handle axis measures
  **16.1° from vertical** in the published grip probe.
- Collision: none on the held tool. `CanBeDropped = false`.
- LOD: one mesh at 0–40 studs; a single wedge at 40+ studs; no shadow casting on the head.

## Three views (fallback)

| View | Extent | What must read |
| --- | --- | --- |
| Front | X 1.50, Y 3.80 | narrow handle, horizontal pick head, downward point |
| Side | Z 0.55, Y 3.80 | curved pick profile, handle enters the head below centre |
| Top | X 1.50, Z 0.55 | head is wider than the handle and offset **+0.20** forward |

## Seven landmark points

1. **Grip centre** — `(0, −0.35, 0.05)`, the hand weld.
2. **Handle bottom** — `(0, −1.65, 0.05)`, clears the wrist by 0.3 studs.
3. **Handle top** — `(0, 0.95, 0.05)`, meets the head collar.
4. **Head centre** — `(0, 1.30, 0.20)`.
5. **Pick tip** — `(+0.75, 1.30, 0.20)`; the business end for the swing arc.
6. **Counterweight** — `(−0.75, 1.30, 0.20)`, reads as the back of the pick.
7. **Glow origin** — `(0, 1.30, 0.20)`, a `PointLight` range **4 + level × 0.35** and
   brightness **0.18 + level × 0.035**.

## Hero view

Three-quarter front-right, handle toward the lower-left and head across the upper-right.
The Hero silhouette is a vertical handle with a compact horizontal head; the pick tip is
the rightmost point and the counterweight is the leftmost point. Read at 28 studs, the
handle must remain one clean line and the head must not look like a hammer.

## Turnaround view

| View | Extent | Read |
| --- | --- | --- |
| Front (+Z) | X 1.50, Y 3.80 | handle width 0.30, head width 1.50 |
| Side (+X) | Z 0.55, Y 3.80 | head depth 0.55, grip enters below head centre |
| Top (+Y) | X 1.50, Z 0.55 | head offset +0.20 forward of the handle |

## Exploded structural view

The handle and head separate along Y at the collar. The fallback is two BaseParts; the
mesh path is one MeshPart plus the invisible handle. The PointLight and ParticleEmitter
are VFX nodes, not structural parts.

## Seven-point numerical build

1. **Overview** — `Tool_Pickaxe`, held mining tool, **1.50 × 3.80 × 0.55 studs**.
2. **Proportions** — handle **68%**, head **30%**, VFX **2%** of the silhouette volume.
3. **Parts** — fallback **2 BaseParts** (`Handle`, `Head`) + **2 VFX instances**
   (`PointLight`, `ParticleEmitter`); mesh path **2 BaseParts** (invisible `Handle`,
   `Head` MeshPart) + the same 2 VFX instances. Total **4 instances** either way.
4. **Palette** — handle `#6E4C30` Wood; head `#AABECD` Metal; grip highlight `#9EAAB2`
   SmoothPlastic; upgrade glow `#FFD66E` Neon/PointLight.
5. **Emissive** — `PickaxeGlow` PointLight range `4 + level × 0.35`, brightness
   `0.18 + level × 0.035`; `PickaxeMotes` ParticleEmitter rate `0.8 + level × 0.25`,
   lifetime 0.25–0.55 s, LightEmission 1.
6. **Articulation** — `Handle` is the root; `Head` is welded; `Tool.Grip` is
   `CFrame.new(0, −0.35, 0.05) * CFrame.Angles(−14°, 0, −8°)`. No free hinge.
7. **Conflict rule** — the Hero pick-tip alignment and 16.1° grip angle override any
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
