# KayKit Resource Bits — cave props used in Hidden Gems

Five free-tier low-poly models from **KayKit Resource Bits** by
[Kay Lousberg](https://kaylousberg.itch.io/resource-bits). They are used as non-interactive
cave dressing around the mine mouth and rim; the crystal veins remain the only mineable objects.

## Licence

The included [`LICENSE.txt`](LICENSE.txt) is the KayKit CC0 1.0 licence text:

> This content is free to use in personal, educational and commercial projects.

CC0 1.0 needs no attribution. Credit is optional: **Kay Lousberg, www.kaylousberg.com**.

## Uploaded Roblox models

Uploaded with the Open Cloud Assets API as `Model` assets owned by the experience creator
(user `12141030203`). Each upload was approved by moderation before it was wired in.

| Registry key | Source model | Roblox model asset | Texture asset | Scaled size in game |
| --- | --- | --- | --- | --- |
| `StoneLarge` | `Stone_Chunks_Large` | `130077066219520` | `114408909471134` | 5.00 × 3.59 × 4.48 studs |
| `StoneSmall` | `Stone_Chunks_Small` | `106698638396835` | `114408909471134` | about 3 studs across |
| `IronNugget` | `Iron_Nugget_Large` | `82518313847407` | `114408909471134` | about 1.7 studs across |
| `CopperNugget` | `Copper_Nugget_Large` | `109201891677684` | `114408909471134` | about 1.7 studs across |
| `GoldNugget` | `Gold_Nugget_Large` | `107221981826740` | `114408909471134` | about 1.7 studs across |

The live place's `PropAssets` module is the single source of truth for these IDs. The stone size
above is the measured first prop from the v38 inspector; the ore target is set by
`PropAssets.luau`.

## Provenance and free-tier boundary

- Itch page: <https://kaylousberg.itch.io/resource-bits>. The 3D tag the operator supplied
  is <https://itch.io/game-assets/tag-3d>.
- Direct itch downloads returned HTTP 429 from this host, so the source files came from the
  public mirror <https://github.com/GeorgeQLe/assets-kaykit-3d-props> at commit
  `4376b8becf4218424edaba18c0e43a5989c189f6` (2026-07-04).
- The free Resource Bits tier lists stone, ore and similar resource bits. KayKit's **gems,
  money, containers and food are paid EXTRA-tier models**, even though the mirror tree contains
  them. None of those files are copied here and none are loaded by the game.

Files kept here:

- `*.glb` — the exact files uploaded; the shared texture is embedded in each one.
- `*.gltf` and `*.bin` — the mirror's original glTF 2.0 source and geometry buffers.
- `resource_bits_texture.png` — the shared palette texture.
- `LICENSE.txt` — CC0 1.0 licence from the mirror's `LICENSES/` directory.
- `SHA256SUMS` — checksums for every source model, buffer, texture and the licence.

The GLBs were assembled locally from the glTF + `.bin` + PNG by embedding the image as a
`bufferView` in the binary chunk. That keeps each Roblox upload self-contained instead of relying
on external texture paths.

## How the game uses them

[`PropAssets.luau`](../../../src/shared/PropAssets.luau) is a pure registry of the five models.
[`Boot.luau`](../../../src/server/Boot.luau) loads each unique model once with
`InsertService:LoadAsset`, clones it for the nine fixed placements, scales it to a readable size,
anchors it, turns off collision/query/touch and strips any prompts. The models are runtime-only:
the Studio edit view still shows the Part-built map.
