# Hidden Gems 3D specs

These are build-ready orthographic specs for the Cinder Descent expansion. They describe
what the server builds from primitives today and what an artist can replace it with without
changing gameplay. Dimensions are in Roblox studs; +Y is up, +Z is forward unless a part says
otherwise.

Every sheet carries three views (front, side, top), seven landmark points, a material/colour
key, pivot and attachment rules, collision, LOD and the animation/VFX budget. The seven
landmarks are the contract between the primitive and a future mesh: if all seven land in the
same place, the replacement is gameplay-identical.

## Triplet and seven-point contract

Every sheet below is a **3-view triplet**: Hero perspective, Turnaround (front, side, top)
and Exploded structural view. Every sheet also carries the seven-point numerical build:

1. Overview and bounding box in studs.
2. Proportions as percentages of volume.
3. Complete parts list with exact instance counts.
4. Hex palette and Roblox material.
5. Glow, emissive and particle nodes.
6. Moving and articulated assemblies with limits.
7. Conflict resolution, where the Hero view is absolute ground truth.

If a turnaround, exploded drawing or number disagrees with the Hero view, the Hero view
wins. The primitive builders and a future mesh replacement must match the same seven
landmark points, so swapping the art never changes gameplay.

## v59 whole-world catalog

[`forge/INDEX.md`](forge/INDEX.md) is the v59 catalog of **116 named assets** in 10
families. Each entry has its own Hero / Turnaround / Exploded sheet and the seven-point
contract above. The whole-map coherence plan is [`world-plan.md`](world-plan.md).
The process, generated mesh pack and honest limits are in
[`docs/world-forge.md`](../../../../docs/world-forge.md).

## Sheets

| Sheet | Runtime source | Used by |
| --- | --- | --- |
| `pickaxe.md` | `src/server/Pickaxe.luau`, `src/shared/ToolCatalog.luau` | every player |
| `utility-tools.md` | `src/server/ToolFactory.luau`, `src/shared/ToolCatalog.luau` | drill, scanner, charge, grapple, lantern, flare |
| `vehicles.md` | `src/server/VehicleBay.luau`, `src/shared/Vehicles.luau` | Wilds Garage |
| `tideferry.md` | `src/server/VehicleBay.luau`, `src/shared/OriginalAssets.luau` | original ferry mesh, with Part fallback |
| `warden.md` | `src/server/CinderCore.luau` | Molten Abyssal Core |
| `living-world.md` | `src/server/LivingWorld.luau`, `src/shared/Discoveries.luau`, `src/shared/Wayfarers.luau`, `src/shared/Mythicals.luau` | Field Guide waystones, wayfarers, mythicals and echo wisps |
| `cards.md` | `src/client/CardDeck.luau`, `src/shared/Cards.luau` | card inspection UI |
| `forge/INDEX.md` | `src/shared/AssetForge.luau`, `AssetForgeMap.luau` | all 116 v59 assets |
| `world-plan.md` | `src/shared/WorldPlan.luau` | four-layer, 48-place world plan |
| `start-screen.md` | `src/client/StartScreen.luau`, `src/shared/StartScreenData.luau` | title screen, one-tap Play and the research core-loop promise |

Each sheet's Hero/Turnaround/Exploded headings are part of the contract test in
`scripts/test/test_hidden_gems_v53.py`.

## Global rules

- One Roblox unit is one stud. Keep silhouettes readable at 28 studs from the third-person
  camera and at 720p on a phone.
- Pivot at the grip or ground contact named in the sheet, never at the world origin.
- Use smooth plastic or metal for grip surfaces; emissive parts are accents, not the whole
  silhouette.
- Never add collision to decoration that a player must walk through. The server marks every
  decoration `CanCollide = false`; only floors, walls, arches and vehicle chassis collide.
- VFX are local or server-owned as listed. A client must not create a reward-bearing part.
