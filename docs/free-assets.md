# Free-asset research and what is actually in the game

The goal is a low-poly crystal-mining game with original gem characters. An asset only goes in
if it is clearly licensed for commercial use, fits that direction, and can be added without
Studio. This page records the search, the licence checks and the honest integration state.

## Sources checked

| Source | Licence | Fit | Decision |
| --- | --- | --- | --- |
| [KayKit](https://kaylousberg.itch.io/) | CC0 on all 17 packs | Low-poly dungeon/fantasy and resource kits | **Used in v38**: five free-tier Resource Bits models, uploaded as Roblox Models |
| [Kenney game assets](https://kenney.nl/support) | CC0 for the assets on its asset pages | Huge coherent low-poly 2D/3D/audio library | Best external audio source; its 3D nature/prototype kits remain candidates |
| [Kenney Nature Kit](https://kenney.nl/assets/nature-kit) | CC0, 330 assets | Low-poly trees, rocks, foliage for the cave rim | Fits visually; not used because KayKit already covers the cave-rock role |
| [Kenney Prototype Kit](https://opengameart.org/content/prototype-kit) | CC0, 145 low-poly models | Cave props and modular pieces | Not used; no unique prop need after the KayKit pass |
| [Quaternius](https://quaternius.com/) | CC0 on 82 of 84 kits; QAL on 2 (per the [comparison checked here](https://mint.gg/best-free-3d-game-assets)) | Low-poly characters, nature, RPG props | Candidate; check each kit, not the site as a whole |
| [Poly Pizza](https://poly.pizza/) | Per model: CC0 or CC-BY | Aggregates Kenney/Quaternius/KayKit low-poly models | Browse only with the licence filter; no blanket licence |
| [Poly Haven](https://polyhaven.com/) | CC0 | Realistic PBR textures, HDRI and some models | Not used; PBR realism fights the flat low-poly map |
| [Freesound](https://freesound.org/help/faq/) | Per sound: CC0, CC BY or CC BY-NC | Specific impacts and UI | Not used; the Roblox-provided cues already cover the loop |
| Roblox Creator Store | Per-asset Roblox licence | Large audio/model catalogue | Not used blind; every asset needs its own licence check |
| Roblox client sounds | Roblox-provided, under Roblox's terms | Pickaxe, glass, UI | **Used in v38**; no separate upload or attribution step |

The Kenney packs explicitly say **CC0 1.0**, personal/commercial use, credit optional
("Kenney or www.kenney.nl would be nice but is not mandatory"). The downloaded RPG Audio,
Interface Sounds and Impact Sounds archives were inspected during this research; the source
pages and archived licence text are the authority. Most of the low-poly 3D sources above are
CC0; the two Quaternius QAL kits and any CC-BY Poly Pizza model have their own terms.

## KayKit Resource Bits: what is in the place

The operator supplied <https://itch.io/game-assets/tag-3d>. From that tag, the
[KayKit Resource Bits page](https://kaylousberg.itch.io/resource-bits) was the closest
match: low-poly stone and ore props that read clearly in the existing flat-shaded cave.

The itch download endpoint returned **HTTP 429 Too Many Requests** from this cloud host, so the
files were fetched from the public GitHub mirror
<https://github.com/GeorgeQLe/assets-kaykit-3d-props> at commit
`4376b8becf4218424edaba18c0e43a5989c189f6`. The mirror includes the pack's
`LICENSES/KayKit-CC0-License.txt`; the copy is checked in at
[`projects/hidden-gems/assets/kaykit/resource-bits/LICENSE.txt`](../projects/hidden-gems/assets/kaykit/resource-bits/LICENSE.txt).
The licence says the content is free for personal, educational and commercial projects. CC0
needs no attribution; credit is optional.

**Free-tier boundary:** the mirror tree also contains gems, money, containers and food. KayKit's
own tier list places those in the paid **EXTRA** tier, so they are deliberately not copied or
loaded. Only the free stone and ore props are used.

| Game prop | Source file | Roblox model | In-game role |
| --- | --- | --- | --- |
| Large stone chunks | `Stone_Chunks_Large.glb` | `130077066219520` | Four non-collidable rock clusters around the mine rim |
| Small stone chunks | `Stone_Chunks_Small.glb` | `106698638396835` | Two smaller rock clusters |
| Iron nugget | `Iron_Nugget_Large.glb` | `82518313847407` | One ore pile near the mine entrance |
| Copper nugget | `Copper_Nugget_Large.glb` | `109201891677684` | One ore pile near the rail line |
| Gold nugget | `Gold_Nugget_Large.glb` | `107221981826740` | One small ore accent further along the cave |

The five GLBs were assembled from the mirror's glTF + `.bin` + shared PNG so the texture is
embedded in each upload. They were uploaded with the Open Cloud Assets API as `Model` assets,
owned by the experience creator (user `12141030203`), and every upload returned
`moderationState: Approved`. The full source, sizes and licence note are in
[`projects/hidden-gems/assets/kaykit/resource-bits/README.md`](../projects/hidden-gems/assets/kaykit/resource-bits/README.md).

The game does not use `InsertService` blindly: the server loads each model once at boot, warns
and continues if one is unavailable, then clones nine **anchored, non-collidable, non-queryable,
prompt-free** placements. [`PropAssets.luau`](../projects/hidden-gems/src/shared/PropAssets.luau)
is the single ID table; [`Boot.luau`](../projects/hidden-gems/src/server/Boot.luau) owns the
layout. The mineable veins remain the only interactable objects.

## What is wired in: sound

The build uses **Roblox-provided client-shipped sounds**. They are not CC0 and not public
domain; they are part of the Roblox distribution and are usable under Roblox's terms. There is
no separate Creator Store asset ID, upload quota, moderation wait or attribution step.

One shared table, [`SoundAssets.luau`](../projects/hidden-gems/src/shared/SoundAssets.luau),
owns the path and mix tuning for all five cue types. [`Sfx.luau`](../projects/hidden-gems/src/shared/Sfx.luau)
builds the `Sound` instances; the server and client do not repeat paths or volume values.
`Sfx` is pure Luau (the caller injects the Sound constructor), so the shared type-check gate
covers it too.

| Cue | Roblox-provided path | Where it plays |
| --- | --- | --- |
| Pickaxe swing | `rbxasset://sounds/swordslash.wav` | Server, 3D on each vein |
| Pickaxe impact | `rbxasset://sounds/hit.wav` | Server, layered under the swing |
| Vein depleted | `rbxasset://sounds/glassbreak.wav` | Server, on the third hit |
| First discovery | `rbxasset://sounds/electronicpingshort.wav` | Client-local reveal |
| Pickaxe upgrade | `rbxasset://sounds/clickfast.wav` | Server, on the pad |

The six veins each get three positional sounds and the pad gets one: **19 positional sound
instances across four cue types**. The discovery chime is a fifth, client-local cue, so the
full count is **20 Sound instances across five cue types**. The server sounds fade with
distance; the discovery sound is parented to a client-local `SoundService` folder so each player
hears their own reveal. Mica's strikes reuse the vein swing cue at the vein position. The client
preloads the discovery cue so the first reveal is less likely to arrive silent.

The v38 inspector asserts the exact per-cue counts (6/6/6/1), preloads all 19 instances,
requires `IsLoaded` with a non-zero `TimeLength`, and loads the discovery path separately.

## The upload path is now proven

Earlier research assumed the workspace key only had `universe-places:write`. That was wrong for
this key: it also has `asset:write`. A real model upload returned HTTP 200, an operation, and an
approved asset. Five `Model` uploads are live and load inside the published place.

To add another external asset:

1. Keep the API key restricted to the project account; never paste it into chat or commit it.
2. Upload the file with
   `POST https://apis.roblox.com/assets/v1/assets`, a `request` part containing
   `{"assetType":"Model","displayName":"...","creationContext":{"creator":{"userId":"..."}}}`,
   and `fileContent=@model.glb;type=model/gltf-binary`. Audio uses its own type/format.
3. Poll the returned operation until `done` and `moderationState` is `Approved`.
4. Add the asset ID to a shared table (`PropAssets.luau` for models) and publish a new place
   version. Keep a fallback so a failed load cannot break the world.

## What was not added

- **No KayKit paid EXTRA models.** Gems, money, containers and food are excluded even though
  the mirror contains files with those names.
- **No realistic textures or skyboxes.** Poly Haven is CC0 but PBR-realistic and would make
  the crystal cave look inconsistent.
- **No attribution-required audio.** CC-BY files are avoidable here; if one is used later, its
  credit must appear in the experience description and this file.
- **No blind Creator Store downloads.** A free listing is not automatically a licence to ship;
  each asset needs its own check.

## Verification status

The v38 published place was booted through the Open Cloud Luau inspector. It found **nine cave
props**, all built from **textured MeshParts**, all anchored, none collidable, none carrying a
prompt, representing **all five uploaded asset IDs**, grounded at nine distinct positions with
**5.79 studs minimum centre clearance from every vein**. The same run passed the six-vein world,
Mica's Humanoid/root, the pickaxe factory, the 19 positional sounds at exact 6/6/6/1, the
client discovery cue, and the moving-NPC check. The inspector's raw prop sample was
`5.00 × 3.59 × 4.48` studs for the first large stone cluster; the full evidence is in
[`visual-capture.md`](visual-capture.md).

That is **wired and loaded, not visually played**. This Linux host has no Roblox client, so no
one has seen the props in a real viewport, checked their framing next to the veins, or confirmed
the sound mix in a Play session. Those still need the Windows Studio run in
[`visual-capture.md`](visual-capture.md).
