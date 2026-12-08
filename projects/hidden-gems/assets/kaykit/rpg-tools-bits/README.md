# KayKit RPG Tools Bits — pickaxe, lantern and anvil

Three free-tier models from **KayKit: RPG Tools Bits** by
[Kay Lousberg](https://kaylousberg.itch.io/rpg-tools-bits), used for the player's crystal
pickaxe, Bram's hand lantern and the shop forge.

## Licence

The included [`LICENSE.txt`](LICENSE.txt) is **CC0 1.0** from the Complete KayKit Collection:

> This content is free to use in personal, educational and commercial projects.

CC0 1.0 needs no attribution. Credit is optional: **Kay Lousberg, www.kaylousberg.com**.

## Provenance and free-tier boundary

- Official pack page: <https://kaylousberg.itch.io/rpg-tools-bits>.
- The page's free tier includes **45+ models**, including the pickaxe, lantern and anvil.
  The paid **EXTRA** tier adds 20 fishing/lockpicking assets; none of those are copied here.
- Direct itch downloads returned HTTP 429 from this host, so the source glTF/bin/texture files
  came from the public mirror <https://github.com/GeorgeQLe/assets-kaykit-3d-props> at commit
  `4376b8becf4218424edaba18c0e43a5989c189f6` (the same mirror used for the v38 Resource Bits).
- The mirror's global CC0 licence is checked in as `LICENSE.txt`.

## Uploaded Roblox models

| Registry key | Source | Roblox id | Target longest dimension | In-game role |
| --- | --- | ---: | ---: | --- |
| `Pickaxe` | `raw/pickaxe.gltf` + `.bin` + `tools_bits_texture.png` | 88024127501542 | 3.2 studs | Player's fully mesh pickaxe Tool |
| `Lantern` | `raw/lantern.gltf` + `.bin` + shared texture | 105039195318348 | 1.8 studs | Camp lantern and held gate lantern |
| `Anvil` | `raw/anvil.gltf` + `.bin` + shared texture | 85707058150478 | 2.4 studs | Forge beside the upgrade pad |

The three `*.glb` files are assembled locally from the mirror's glTF + binary + shared PNG,
with the texture embedded as a `bufferView` so each Roblox upload is self-contained. The
`SHA256SUMS` file covers the assembled GLBs and every source/notices file kept here.

The live registry is [`SceneryAssets.luau`](../../../src/shared/SceneryAssets.luau). The player
Tool is built by [`Pickaxe.luau`](../../../src/server/Pickaxe.luau): a transparent Tool handle
carries the mesh welded to it, and a Part fallback is still built if the asset load fails.
