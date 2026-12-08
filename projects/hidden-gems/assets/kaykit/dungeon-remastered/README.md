# KayKit Dungeon Remastered — Amberdeep quarry kit

Thirteen free models from **KayKit: Dungeon Remastered** by
[Kay Lousberg](https://kaylousberg.itch.io/kaykit-dungeon-remastered), used to build the
Amberdeep quarry courtyard, gate, wall ring, tunnel braces, torches and supply camp.

## Licence

The included [`LICENSE.txt`](LICENSE.txt) is the pack's CC0 1.0 licence:

> This content is free to use in personal, educational and commercial projects.

CC0 1.0 needs no attribution. Credit is optional: **Kay Lousberg, www.kaylousberg.com**.

## Provenance and free-tier boundary

- Official source: <https://github.com/KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0>
  at commit `b0ca9bd96a8072ab36a3a5464f00ed1e06a16d07`.
- The upstream release describes **over 200 free assets**. The paid **EXTRA** tier adds a
  further set of alternative props and textures; none of those files are copied here.
- Each `raw/*.glb` is the upstream self-contained GLB. The files were selected for the
  modular 4-stud floor grid and the 4 x 4 wall module.
- No paid model, texture or map is loaded by the game.

## Uploaded Roblox models

All sixteen Amberdeep scenery/tool assets were uploaded as `Model` assets owned by the
experience creator (user `12141030203`), and every upload reported `Approved`.

| Registry key | Source GLB | Roblox id | Target longest dimension | In-game role |
| --- | --- | ---: | ---: | --- |
| `FloorTile` | `FloorTile.glb` | 100960685828430 | 4 studs | Paved plaza, path and trader apron |
| `FloorTileRocks` | `FloorTileRocks.glb` | 132559250537120 | 4 studs | Weathered paving variants |
| `Wall` | `Wall.glb` | 92407425870511 | 8 studs | 8 x 8 courtyard wall modules |
| `WallCorner` | `WallCorner.glb` | 108060715883783 | 8 studs | Courtyard corners |
| `WallPillar` | `WallPillar.glb` | 112185708673814 | 8 studs | Pillar wall rhythm |
| `WallScaffold` | `WallScaffold.glb` | 122313561061064 | 8 studs | Timber-braced mine wall faces |
| `MineDoor` | `MineDoor.glb` | 98156788322345 | 12 studs | 12-stud mine gate arch |
| `ArchWindow` | `ArchWindow.glb` | 133628010236367 | 8 studs | Inset wall arches |
| `Column` | `Column.glb` | 78752166617335 | 8 studs | Spawn and gate columns |
| `Torch` | `Torch.glb` | 93973336748842 | 2.2 studs | Wall torches on wall faces and tunnel supports |
| `Rubble` | `Rubble.glb` | 101678568955417 | 9 studs | Broken stone at wall feet |
| `Crates` | `Crates.glb` | 79355233138566 | 3.2 studs | Trader supply stack |
| `Barrel` | `Barrel.glb` | 123158372489721 | 3 studs | Trader water barrels |
| `Lantern` | `Lantern.glb` | 105039195318348 | 1.8 studs | Camp lantern and Bram's hand lantern |
| `Anvil` | `Anvil.glb` | 85707058150478 | 2.4 studs | Forge beside the upgrade pad |
| `Pickaxe` | `Pickaxe.glb` | 88024127501542 | 3.2 studs | Player Tool and held crew pickaxes |

The pure registry is
[`SceneryAssets.luau`](../../../src/shared/SceneryAssets.luau); the layout and scaling live in
[`WorldMap.luau`](../../../src/server/WorldMap.luau).

## Files kept here

- `raw/*.glb` — the exact official files, one per model.
- `LICENSE.txt` — the official pack licence.
- `UPSTREAM_README.md` — the upstream release notes, kept for auditability.
- `SHA256SUMS` — checksums for every source file, licence and note in this directory.

The runtime loads each unique model once with `InsertService:LoadAsset`, clones it, scales it
to the target, anchors it and disables query/touch/prompts. Visible wall meshes are deliberately
non-collidable; an invisible server-owned boundary is the physical safety collider.
