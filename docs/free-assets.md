# Free-asset research and what is actually in the game

The goal is a low-poly crystal-mining game with original gem characters. An asset only goes in
if it is clearly licensed for commercial use, fits that direction, and can be added without
Studio. This page records the search, the licence checks and the honest integration state.

## Sources checked

| Source | Licence | Fit | Decision |
| --- | --- | --- | --- |
| [KayKit](https://kaylousberg.itch.io/) | CC0 on all 17 packs | Low-poly dungeon/fantasy, resource and forest kits | **Used in v38–v43**: five free Resource Bits props plus sixteen Dungeon Remastered / RPG Tools Bits models and five Forest Nature Pack models, all uploaded as Roblox Models |
| [Kenney game assets](https://kenney.nl/support) | CC0 for the assets on its asset pages | Huge coherent low-poly 2D/3D/audio library | Best external audio source; its 3D nature/prototype kits remain candidates |
| [Kenney Nature Kit](https://kenney.nl/assets/nature-kit) | CC0, 330 assets | Low-poly trees, rocks, foliage for the cave rim | Fits visually; not used because KayKit already covers the cave-rock role |
| [Kenney Prototype Kit](https://opengameart.org/content/prototype-kit) | CC0, 145 low-poly models | Cave props and modular pieces | Not used; no unique prop need after the KayKit pass |
| [Quaternius](https://quaternius.com/) | Per-pack: current [QAL v1.0](https://quaternius.com/license.html) or CC0; check the included licence | Low-poly characters, nature, RPG props | Candidate; check each kit, not the site as a whole |
| [Poly Pizza](https://poly.pizza/) | Per model: CC0 or CC-BY | Aggregates Kenney/Quaternius/KayKit low-poly models | Browse only with the licence filter; no blanket licence |
| [Poly Haven](https://polyhaven.com/) | CC0 | Realistic PBR textures, HDRI and some models | Not used; PBR realism fights the flat low-poly map |
| [Freesound](https://freesound.org/help/faq/) | Per sound: CC0, CC BY or CC BY-NC | Specific impacts and UI | Not used; the Roblox-provided cues already cover the loop |
| Roblox Creator Store | Per-asset Roblox licence | Large audio/model catalogue | Not used blind; every asset needs its own licence check |
| Roblox client sounds | Roblox-provided, under Roblox's terms | Pickaxe, glass, UI | **Used in v38**; no separate upload or attribution step |

## v56 asset decision: a new library inspected, no new upload

The v56 Muse pass deliberately did not add a model, texture, audio file or Roblox asset ID. The
new library inspected was [Kenney's **UI Pack**](https://kenney.nl/assets/ui-pack): **430 CC0
1.0 assets** (buttons, panels, sliders and interface chrome; v2.0, last updated 2024), with
PNG, spritesheet and vector sources and optional attribution. It is a strong future source for
menu chrome, but the Hidden Gems HUD is built entirely from Roblox UI primitives so it can
scale, recolour and localise without importing an image. Using the pack now would add an
upload and a second visual language for no gameplay gain. The pack is therefore recorded as a
**candidate, not a dependency**.

Quaternius was re-checked during the same pass. Its current [Quaternius Asset License
(QAL) v1.0](https://quaternius.com/license.html) allows personal, educational and commercial
use with no credit, but forbids reselling or redistributing the assets themselves as assets.
That is workable for a game, but it is not a blanket CC0 grant; each pack's included licence
remains authoritative. No Quaternius asset is used in v56.

The operator's existing KayKit library was reviewed again for a Muse prop. The twelve portraits,
the gallery and the gem-spirit companion are already authored from vectors and primitives, and
the companion has to be local, anchored and readable at roughly 1.5 studs. A static KayKit
character or prop would either duplicate the portrait or need a new rig and upload. Reusing the
existing art kept the slice coherent and upload-free. This is a deliberate **reuse over
acquisition** decision, not an exhausted asset search.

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

## KayKit Dungeon Remastered and RPG Tools Bits: the Amberdeep quarry

The v39–v43 map is built from three more **free CC0** KayKit packs, not a paid map or a copied
Roblox game:

- [KayKit Dungeon Remastered](https://kaylousberg.itch.io/kaykit-dungeon-remastered) provides
  **over 200 free modular assets** under CC0. Thirteen are used here: 4-stud floor tiles,
  8-stud wall modules and pillars, a corner wall, timber-braced wall faces, a 12-stud mine
  door, an arch window, a column, a wall torch, rubble, crates and a barrel. The paid **EXTRA**
  alternatives are not copied.
- [KayKit RPG Tools Bits](https://kaylousberg.itch.io/rpg-tools-bits) provides **45+ free-tier
  models** under CC0. Three are used: the pickaxe, the lantern and the anvil. The paid
  **EXTRA** tier's 20 fishing/lockpicking models are not copied.

That is **sixteen uploaded Roblox Models in total** for v39, on top of the five v38 Resource
Bits props. v43 adds five more from the Forest Nature Pack, for **twenty-one scenery/tool
models** and **twenty-six uploaded Models** across v38–v43. Every model was uploaded with the Open Cloud Assets API as a `Model`, owned by the
experience creator (user `12141030203`), and every upload returned `moderationState: Approved`.
The source GLBs, official licence text, SHA-256 checksums and model IDs are in
[`projects/hidden-gems/assets/kaykit/dungeon-remastered/`](../projects/hidden-gems/assets/kaykit/dungeon-remastered/README.md)
and [`projects/hidden-gems/assets/kaykit/rpg-tools-bits/`](../projects/hidden-gems/assets/kaykit/rpg-tools-bits/README.md).

The **Amberdeep quarry** is an 80 x 80 walled courtyard with a paved spawn plaza, processional
path, trader's canopy, gate apron, 12-stud open mine gate arch, walkable timber-braced tunnel, crystal
grotto, mine rails and cart, campfire, wall torches, broken masonry and layered cliffs. The
modular stone faces, pillars, corners and gate jambs are solid; the five invisible,
server-owned boundary parts remain a second perimeter guard behind them. Players now stop at
the visible stone instead of walking through it, and the boundary still closes corner gaps and
the arch clearance. Cave stones stay non-colliding decoration; the perimeter, gate posts, tunnel braces,
canopy, corners, columns, arches, crates, barrels and anvil are solid. The map builder is [`WorldMap.luau`](../projects/hidden-gems/src/server/WorldMap.luau)
and the pure ID registry is [`SceneryAssets.luau`](../projects/hidden-gems/src/shared/SceneryAssets.luau).

Mining is click/tap-only: the equipped Tool's `Activated` event is handled on the server,
which raycasts line of sight, checks range/facing, drops a four-hit vein's HP bar and pays the
whole vein only when it shatters, using only the swings the breaking player actually landed.
Three local
Tool.Grip swing variants move the pickaxe; the server also plays Roblox's default tool slash on
the character. A local trail, motes, impact flash, target highlight and whoosh sell each hit
without adding a RemoteEvent.

Three original **R6 crew characters** are hand-built from Parts and standard R6 joint offsets:
**MicaTheMiner**, **BramTheForeman** and **NellTheProspector**. They use Roblox's default R6
idle/walk/slash animation assets (`180435571`, `180426354`, `129967390`), original block hair,
hats, vests and packs, nameplates, and welded CC0 held props. Mica and Nell carry the mesh
pickaxe; Bram carries the lantern. Mica walks the vein route and plays the slash when a real
vein is in reach; the others patrol or hold the gate. No copied character mesh, UGC item or
paid NPC is used. [`Characters.luau`](../projects/hidden-gems/src/server/Characters.luau) owns
the rigs and routes.

The player's Tool is now a fully textured mesh pickaxe: the uploaded GLB is welded to an
invisible Tool handle at a readable 3.2 studs, with the old Part pickaxe kept only as the
asset-failure fallback. The v38 nine cave props and their IDs are untouched.

## KayKit Forest Nature Pack: the v43 ring

The [Forest Nature Pack](https://kaylousberg.itch.io/forest-nature-pack) is another **free CC0**
KayKit release with 100+ low-poly trees, bushes, rocks, hills and grass models. Five are used
here; the paid or EXTRA tiers are not copied. The itch endpoint was rate-limited from this host,
so the source came from the public mirror
<https://github.com/GeorgeQLe/assets-kaykit-3d-environments> at commit
`d5e6c73284e9385a389ac7181dec3d0dc9e9021d` (2026-07-04).

| Registry key | Source file | Roblox model | Role |
| --- | --- | --- | --- |
| `ForestTreeTall` | `Tree_2_D_Color1.glb` | `76057048679379` | Tall west/south/north trees |
| `ForestTreeBroad` | `Tree_3_C_Color1.glb` | `79606874805612` | Broad east/south trees |
| `ForestTreeYoung` | `Tree_2_B_Color1.glb` | `109936420731869` | Smaller trees between them |
| `ForestRock` | `Rock_1_J_Color1.glb` | `100272863884644` | Outer rock clusters |
| `ForestBush` | `Bush_1_G_Color1.glb` | `70868930861323` | Low bushes filling gaps |

Each GLB was assembled locally from the mirror's glTF + `.bin` + shared PNG, with the texture
embedded as a `bufferView`; every upload returned `moderationState: Approved`. The five models
are cloned **25 times** into the `ForestRing` folder outside the 80 x 80 invisible boundary and
beyond the rotated cliff AABBs. Every clone is anchored, non-collidable, non-queryable and
prompt-free, so the ring is backdrop only and the playable courtyard is unchanged. Source, licence and checksums are in
[`projects/hidden-gems/assets/kaykit/forest-nature-pack/`](../projects/hidden-gems/assets/kaykit/forest-nature-pack/README.md).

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

Each of the 24 veins gets three positional sounds and each of the three pads gets one: **75
positional sound instances across four cue types**. The discovery chime is a fifth,
client-local cue, so a live client sees **76 Sound instances across five cue types** (75
replicated plus its own discovery sound). The server sounds fade with
distance; the discovery sound is parented to a client-local `SoundService` folder so each player
hears their own reveal. Mica's strikes reuse the vein swing cue at the vein position. The client
preloads the discovery cue so the first reveal is less likely to arrive silent.

The inspector asserts the exact per-cue counts (24/24/24/3), preloads all 75 instances,
requires `IsLoaded` with a non-zero `TimeLength`, and loads the discovery path separately.
Mica's decorative strike reuses the vein swing cue; it adds no Sound instance, so the counts
stay exact.

## Original Tideferry mesh (v57.5)

The first **project-owned 3D mesh** is now in the game: a low-poly Tideferry sailing ship for
the level-1 water vehicle. It is not a download and needs no third-party licence. Blender
4.5.14 LTS authored the mesh headlessly from the seven-point spec
[`assets/specs/tideferry.md`](../projects/hidden-gems/assets/specs/tideferry.md). Source,
preview, `.blend`, `.glb` and upload metadata live in
[`assets/original/tideferry/`](../projects/hidden-gems/assets/original/tideferry/).

- **892 triangles**, one joined source mesh with 13 material slots. Roblox imports it as
  **13 MeshParts**; all are welded, massless, non-colliding and non-queryable.
- Bounds **8.40 × 11.01 × 15.82 studs**; pivot at the hull waterline centre; longest axis
  scaled to **15.8**. The hull is double-ended, so long-axis correction cannot reverse it.
- Uploaded through the Open Cloud Assets API as `Model` **`110614759292387`**, owned by the
experience creator, moderation **Approved**.
- `VehicleBay.luau` loads the model once, caches the template, and keeps the primitive hull,
  bow, pontoons, canopy, mast, sails, pennant and cargo as the fallback. A failed load leaves
  the vehicle fully playable.
- Live place version **78** returned `ok=true`: the asset loaded as **13 MeshParts**, measured
  **8.40 × 11.01 × 15.82**, the garage reported `TideferryMeshLoaded=true`, and an assembly
  probe counted **13 parts / 13 welds**, all **10 fallback names hidden** and zero mesh collision.
  The v4 mesh rotates the bow onto LookVector (-Z), removes the seat-blocking back glass, raises
  the stern cargo rack and removes the bow-rail crossbar. Both the object-level and
  triangle-level seat checks pass.

The model preview was inspected. The in-game viewport, the mesh in motion and the ferry's
handling were **not** visually played; no Roblox Studio client exists on this Linux host.

## The upload path is now proven

Earlier research assumed the workspace key only had `universe-places:write`. That was wrong for
this key: it also has `asset:write`. A real model upload returned HTTP 200, an operation, and an
approved asset. Twenty-six `Model` uploads are live (five v38 props, sixteen v39 scenery/tool
models and five v43 forest models), and all report Approved.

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

- **No KayKit paid EXTRA models.** Resource Bits gems, money, containers and food are
  excluded, and the Dungeon Remastered / RPG Tools Bits / Forest Nature Pack EXTRA or SOURCE
  tiers are not copied.
- **No imported map or character.** The quarry layout, cliffs, tunnel, rails, camp and the
  three R6 crew rigs are built in this repository; no paid map, copied Roblox character or
  UGC bundle is used.
- **No realistic textures or skyboxes.** Poly Haven is CC0 but PBR-realistic and would make
  the crystal cave look inconsistent.
- **No attribution-required audio.** CC-BY files are avoidable here; if one is used later, its
  credit must appear in the experience description and this file.
- **No blind Creator Store downloads.** A free listing is not automatically a licence to ship;
  each asset needs its own check.

## World Atlas (v51)

The v51 World Atlas adds two territories without a single new asset download. **Hollow Lanterns**
and **Lost Meridian** are built from anchored primitives plus the same CC0 KayKit Dungeon
Remastered, RPG Tools Bits and Forest Nature Pack models already pinned in
`SceneryAssets.luau`. The expedition gates, shaft bridge, sealed door, hanging crystal cluster,
stream and arrival rings are repository geometry, not imported kits.

- **Hollow Lanterns** reuses the quarry's wall, column, rubble, crate, barrel, lantern and torch
  models, plus its own rock shell, glowing pool and 9-shard hanging landmark. It is enclosed on
  all four sides and above; the arrival shelf, stream, gallery and ledge are all on solid floor.
- **Lost Meridian** reuses wall, pillar, arch, column, rubble, crate, barrel, anvil and lantern
  models for the ruined gate and courtyard, and builds the bridge, shaft, lower hall, two
  staircases and the monumental door from primitives. The sealed door is scenery, not a
  promised feature.
- Collision is deliberate: the cavern shell, ledge, arches and buttresses are solid; the ruins'
  platforms, bridge, rails, stairs, gate piers and walls are solid. The ruins' hazard line sits
  below the walkable excavation-hall floor, so a fall from the bridge lands in the hall; it only
  returns a player who clips through the hall or the cavern shell.
- The five gates are server-owned pads. The prompt names the destination, and the server checks
  the pickaxe level and reads the arrival point from the built map. No client-supplied
  destination or unlock state is trusted.

No paid EXTRA-tier asset, no new upload and no copied Roblox map is used. The two maps are data
plus repository geometry; a future territory can follow the same interface in `Atlas.luau` and a
new map module.

## Verdant Wilds (v52)

The v52 surface expansion also uses **no new asset download**. Its five biomes are built from
anchored primitives (ground, roads, mesas, dock, arch, cairn, crystals and edge guards) plus the
same CC0 KayKit Forest Nature Pack trees, rocks and bushes already pinned in
`SceneryAssets.luau`; the existing lantern and camp props dress the trail. The wilds deliberately
use broad primitive colour fields — meadow green, pine dark green, lake sand and water, canyon
redstone, frost snow and ice — so the biomes read at roaming distance without a texture pack.

The 480 x 320-stud plane is continuous with the quarry floor through a 16-stud south opening.
The quarry's six start veins remain, and six additional surface veins sit in the meadow, pines,
lake shore, canyon and frost ridge. The collection stays at twelve gems; the extra veins feed the
same four-gem quarry roster. The trail network is one connected graph (35 rectangles, validated
headlessly) rather than a promise that every landmark sits on pavement; the cairn, pond and
obelisk are deliberate off-trail discoveries. A server-owned seven-minute ClockTime cycle drives Brightness,
Ambient, OutdoorAmbient, FogEnd, FogColor and Atmosphere, starting at mid-morning so a fresh
server is not dark. This adds 75 positional sound instances across four cue types at exact
24/24/24/3, or 76 Sound instances across five cue types with the client-local discovery chime.

## Verification status

The v52 Verdant Wilds is published as place version **62** and its live inspection returned
**ok=true** with `BuildVersion` **52**. It exposed **24 veins** (**12** in the quarry and wilds,
**12** expedition), **six wild veins** with **six readable wild HP bars**, **five named biome
signs**, the **WildsGate** arch, the **Wayfarer's Cairn**, **35 trail segments**, **29 solid edge
cliffs** and a **six-part invisible boundary** around the new 16-stud south opening. The fresh
server booted at **10.24** with **Brightness 2.14**, **FogEnd 602.8** and phase **0.182**, so it
starts in clear daylight rather than the old fixed night. The live probe measured ClockTime
advancing **0.1889 hours** in 2.4 seconds, proving the loop runs. All **75 positional sounds**
loaded at exact **24/24/24/3** (or **76** including the client discovery chime). The pickaxe
handle measured **16.1°** from vertical, replacing the old 82° grip. The quarry's two centre south wall spans were removed for the gate, so it now reports
**199 textured meshes** while keeping all **20 map IDs**, **25/25 forest clones**, **64 wall
colliders**, **45/100** solid expedition parts, **24** Meridian stair parts, three crew and nine
cave props. This is server inspection, not a visual playtest.

**Historical v51 result.** The v51 World Atlas was published as place version **57** and its live
inspection returned **ok=true** with `BuildVersion` **51**. It exposed **18 veins** (**12**
expedition, **6/6/6** HP bars), **five gates** with prompts and signs, **two expedition spawns**
(**both disabled**; only the quarry spawn is enabled), **three pads**, and both maps built:
**45** solid cavern parts, **100** solid ruin parts, **24 stair parts**, both stair tops, the
north landing, an open overlook entrance and the hazard line at **18** below the walkable hall.
The quarry's **201 textured meshes**, all **20 map IDs**, **25/25 forest clones** with **0 cliff
AABB overlaps**, and all **57 positional sounds** at exact **18/18/18/3** passed. The earlier v50
inspection also returned `ok=true`.

**Historical results.** The v46 published place (the v43 forest pass) booted with `ok=true`
through the Open Cloud Luau inspector. It exposed **201 textured, anchored mesh models**, **all 20 free map asset IDs** and
**25/25 forest clones outside the walls and 0 cliff AABB overlaps** in `ForestRing`, with the six veins, nine cave props, three crew and 19
positional sounds still passing their exact checks. The v42 run exposed the **Quarry** with
**176 textured, anchored mesh models** covering **all 15 free map asset IDs**, a present **MineGate** and **Tunnel**, and **five invisible boundary
parts** (all collidable and anchored) whose **6.70-stud opening matches the stone arch**. It
found **three R6 crew characters** named Mica, Bram and Nell with **three Animators, nine
successfully loaded animation tracks and three nameplates**; all three roots stood on pavement,
none overlapped a cave prop or solid camp prop, **two held pickaxes and one lantern** were present, and the
**textured 3.20-stud Tool pickaxe** was built. Mica moved **10.15 studs** in the walk check. The
v38 work is intact: six veins, nine cave props covering all five IDs at 5.79 studs of vein
clearance, and 19 positional sounds at exact 6/6/6/1 with 19/19 loaded.

That is **server inspection, not a visual playtest**. The map framing, lighting, NPC animation
in a real viewport and held-item placement still need the Windows Studio capture in
[`visual-capture.md`](visual-capture.md).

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
