# Abyssal Forge — operator notes (v58)

## What this pass changes

The v57 archipelago already had a 3,980 × 3,980 ocean, but its floor was a shallow −20 shelf.
v58 removes that shelf and builds one continuous water column to a real −1,080 abyssal floor.
The old `Seafloor*` and `Kelp_*` pieces are destroyed by `AbyssWorld.build_seabed`; the rest of
the archipelago is untouched.

Six ordered bands, each with two embedded marine seams, are authored in `src/shared/Abyss.luau`:

| Band | Depth (m) | Gem | Gear floor |
| --- | --- | --- | --- |
| Sunlit Reef | 2–60 | Sunlit Reef Pearl | Mk I |
| Giant Kelp | 60–180 | Kelp Amber | Mk I |
| Twilight Cliff | 180–380 | Twilight Aquamarine | Mk II |
| Sunken Ruins | 380–620 | Ruin Garnet | Mk III |
| Trench Wall | 620–920 | Trench Sapphire | Mk III/IV |
| Hydrothermal Vent | 920–1,080 | Abyssal Opal | Mk IV |

`AbyssWorld` removes the old shallow `Seafloor`, `SeafloorBasin`, `Kelp_` and
`OceanRock_` parts from the real `HiddenGemsWorld` root before it builds the deep floor.
This is deliberate: those parts belong to `VerdantWilds/Ocean`, not to the new folder.

## Zones

The volcano island is an open-ocean landmark at **(1650, 0, −1500)** with a 300-stud shield,
basalt terraces, obsidian spires, caldera lava, ash and ember emitters, walkable lava-tube
mouths and a two-turn summit stair with a shore approach. Each marine band also owns a broad
rock shelf, and every seam gets its own collision ledge, so the route and the deposits are not
floating props. The Volcanic Forge is a surface shelf south of the shield, joined by a
causeway; it is not buried inside a solid cone. Six Ignis seams carry Ignis Ruby, Magma Heart
Diamond and Obsidian Shard. The Volcanic Forge, Reef Air-Dome and harbor Dive Board all sell
the next dive tier, and each terminal rechecks server-side player distance.

## Server authority

- `Survival.luau` owns oxygen, pressure, cinder exclusion and caldera heat. A submersible
  hull protects only above its authored depth: the Glasswing is shallow-rated and the
  Bathysphere reaches −420 m. It publishes
  `Oxygen`, `OxygenMax`, `Pressure`, `PressureRating`, `AbyssZone`, `Heat` and `Submerged`
  attributes for the HUD. Cinder is a dry cave and is deliberately excluded from the dive
  meter; the fall watcher also skips a submerged ocean player instead of returning them to the
  quarry.
- `Boot.luau` sells gear from the server-side state and calls `Survival.refill`; the client
  cannot request a free tier.
- Marine and Ignis seams go through the same `make_deposit`, `damage_vein` and `award_deposit`
  path as every other vein. The normal Atlas gem payout is unchanged; the exclusive name is
  recorded in the separate marine/Ignis codex.
- `CompanionMiners` uses the normal damage/reward callback with a capped power and a 3.2 s
  cadence. It does not mint a separate reward.
- `RegionNPCs` is a server-built roster of eight original archetypes. Each has a line pool,
  subtitle bubble, proximity prompt and a randomised comms-ping cue. The cue is a Roblox
  `Sound`, not synthesised speech; no TTS claim is made.

## Persistence

Schema 5 adds `diveGear` (0–3), `marine`, and `ignis`. Both codex maps are filtered against the
authored names, so a tampered save cannot invent a formation. Older schema-4 saves load with
the default gear tier and `equip_best` still chooses the Muse.

## Original pickaxes

`assets/original/pickaxes/` contains five separate Blender 4.5.14 GLBs, their `.blend` sources,
four previews each and the reproducible `scripts/blender/build_pickaxes.py`. They are uploaded
as approved Roblox Models:

- Starter `75290600801264`
- Hardened Steel `133631876670174`
- Titanium `119708386496791`
- Obsidian `96667199858487`
- Void-Forged `130277032260092`

`OriginalAssets.luau` maps those IDs to the five tool tiers. `Pickaxe.luau` loads the whole
imported Model, scales its longest dimension to 3.9 studs, places its bottom at the handle
landmark, welds every MeshPart and names the largest mesh part `Head` so the existing
`PickaxeAnimator` trail and sparks attach to the real silhouette. The primitive fallback is
tier-distinct and is only used if an upload fails.

## Client presentation

`AbyssHUD.luau` adds the oxygen/pressure panel, caldera heat warning, party quick-bar with
summon/recall, seven-slot radial tool wheel, touch-sized open button and a depth minimap.
`AbyssAtmosphere.luau` eases local fog, ambient, brightness and Atmosphere inside the ocean;
`ZoneSoundscape.luau` adds water and sonar beds only while submerged. `CutsceneController`
already hides every ScreenGui during a cinematic, including this HUD.

## Verification status

Checked here:

- `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test`
  passes the Rojo build, strict shared/test analysis and all Luau specs, including
  `Abyss.spec.luau`.
- A standalone `loadstring` compile of every `.luau` file under `src/` reports 0 syntax
  failures.
- `selene` parse pass reports no parse errors.
- The Python contract suite covers the new version, modules, five mesh IDs, persistence
  fields, auto-replace source and HUD wiring.

Not checked here:

- No Roblox Studio viewport, mobile session or live multiplayer session is available. The
  volcano silhouette, HUD overlaps, underwater framing, mesh grip in a character's hand,
  companion pathing, cutscene + HUD interaction and actual swim/vehicle handling are not
  visually verified.
- The five uploaded models were approved outside this session, but `InsertService:LoadAsset`
  could not be executed in the headless build. The runtime keeps the tier fallback if a model
  fails to load.
- No publish, commit or push was made.
