# Free-asset research and what is actually in the game

The goal is a low-poly crystal-mining game with original gem characters. Assets only go in if
they are clearly licensed for commercial use, fit that direction, and can be added without
breaking the no-upload/Studio-free build. This page records the search and the decision.

## Sources checked

| Source | License | Fit | Decision |
| --- | --- | --- | --- |
| [Kenney RPG Audio](https://kenney.nl/assets/rpg-audio) (50 OGG) | CC0 1.0 | Pickaxe/chop, coins, footsteps, metal clicks | Candidate; the pack is downloaded and evaluated, but not uploaded to Roblox yet |
| [Kenney Interface Sounds](https://kenney.nl/assets/interface-sounds) (100 OGG) | CC0 1.0 | Discovery confirmation, UI click, glass | Candidate; same upload limitation |
| [Kenney Impact Sounds](https://kenney.nl/assets/impact-sounds) (130 OGG) | CC0 1.0 | Rock/impact layers | Candidate; same upload limitation |
| [OpenGameArt CC0 audio](https://opengameart.org/) | Per file; CC0 filter | Broad | Mirrors the Kenney packs; no new need |
| [Poly Haven](https://polyhaven.com/) | CC0 | Realistic rock/crystal textures and HDRI | Not used; realistic PBR clashes with the flat low-poly map and needs image uploads |
| Roblox Creator Store audio | Per-asset Roblox license | Huge free library | Not used blind; asset-level license and moderation need a manual check |

The Kenney packs explicitly say **CC0 1.0**, personal/commercial use, credit optional
("Kenney or www.kenney.nl would be nice but is not mandatory"). The archives and their license text were inspected during this research; the source pages
and the archived license text are the authority.

## What was wired in

The build uses **Roblox client-shipped sounds**, which are part of the Roblox distribution:
no Creator Store asset ID, no upload quota, no moderation wait, and no third-party licence to
track. They are centralized in
[`projects/hidden-gems/src/shared/SoundAssets.luau`](../projects/hidden-gems/src/shared/SoundAssets.luau):

| Cue | Built-in path | Where it plays |
| --- | --- | --- |
| Pickaxe swing | `rbxasset://sounds/swordslash.wav` | Server, 3D on each vein |
| Pickaxe impact | `rbxasset://sounds/hit.wav` | Server, layered under the swing |
| Vein depleted | `rbxasset://sounds/glassbreak.wav` | Server, on the third hit |
| First discovery | `rbxasset://sounds/electronicpingshort.wav` | Client-local reveal |
| Pickaxe upgrade | `rbxasset://sounds/clickfast.wav` | Server, on the pad |

The server sounds are parented to the vein core and use `InverseTapered` rolloff, so they are
positional and fade with distance. The discovery sound is parented to a client-local
`SoundService` folder so every player hears their own reveal, not everyone else's. Mica's
strikes reuse the vein swing cue at the vein position.

These are old Roblox client assets, not a copied Creator Store model. They are deliberately
short and quiet; the mining loop stays readable without a music bed.

## Why the Kenney files are not in the place yet

`ROBLOX_API_KEY` in this workspace is scoped to `universe-places:write` for the one experience
(see [roblox-setup.md](roblox-setup.md)). The Open Cloud Assets API needs a key with
`asset:write`, the key owner's user or group ID, and an upload slot (10 audio uploads/month for
an unverified account, 100 for an ID-verified one). That scope is not present here, so uploading
the CC0 OGG files would fail and is not claimed as done.

To add them later:

1. Extend the API key with the Assets API write permission and keep it restricted to the
   project account; do not paste the key into chat or commit it.
2. Upload one OGG at a time with
   `POST https://apis.roblox.com/assets/v1/assets`, `request` containing
   `{"assetType":"Audio","displayName":"...","creationContext":{"creator":{"userId":"..."}}}`,
   and `fileContent=@sound.ogg;type=audio/ogg`.
3. Poll the returned operation until `done` and `moderationState` is approved.
4. Put the resulting `rbxassetid://<id>` in `SoundAssets.luau` and publish a new place version.

The built-in paths are the fallback if upload access never arrives; the game is not silent.

## What was not added

- **No free 3D models.** The map is deliberately built from Parts in `Boot.luau`; a downloaded
  mesh kit would need a mesh upload, a different collision/scale pass, and would likely fight
  the existing flat art direction.
- **No realistic textures or skyboxes.** Poly Haven assets are CC0 but PBR-realistic; they need
  image uploads and would make the crystal cave look inconsistent.
- **No attribution-required audio.** CC-BY files are avoidable here; if one is used later, its
  credit must appear in the experience description and this file.

## Verification status

The place builds with the sound module and the source tests assert the cue paths and wiring.
The server inspector cannot hear audio, and this Linux host has no Roblox client, so the actual
mix, volume and 3D falloff must be checked in a Windows Play session. The existing
`studio_mcp_capture.py` run is the place to verify that they play.
