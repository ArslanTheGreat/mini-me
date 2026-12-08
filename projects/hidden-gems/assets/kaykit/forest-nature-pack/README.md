# KayKit Forest Nature Pack — the Amberdeep forest ring

Five free CC0 models from the **KayKit Forest Nature Pack** by
[Kay Lousberg](https://kaylousberg.itch.io/forest-nature-pack). They are placed outside the
quarry's invisible boundary as a non-collidable tree/rock/bush ring, so the playable courtyard
keeps its exact size and the straight cliff silhouette gains a wider world behind it.

## Licence

The included [`LICENSE.txt`](LICENSE.txt) is the pack's KayKit CC0 1.0 licence text:

> This content is free to use in personal, educational and commercial projects.

CC0 1.0 needs no attribution. Credit is optional: **Kay Lousberg, www.kaylousberg.com**.

## Uploaded Roblox models

Uploaded with the Open Cloud Assets API as `Model` assets owned by the experience creator
(user `12141030203`). Every upload returned `moderationState: Approved`.

| Registry key | Source model | Roblox model asset | Scaled longest dimension | In-game role |
| --- | --- | --- | --- | --- |
| `ForestTreeTall` | `Tree_2_D_Color1` | `76057048679379` | 20 studs | Tall trees on the west, south and north rim |
| `ForestTreeBroad` | `Tree_3_C_Color1` | `79606874805612` | 22 studs | Broad trees on the east and south rim |
| `ForestTreeYoung` | `Tree_2_B_Color1` | `109936420731869` | 13 studs | Smaller trees between the tall ones |
| `ForestRock` | `Rock_1_J_Color1` | `100272863884644` | 10 studs | Mossy rock clusters at the outer corners |
| `ForestBush` | `Bush_1_G_Color1` | `70868930861323` | 6 studs | Low bushes filling the gaps |

These are the only five files wired into the game. The free pack contains more than 100 models;
this pass deliberately keeps the asset list small so the ring stays cheap to load and every
upload has a named role.

## Provenance

- Pack page: <https://kaylousberg.itch.io/forest-nature-pack> (CC0, free, 100+ models).
- The itch download endpoint was rate-limited from this host, so the source files came from the
  public GitHub mirror
  <https://github.com/GeorgeQLe/assets-kaykit-3d-environments> at commit
  `d5e6c73284e9385a389ac7181dec3d0dc9e9021d` (2026-07-04), path
  `assets/kaykit/forest-nature-pack-1.0/Assets/gltf/Color1/`.
- The mirror's `LICENSES/KayKit-CC0-License.txt` is copied here unchanged. No paid or EXTRA-tier
  file is copied or loaded.

Files kept here:

- `*.glb` — the exact self-contained files uploaded; the shared palette texture is embedded as
  a `bufferView` in each binary chunk.
- `raw/*.gltf` and `raw/*.bin` — the mirror's original glTF 2.0 source and geometry buffers.
- `raw/forest_texture.png` — the shared pack palette texture.
- `LICENSE.txt` — CC0 1.0 licence from the mirror.
- `SHA256SUMS` — checksums for every file above except itself.

## How the game uses them

[`SceneryAssets.luau`](../../../src/shared/SceneryAssets.luau) is the single ID/target registry.
[`WorldMap.luau`](../../../src/server/WorldMap.luau) places 25 clones in the `ForestRing` folder
outside the walls. Every clone is anchored, non-collidable, non-queryable and prompt-free; the
server-owned invisible boundary remains the only physical perimeter. A missing upload logs a
warning and the rest of the map still builds.
