> The full extracted text of the same PDF is in [hidden-gems-master-spec.md](hidden-gems-master-spec.md). This page is the plan summary; that file is the source text.

# Hidden Gems master spec and the visual gate

The governing plan for `projects/hidden-gems` is the operator's *Hidden Gems Overnight
Autonomous Build & Upgrade Prompt (Master Spec)*. This page carries the parts a run must obey,
the status of every acceptance item against the code that exists today, and the reason the
build still reads as average. When this page and a nightly prompt disagree, this page and
[`CLAUDE.md`](../CLAUDE.md) win for safety, and [`playbooks/roblox.md`](../playbooks/roblox.md)
wins for task detail.

The source PDF is the operator's document, not a repo file. Two of its sections are already
embodied in code: its 7-point asset spec format is in
[`assets/specs/README.md`](../projects/hidden-gems/assets/specs/README.md), and its IK,
cutscene and card schemas are in `IKMath.luau`, `Cutscenes.luau` and `Cards.luau`.

## Gate order (not optional)

1. **Research.** 15–25 cited videos, image references, Roblox teardowns and GitHub repos, mapped
   to concrete assets, in `research/visual-inspiration-log.md` and
   [`toolbox/roblox-game-design.md`](../toolbox/roblox-game-design.md).
2. **Specs.** A 7-point numerical sheet per asset in `projects/hidden-gems/assets/specs/`.
3. **Core.** Configs, server authority, profile saves, cleanup.
4. **Content.** World, caves, ocean, tools, vehicles, NPCs, cards, HUD, in small slices.
5. **Verify.** Analysis, build, specs, a **visual capture**, ledger, commit.

Phase 3 and 4 are blocked until phase 1 and 2 exist for the asset in hand. The repo has
shipped many phase-4 slices with no phase-1 visual dossier and no phase-5 viewport. That
inversion is the single biggest cause of the result quality.

## Acceptance rubric, checked against the tree

`met` means the code and a test exist. `unproven` means it is built but no viewport, capture or
player has ever seen it. `partial` means a real but narrower thing exists. `missing` means the
tree does not contain it. This table is an audit of the checked-in code on 2026-12-09, not a
claim about the live place.

| # | Item | Status | Evidence and gap |
|---|---|---|---|
| 0 | Cited visual research dossier | **missing** | `research/` holds market and feature briefs, and the Build Brain holds 21 rows. There is no `visual-inspiration-log.md`, no video timestamps and no image-reference breakdown. |
| 1 | Forged pickaxe and five tiers | **partial** | `assets/specs/pickaxe.md` exists. The runtime Tool uses the uploaded CC0 KayKit pickaxe mesh plus a two-part fallback ([`Pickaxe.luau`](../projects/hidden-gems/src/server/Pickaxe.luau)); one silhouette serves all five tiers, which differ only by light colour, range and motes. No Blender source, no wrapped grip, no inlay, no per-tier geometry. |
| 2 | Multi-zone world, continuous ocean, Volcano Island | **partial** | Quarry, 960 × 720 frontier with nine biomes, three Cinder tiers, three Atlas territories and a sky layer exist. Missing: a map-wide bathymetric ocean, depth-tiered marine gems, underwater air-domes, and the entire Volcano Island with Ignis gems. The only water is one 170 × 140 reef basin. |
| 3 | Tool, vehicle and submersible suites | **partial** | Five vehicles including a sub, six utility tools, five pickaxe tiers in data. Missing: hydro-jet cutter, rebreather and depth-rated gear; the vehicle bay has a one-live-vehicle/3-second gate, not the spec's zero-prompt auto-replace. |
| 4 | Hit juice and cutscenes | **unproven** | `Juice.luau`, `HitFeedback.luau`, `Cutscenes.luau` and `CutsceneController.luau` with specs. Headless bounds only; no capture has shown the punch, letterbox or framing. |
| 5 | Blender-first asset pipeline | **missing** | No `.blend`, `.fbx` or `bpy` script in the tree. The art is Luau primitives plus CC0 GLBs from KayKit. The three-view sheets are authored text, not models. |
| 6 | IK and custom animation | **unproven** | `CharacterIK.luau`, `IKMath.luau`, `PickaxeAnimator.luau`, `ToolAnimator.luau`; foot clamp, 25-stud look cone and grip poses are unit-tested. No viewport has seen feet on a slope or a swing arc. |
| 7 | NPCs with randomized voice lines | **partial** | Three crew R6 NPCs, three wayfarers with branching dialogue, Mica mining. Missing: audio voice lines, randomized pitch, speech bubbles and zone-aware banter. There is no uploaded audio in the repo. |
| 8 | 3D cards and live girl miners | **partial** | Orbitable 3D card, levels, fusion, three-card party, trail followers. The in-world companion is a gem constellation (`MuseCompanion.luau`), not a summoned humanoid miner with her own rig and swings. |
| 9 | Overhauled HUD | **partial** | HUD, atlas panel, collection strip, Muse gallery, party bar and resonance meter are code-built. Missing: radial tool wheel, oxygen/pressure gauge, and a minimap or depth indicator. |
| 10 | Server authority and exploit gates | **met** | One validated `HiddenGemsAction` RemoteEvent; rewards, gates, purchases and Muse choice are server-owned and cover distance, ownership, cost and tier. This is the strongest part of the build. |
| 11 | Verification and commit hygiene | **partial** | `maintain.py`, the stdlib suite, 21 Luau specs and the append-only ledger run. Missing: the visual capture leg, and no commit from this Linux host is pushed upstream. |

## Why the last passes read as mid

1. **The loop has no eyes.** Every nightly pass optimises what the checker can count: part
   counts, loaded sounds, attribute assertions, `ok=true`. A floating prop, a bad silhouette or
   a flat light rig costs nothing, so defects never lose points and never get fixed. The README
   says this itself in almost every version note.
2. **Breadth outran polish.** 21.7k lines, 50 modules, nine biomes, five vehicles and twelve
   Muses, while the first screen a new player sees is still a primitive spawn, a CC0 pickaxe and
   a flat-shaded vein.
3. **Stand-ins became the product.** The plan asks for Blender-built originals; the tree has
   CC0 models and Luau primitives, and the 7-point sheets describe geometry that was never made.
4. **The gate degraded quietly.** `playbooks/roblox.md` asks for a recorded playthrough, but both
   playtest backends are Windows-only, so the pipeline falls back to server inspection and calls
   the night done. The honesty is real; the pixels are still missing.

## The next three slices, in order

**V1 — give the loop eyes.** One Windows Studio run of the current place, recorded, plus
`build_shot.py` in CI so a build always produces a picture. Make the capture a blocking gate:
a visual slice that has no capture is `unproven` and cannot be committed as done. Without V1,
every later slice stays a claim.

**V2 — one hero minute.** Spawn, first swing, first gem, first upgrade on one screen, art
directed end to end: forged pickaxe silhouette and grip, surface-normal vein cluster, three-point
lighting, readable HUD, impact feel. One screen that looks intentional beats nine biomes that
look accidental. Done means a 20-second clip an operator would show a stranger.

**V3 — then breadth.** Pickaxe tiers as distinct silhouettes, the continuous ocean, the Volcano
Island, voice lines and summonable miners. Each as one slice, each with a capture, each only
after V2 passes.

## Run rules

- No spend, no paid asset and no live publish without the Shield gate and the operator.
- Inspirations may guide silhouette, pacing and mood; every mesh, line of Lua and line of
  dialogue must be original. No ripped or re-uploaded assets.
- A missing tool, key or backend is recorded as skipped, never as passed.
- One slice per run. The rubric above is a roadmap, not a single night's checklist; a run that
  tries all twelve items produces another thin layer.
- Do not delete a working system to make room for a new one. Extend or replace behind a test.

**Not proven here:** nothing on this Linux host can open a Roblox viewport, run Studio, run
Blender or upload an asset. Every `unproven` row above stays unproven until V1 exists.
