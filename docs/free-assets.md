# Free-asset research and what is actually in the game

The goal is a low-poly crystal-mining game with original gem characters. An asset only goes in
if it is clearly licensed for commercial use, fits that direction, and can be added without
Studio. This page records the search, the licence checks and the honest integration state.

## Sources checked

| Source | Licence | Fit | Decision |
| --- | --- | --- | --- |
| [Kenney game assets](https://kenney.nl/support) | CC0 for the assets on its asset pages | Huge coherent low-poly 2D/3D/audio library | Best external source; audio and low-poly kits are candidates |
| [Kenney Nature Kit](https://kenney.nl/assets/nature-kit) | CC0, 330 assets | Low-poly trees, rocks, foliage for the cave rim | Fits visually; needs mesh upload and a scale/collision pass |
| [Kenney Prototype Kit](https://opengameart.org/content/prototype-kit) | CC0, 145 low-poly models | Cave props and modular pieces | Same upload/style blocker |
| [Quaternius](https://quaternius.com/) | CC0 on 82 of 84 kits; QAL on 2 (per the [comparison checked here](https://mint.gg/best-free-3d-game-assets)) | Low-poly characters, nature, RPG props | Candidate; check each kit, not the site as a whole |
| [KayKit](https://kaylousberg.itch.io/) | CC0 on all 17 packs | Low-poly dungeon/fantasy kits | Candidate; same upload work |
| [Poly Pizza](https://poly.pizza/) | Per model: CC0 or CC-BY | Aggregates Kenney/Quaternius/KayKit low-poly models | Browse only with the licence filter; no blanket licence |
| [Poly Haven](https://polyhaven.com/) | CC0 | Realistic PBR textures, HDRI and some models | Not used; PBR realism fights the flat low-poly map |
| [Freesound](https://freesound.org/help/faq/) | Per sound: CC0, CC BY or CC BY-NC | Specific impacts and UI | Not needed yet; only CC0 or credited CC BY would be acceptable |
| Roblox Creator Store | Per-asset Roblox licence | Large audio/model catalogue | Not used blind; every asset needs its own licence check |
| Roblox client sounds | Roblox-provided, under Roblox's terms | Pickaxe, glass, UI | **Used in v34**; no separate upload or attribution step |

The Kenney packs explicitly say **CC0 1.0**, personal/commercial use, credit optional
("Kenney or www.kenney.nl would be nice but is not mandatory"). The downloaded RPG Audio,
Interface Sounds and Impact Sounds archives were inspected during this research; the source
pages and archived licence text are the authority. Most of the low-poly 3D sources above are
CC0; the two Quaternius QAL kits and any CC-BY Poly Pizza model have their own terms. None of
them are in the place (see the upload section).

## What is wired in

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
hears their own reveal. Mica's strikes
reuse the vein swing cue at the vein position. The client preloads the discovery cue so the
first reveal is less likely to arrive silent.

The v34 inspector asserts the exact per-cue counts (6/6/6/1), preloads all 19 instances,
requires `IsLoaded` with a non-zero `TimeLength`, and loads the discovery path separately.

## Why the Kenney / Quaternius / KayKit files are not in the place yet

`ROBLOX_API_KEY` in this workspace is scoped to `universe-places:write` for the one experience
(see [roblox-setup.md](roblox-setup.md)). The Open Cloud Assets API needs a key with
`asset:write`, the key owner's user or group ID, and an upload slot (the documented allowance
at research time was 10 audio uploads/month for an unverified account, 100 for an ID-verified
one; limits can change). That scope is not present here, so uploading the CC0 OGG files or the
low-poly meshes would fail and is not claimed as done.

The 3D kits also need work beyond an upload: mesh scaling, collision, and a pass to keep the
flat colour style of the existing Part-built cave. Dropping a kit in would be a visual and
physics change, not a licence checkbox.

To add an external asset later:

1. Extend the API key with the Assets API write permission and keep it restricted to the
   project account; do not paste the key into chat or commit it.
2. Upload the file with
   `POST https://apis.roblox.com/assets/v1/assets`, `request` containing
   `{"assetType":"Audio","displayName":"...","creationContext":{"creator":{"userId":"..."}}}`,
   and `fileContent=@sound.ogg;type=audio/ogg` (use the model upload shape for a mesh).
3. Poll the returned operation until `done` and the moderation state is approved.
4. Put the resulting `rbxassetid://<id>` in `SoundAssets.luau` (audio) or build a mesh part
   (3D) and publish a new place version.

The Roblox-provided paths are the fallback if upload access never arrives.

## What was not added

- **No downloaded 3D models.** Kenney's Nature/Prototype kits, Quaternius, KayKit and Poly
  Pizza all fit the low-poly direction, but each needs a mesh upload and a scale/collision/art
  pass. The cave is still built from anchored Parts.
- **No realistic textures or skyboxes.** Poly Haven is CC0 but PBR-realistic and would make
  the crystal cave look inconsistent.
- **No attribution-required audio.** CC-BY files are avoidable here; if one is used later, its
  credit must appear in the experience description and this file.
- **No blind Creator Store downloads.** A free listing is not automatically a licence to ship;
  each asset needs its own check.

## Verification status

The place builds and publishes with the sound module and the Sfx factory. The v34 inspector
proves the server side: 19 positional instances with exact cue counts, all loaded with non-zero
lengths, plus the discovery path loaded. The source tests pin the paths, the single table and
the wiring.

That is **wired, not heard**. This Linux host has no Roblox client, so no one has listened to
the mix or confirmed the first-discovery chime in a real Play session, and there is still no
player gameplay capture. Those need the Windows Studio run in
[visual-capture.md](visual-capture.md).
