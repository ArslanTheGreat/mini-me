# Hidden Gems — the Glasswater Archipelago, World Atlas and Cinder Descent

An original mining-and-collection Roblox adventure built from `initiatives/hidden-gems.md` and
the World Atlas concept guide: **three linked territories**, the **three-tier Cinder Descent**,
**seven full-size island biomes**, an open **3,980 × 3,980 ocean**, a floating **Skyreach**,
**12 living gems**, three animated R6 crew NPCs, five expedition gates plus the quarry gate,
three pickaxe upgrade pads, six utility tools, **seven land/water/deep-sky vehicles**, **six species
of wildlife**, **21 sound cues**, nine CC0 low-poly cave props, a 25-clone CC0 forest ring and an
original 892-triangle Tideferry mesh. **v58** adds the continuous deep ocean, the volcano forge,
five original pickaxe meshes, dive survival, regional NPCs and the Abyssal Forge HUD.
The server owns every reward, gate and payout. One validated `RemoteEvent` exists for
player-selected card decks and card upgrades; it re-checks ownership and cost server-side.

**Crown Isle — the terraced sky crater** is a second sky island at **(−1150, 330, 0)**, radius
**340**, joined to Skyreach by an 18-stud bridge. Four grass terraces step down to a 130-stud
crater filled with a cloud sea; a market shelf on the west rim carries nine huts, four stalls
and a crane; a stone rim wall carries twenty cream banners. The image's empty crater centre is
now the mouth of the **Endless Descent**: a 27-stud platform under a timber headframe, reached
by a cloud bridge and four stair flights. Eight seams sit on the terraces and feed the normal
deposit path. The quarry has a **CROWN ISLE / TRAVEL** portal at `(-62, 0, 48)` and the Crown
landing returns to the quarry. Data is pure in `src/shared/CrownPlan.luau`; geometry is
`src/server/CrownIsle.luau`; the shape sheet is
[`assets/specs/crown-isle.md`](assets/specs/crown-isle.md). Seen in Studio Play (`8 seams,
147 trees, 2030 blocks`) and the crater drop landed on floor 1 at Y −146.3 with
`DescentFloor=1`. The portal prompts exist and are in range, but no input fired them in this
session. It is **not published**.

**Version 59.2 — Opaque loading page** replaces the live-world title screen. The first page is
now an authored poster: a bright indigo-to-cyan sky, a gold horizon, a cyan sea, eight rays
and a faceted teal-and-gold gem, with a ten-letter **HIDDEN GEMS** masthead and one research
card. A loading row owns the PLAY slot; the gold **PLAY** button is hidden and inactive until
`game:IsLoaded()`, the server's `workspace.WorldReady` flag and the player character exist.
The server sets the flag right after the world build, before the vehicle and wildlife loops;
a 2.4 s minimum and a 40 s timeout bound the wait, and the world is never visible behind the
page. The card
still reads the real **28 field notes**, **21 gem signatures** and **six marine bands** from the
same pure modules as the game, plus the player's live `CodexFound / CodexAll` progress. Four
research prompts rotate every five seconds. The page writes no attribute, fires no remote and
creates no reward. It honours `GuiService.ReducedMotionEnabled` by removing the shimmer,
shard burst, floating shards, button pulse and positional tweens; the loader snaps and PLAY
appears at its end state. The Hero / Turnaround / Exploded sheet is
[`assets/specs/start-screen.md`](assets/specs/start-screen.md); the cited research is
[`docs/start-screen-research.md`](../../docs/start-screen-research.md). The page was seen in
one Studio desktop viewport on 2026-12-09; the loading gate, ready PLAY and handoff are in
[`captures/splash/`](../../captures/splash/). The first 1:1 capture showed the CanvasGroups softening the title and card; the page now
uses plain frames and the ready frame is sharp
([`03-ready-1.jpg`](../../captures/splash/03-ready-1.jpg)). The card type is 14/13/16, the
subtitle 22 and the loader 14/12. The video review (yt-dlp, three TikTok frame sheets and the
YouTube thumbnails; the YouTube player itself is blocked) is in the research doc. The Edit
preview is fixed too: the open Studio place has a 10,171-part `StaticMap` (10,174 at the
preview save, saved as version 153); the current harbor is
[`03-saved-place-1.jpg`](../../captures/preview-fixed/03-saved-place-1.jpg). It is **not
published** (the live place is version **125**); the earlier live-world page is superseded.

**Version 59.3 — Pickaxe rebuild** replaces the flat slab and vertical fin with a forward
crescent. The pick point now lies on **−Z** (the swing plane), the blade tapers to 35%
thickness at the tips, and the handle runs from −2.28 to 1.00 with the hand at −0.35. The
runtime repaints the imported MeshParts so the wood wrap, steel edge, brass collar and tier
core survive Roblox's material import. The grip is **−18° pitch and −4° roll**, so the head
sits ahead of the hand. The five GLBs were rebuilt in Blender 4.5.14 LTS (320–504 triangles,
0.45–0.60 × 2.08 × 3.91 studs) and uploaded as approved Models; the new IDs are in
[`OriginalAssets.luau`](src/shared/OriginalAssets.luau). The primitive fallback uses the same
six-segment crescent, three grip bands and a front Neon core. The Blender hero/front/side/top
previews were inspected; no Roblox viewport has seen the new mesh or grip. The open Studio
place (version 153) and the live place (version 125) still carry the old pickaxe. The
references and decisions are in [`docs/pickaxe-research.md`](../../docs/pickaxe-research.md).

**Version 59 — Whole-World Asset Forge** is the current art-production pass, not a new live
build. It applies one shared process to **116 named visual assets in 10 families**: every gem,
card, Muse, creature, character, vehicle, tool, place and abyss structure has a Hero /
Turnaround / Exploded sheet and the seven-point numerical contract in
[`assets/specs/forge/INDEX.md`](assets/specs/forge/INDEX.md). **83 meshable assets** have
original Blender GLB and blend files in [`assets/original/world/`](assets/original/world/),
with **27,044 triangles** and a manifest. Each of the 21 gems and 8 structures has its own
dimensions, parts and silhouette. The runtime bridge tags the catalog-owned families and adds one thin
ring to every vein plus one catalog-coloured fauna fin; it does not change mining,
rewards, prompts or physics. The new meshes are not loaded by the runtime. A four-layer, 49-place coherence plan covers the surface,
Skyreach, deep ocean and Cinder Descent. See [`docs/world-forge.md`](../../docs/world-forge.md).
The new meshes are **not uploaded to Roblox** and no Studio viewport has seen the pass.

**Version 57 — Glasswater Archipelago** rebuilds the retired v54 frontier as **seven separate
860-stud islands** on a **1,440-stud ring** around the quarry harbor, with a **3,980 × 3,980**
Terrain ocean between them and **Skyreach** as an 860-stud floating island at Y 330. Every v54
biome builder is mounted on its own island; the old continuous ground is gone. Nine docks and
ten outposts connect the islands, and the garage gains the level-1, four-seat **Tideferry**
alongside the buggy, skiff, rig, sub and Sky Manta. Legacy Field Guide, wayfarer, mythical and
wildlife coordinates are mapped through `ArchipelagoLayout.place`, while Cinder Descent keeps
its original coordinates. A Future-lighting presentation pass adds bloom, warm colour grading,
sun rays, shallow depth of field, low clouds and soft shadows; seven walkable sand shores,
shore foam, irregular headlands and offshore skerries, a lowered lake pond, a reef boardwalk
and glass dome, 21 buoys, a harbor lighthouse and a 340-stud Skyreach waterfall make the water
and sky readable from the dock and the air. Landmark-aware scatter keeps the authored biome
centres and the meadow gate, camp and cairn clear of collidable trees. The operator notes are [`docs/frontier.md`](../../docs/frontier.md);
the authored sheet is [`assets/specs/frontier.md`](assets/specs/frontier.md); the public
trend inputs are in [`docs/trends.md`](../../docs/trends.md). v57.4 was live as **place version 73**; **v57.5 was live as place version 78**. The Open Cloud inspection
returned **ok=true** with `BuildVersion` **57**, seven land island folders plus Skyreach,
9 docks, 10 outposts, 432 Terrain water voxels, 54/54 readable vein bars, 197/197 positional
sounds, six vehicle blueprints and a four-seat Tideferry. No Studio viewport has seen the
islands, waterfall or ferry in motion.

**Version 57.5 — Original Tideferry mesh** is the first real modeling pass. The primitive ferry
is replaced by a project-owned low-poly ship: **892 triangles**, an 8.40 × 11.01 × 15.82-stud
silhouette, deck planks, a white canopy, mast, ivory main sail, pale jib, pennant, brass
lanterns and two cargo crates. It was authored in headless **Blender 4.5.14 LTS** from the
three-view, seven-landmark sheet [`assets/specs/tideferry.md`](assets/specs/tideferry.md), then
uploaded as approved Roblox `Model` **110614759292387**. Roblox imports the 13 materials as
**13 MeshParts**; the server scales, centres and welds all of them to the existing chassis and
keeps the primitive hull, bow, pontoons, canopy, rig and cargo as a fallback. Live place
version **78** loaded the asset as 13 MeshParts at **8.40 × 11.01 × 15.82**, reported the
garage preload as true, and passed an assembly probe: 13 parts, 13 welds, all 10 fallback
names hidden, collision-free. The v4 mesh rotates the bow onto Roblox LookVector (-Z), removes
the seat-blocking back glass, raises the stern cargo rack and removes the bow-rail crossbar;
both the object-level and triangle-level seat checks pass. The source, preview, GLB and provenance are in
[`assets/original/tideferry/`](assets/original/tideferry/); the reproduction recipe is
[`docs/modeling.md`](../../docs/modeling.md). No Studio viewport has seen the ship in motion.

**Version 58 — Abyssal Forge** is the v58 slice: the retired shallow ocean floor is replaced
by a continuous Terrain water column down to a **−1,080-stud abyssal seabed**, with six
ordered marine bands (**Sunlit Reef, Giant Kelp, Twilight Cliff, Sunken Ruins, Trench Wall,
Hydrothermal Vent**) and **12 marine seams** embedded in host rock. The open ocean also gains
an explorable **Volcano Island** at **(1650, 0, −1500)**: black-sand shield terraces, basalt
cliffs, obsidian spires, caldera lava, ash/ember particles, walkable lava-tube mouths, a forge
stair and the **Volcanic Forge** with **six Ignis seams**. Dive gear Mk I–IV is server-owned
(oxygen 75/130/185/240 s, rating 120/300/650/1,100 m, costs 0/450/1,800/4,500 gems), with an
ocean depth grade, layered underwater beds, a survival HUD, a radial tool wheel, a party
quick-bar, a depth minimap and eight regional NPCs with subtitle bubbles and randomised
comms-ping cues. Five separate original Blender pickaxes replace the placeholder silhouette.
The five approved Roblox models are **75290600801264**, **133631876670174**,
**119708386496791**, **96667199858487** and **130277032260092**; each imported Model is
scaled to **3.9 studs**, and all MeshParts are welded to the hidden handle. Auto-replace now
swaps a summoned vehicle without a blocking "already out" prompt. Schema 5 adds dive gear
and the marine/Ignis codex. The operator notes are not a visual claim: no Studio viewport,
clip or live multiplayer session was available. See [`docs/abyss.md`](../../docs/abyss.md)
and [`assets/specs/abyss.md`](assets/specs/abyss.md).

**Version 56 — Gem Muses** adds a relationship layer to the twelve living gems. Each Muse
has an authored title, six bond lines and a five-rank track earned by shattering veins
with her selected. A full-screen **Muse Gallery** shows all twelve portraits, locked
silhouettes, `points/next` counters and bond stars; a local **gem-spirit companion** appears
at Kindred, grows a halo at Luminary and a crown at Eternal. The gallery reads a separate
global album attribute, so a Muse found in another territory never looks locked, and narrow
or short viewports reflow to a two-column scroller instead of shrinking the whole modal. The choice
is server-owned, cosmetic and independent of the combat loadout, and persists in schema 4.
The asset-library pass is deliberately research-only for this slice: the cast reuses the
existing portraits and primitives, and no new external asset or upload was introduced. The operator notes are
[`docs/muses.md`](../../docs/muses.md); the authored sheet is
[`assets/specs/muses.md`](assets/specs/muses.md). The reusable **Build Brain** ledger is
[`brain/STATE.md`](../../brain/STATE.md). v56 was published as **place version 64**; the
current v57 build is the archipelago pass. No Studio viewport or mobile session has been
available.

**Version 55 — Living World** adds the persistence and story layer the frontier was missing:
**28 Field Guide discoveries** (22 built waystones, three wayfarer meetings and three mythical
sightings), **18 repeatable echo-wisp sites**, **three wayfarer NPCs** with branching dialogue
and server-validated quests, **three original mythical creatures** with deterministic orbits,
a full-screen **Field Guide** with quest tracker, and a **nine-step mining resonance** meter
that makes a steady pickaxe rhythm pay. Every reward, discovery and quest state is server-owned
and saved in schema 3. The v55 operator notes are [`docs/living-world.md`](../../docs/living-world.md);
the authored primitive sheet is [`assets/specs/living-world.md`](assets/specs/living-world.md).
No Studio viewport has been performed; v55's features are included in the live v56 place (version 64).

**Version 54** turns the Verdant Wilds into the **Amberdeep frontier**: 960 × 720 studs with
**nine biomes**, **51 walkable trail segments**, **14 mesas**, a swimmable **Glasswater Deeps**
basin filled with real Terrain water, a **Skyreach** layer at Y 80, and a continuous land route
from the quarry to Z 620. It adds the **Glasswing Sub** and **Sky Manta**, bringing the garage to
five server-owned machines with reef and sky outposts, plus **19 deterministic creatures** across
six species and an expanded client-shipped audio library for creatures, engines, reef water, forest
birds, canyon wind, frost wind, sky wind and Cinder breath. The v54 authored sheet is
[`assets/specs/frontier.md`](assets/specs/frontier.md); the operator notes are
[`docs/frontier.md`](../../docs/frontier.md). No Studio viewport or live v54 publish has been performed.

**Version 53** adds the **Cinder Descent**, a fourth landmark expedition rather than a fourth
Atlas roster. Three separated chambers — **Ember Shelf** (Y −40), **Glasswater Grotto**
(Y −300) and **Molten Abyssal Core** (Y −800) — each expose six seams and two grapple anchors
and connect through server-owned lift pads. The same pass adds the twelve **inspectable cards**
(levels 1–100, five fusion ranks, a rank-5 Transcendent display, three-card party with trail
followers), five pickaxe tiers, six utility tools, the Wilds Garage's three vehicles, R15 foot,
hand and steering IK, zone sound beds, hit-stop/flash camera punch and skippable cutscene cameras. No paid asset or imported UI asset was added. The 12-gem Atlas
collection and its three territories are unchanged. The authored 3D sheets are in
[`assets/specs/`](assets/specs/); no v53 live publish or viewport playtest has been performed.

**Version 52** adds the **Verdant Wilds**, a 480 x 320-stud walkable surface beyond the quarry's
new south arch. One connected trail network crosses five biomes — Gateway Meadow, Whispering Pines,
Sunken Lake, Redstone Canyon and Frost Ridge — with six extra crystal veins, a lakeside dock, a
forest shrine, a canyon arch and the Wayfarer's Cairn. A server-owned **seven-minute day/night
cycle** replaces the permanent night, and the held pickaxe now uses a near-vertical grip instead
of lying horizontally across the character. The 12-gem collection and all three territories are
unchanged. The v52 build was published as **place version 63**; v56 was published as **place
version 64**, and v57.4 was **place version 73**. **v57.5 is now live as place version 78**;
the live inspection returned **ok=true**; the evidence is recorded below.

## Discord progress

The project has a small Discord progress feed at
[`progress.json`](progress.json). It carries the current feature, nature and verification
notes; the bot reconciles its build and place versions with `Boot.luau` and the append-only
journal before posting. In `#roblox`, mention the bot with `progress`, `features` or `nature`
for a report, or use `!progress` when Discord's Message Content intent is enabled. A
supervised listener (`scripts/discord-service.sh`) announces feed changes without posting on
a timer.

The version 51 World Atlas build was published to the operator's private test experience as
**place version 57** on 2026-12-08. `BuildVersion` is **51** (the game build); 57 is Roblox's
upload counter, which increments on every publish. v51 connected the Amberdeep quarry in
**Verdant Reach** to the **Hollow Lanterns** cavern and the **Lost Meridian** ruins: level-gated
travel gates, a per-territory four-gem collection, six start veins per territory and a persistent
expedition atlas in the HUD. The server still pays only for the player's own swings on the
breaking hit.

Version 50, published on 2026-12-07, was the mining-feel pass. v50 makes mining click/tap-only: four-hit veins with HP bars, a real
three-variant tool swing plus Roblox's default slash animation, local trail/impact/highlight
feedback, and solid visible quarry walls so players stop walking through stone. The previous version 39 was the first Amberdeep publish; version 40 removed a floor-covering slab, lifted the modular tiles clear of the fallback floor and stopped the surface mine cart from fencing the processional path. Version 41 closed the gate perimeter to the real arch opening, moved Bram clear of the cave stone, and paved the trader market. Version 42 makes Nell a stationary market keeper clear of the canopy, crates and campfire, and restores the registry-owned pickaxe ID as a strict runtime assertion. Version 43 adds five free CC0 KayKit Forest Nature Pack models as a non-collidable ring outside the walls, for 20 unique map asset IDs and 25 forest clones. Version 7 was
the first slice; versions 10–12 added save safety, discovery, persistence and HUD polish;
versions 13–34 and 36–38 added a static floor, spawn and edit-view map so the place is never an
empty void, built the map before DataStore setup, explicitly auto-loaded the player character,
gave the player a real equipped pickaxe, added original vector portrait cards and a
first-discovery reveal, added the first Mica NPC, added Roblox-provided client-shipped sound
cues, and loaded five uploaded KayKit models as nine cave props. Version 18 appeared between
this repo's v17 and v19 and was not produced by this repo; close Studio without saving if it is
open. Version 35 appeared between v34 and v36; this repo's next published pass was v36. Version
36 was the first mesh pass; its inspector caught a `CFrame` bounds bug before any prop appeared;
v37 fixed it, and v38 added the layout-key warning. **v39** replaced the flat runtime cave with the free CC0 KayKit Amberdeep quarry, three
hand-built animated R6 crew characters and a mesh pickaxe.

**v57.5 live result (place version 78):** `ok=true`, `BuildVersion` **57**. All v57.4 world
checks stayed green, and the original Tideferry asset **110614759292387** loaded as **13
MeshParts** at **8.40 × 11.01 × 15.82** studs; the garage reported
`TideferryMeshLoaded=true`. A live assembly probe built the real ferry, counted **13 mesh
parts and 13 welds**, confirmed **all 10 fallback names were hidden** and every mesh part was
collision-free. The primitive fallback remains in source. This is still server inspection,
not a visual playtest; the hero and turnaround renders were checked separately in Blender.

**Historical v57.4 live result (place version 73):** `ok=true`, `BuildVersion` **57**, **54** veins with
**54/54** readable HP bars, a **3,980-stud** world, a **sail-bearing four-seat Tideferry**, **3**
meadow grazers, **54** island-vein outcrop pieces, **7** ground-detail folders, **4** tiled
seafloor pieces reaching **1,990** studs, and a **402-stud** Manta lane with keyboard,
gamepad and touch altitude buttons. The quarry plus the seven islands carry **24** veins (6 quarry +
18 island); the two expeditions add **12** and Cinder adds **18**. The server built **seven
land island folders plus Skyreach**, **9 docks**, **10 outposts**, **432** sampled Terrain
water voxels at the harbor, **7** island biome signs, a Wayfarer gate and cairn. The garage
exposes **15** vehicle prompts; the shared blueprint table has **six** vehicles and the ferry
is **water**, **four seats**. All **197 positional sounds** loaded at **65/66/55/3**, and
Mica walked **9.70 studs**. The coast check found **46** headland parts, **49** offshore
skerries and **8** walkable beaches; the lake water sits at **Y −0.09**, Skyreach reports
radius **430**, and the reef boardwalk and dome are present. The warm presentation is owned once by `Archipelago`: bloom
**0.62/30/1.12**, contrast **0.11**, saturation **0.08**, sun rays **0.08**, depth of field
**90** and clouds **0.38/0.42** all passed live. The Luau Execution task is not a running
server, so the live clock-advance check was skipped; this is server inspection, not a visual
playtest.

**Historical v56 live inspection (place version 64):** returned **ok=true** with `BuildVersion` **56**.
It found **50 veins** — **20** across the quarry and wilds (**6** quarry plus **14** wild),
**12** across the two expeditions and **18** in the Cinder Descent — with **50/50** readable
HP bars, **20/20** in the quarry-and-wilds and **6/6** in each expedition. The **nine**
surface biomes carry **14 wild veins** and **nine named biome signs**, plus the **WildsGate**
arch and **Wayfarer's Cairn**; **51 built trail segments** and **49 solid edge-cliff parts**
back the route. The quarry still has **199** textured anchored meshes across **all 20 map
IDs**, **25/25 forest clones**, **64 wall colliders**, three crew, nine cave props and all
five gates. All **181 positional sounds** loaded at exact **57/61/51/3**, and Mica walked
**9.66 studs**. The Luau Execution task is not a running server (`RunService:IsRunning=false`),
so the live clock-advance check was skipped; the static day/night phase, atmosphere and
**FogEnd 590.4** passed. This is server inspection and numeric checks, not a visual playtest:
no viewport has yet seen the wilds, the day/night transition, the Muse gallery or the pickaxe
in a character's hand.

**Historical v51 result:** the v51 live inspection (place version 57) returned **ok=true**; the
`BuildVersion` attribute was **51**. It found **18 veins** (**12** in the two expedition
territories, **6/6/6** readable HP bars), **five** expedition gates with **five** prompts and
signs, **two** expedition spawns and **three** upgrade pads. Exactly **one spawn is enabled** (the quarry); both expedition spawns are
disabled, so Roblox cannot pick a random start. Both expedition maps built: **45** solid parts in the cavern, **100** in
the ruins, including **24** stair parts, both stair tops, the north landing, the open overlook
entrance and the hazard line at **18**, below the walkable hall. The quarry still has **201
textured anchored meshes** across **all 20 free map IDs**, **25/25 forest clones** with **0 cliff
AABB overlaps**, **66** wall colliders, **eight** braces and **six** quarry vein bars. All **57
positional sounds** loaded at exact **18/18/18/3**; Mica moved **10.00 studs** in the walk check.
This is server inspection, not a visual playtest: no viewport has seen the swing arc, the stairs,
the hanging cluster or the travel prompts in motion.

**Historical v46 result:** the live inspection returned **ok=true**; the `BuildVersion` attribute
was **46**, matching
the published place. It found the Quarry with **201 textured, anchored
mesh models**, **all 20 free map asset IDs** and **25/25 forest clones** in the `ForestRing`
folder outside the walls with **0 cliff AABB overlaps**, plus the unchanged six veins, three crew, nine cave props and 19 positional
sounds. The earlier v42 inspection found **176 textured, anchored mesh models** covering
**all 15 free map asset IDs**, a present MineGate and Tunnel, **five
invisible collidable boundary parts** with a **6.70-stud physical opening matching the arch**,
and three R6 crew characters with **three Animators, nine successfully loaded animation tracks
and three nameplates**. All three crew roots stood on pavement and none overlapped a cave prop or a solid camp prop;
two carry pickaxes and Bram carries the lantern. The Tool took the **textured 3.20-stud mesh**
path, and Mica moved **10.15 studs** during the walk check. The original **nine cave props**
still cover all five v38 IDs with 5.79 studs of vein clearance, and the original **19 positional
sounds** are unchanged at exact 6/6/6/1 and **19/19 loaded**. This is server inspection, not a
visual playtest: no viewport has seen the framing, lighting or animation.

The version 38 published place booted successfully in the Open Cloud Luau inspector: static map, floor,
spawn, six veins, pickaxe pad, shared modules, pickaxe Tool factory, Mica's Humanoid/root,
**nine anchored, non-collidable, textured MeshPart props covering all five uploaded asset IDs**,
19 positional sound instances across four cue types with exact 6/6/6/1 counts and all 19 loaded,
plus the separate client-local discovery cue (20 instances and five cue types total), and
2.69–5.08 studs of travel across inspector runs with three vein strikes all asserted ok with no
Luau errors. All nine props were also grounded at nine distinct positions with at least 5.79
studs of centre clearance from every vein. v39 keeps all of that and adds **fifteen free KayKit
map models** (4-stud floors, 8-stud walls, 12-stud gate, tunnel braces, torches, camp props),
**three original R6 NPCs** (Mica, Bram, Nell) with default Roblox R6 animations, and a
**textured 3.2-stud mesh pickaxe** on the player's Tool. The v39 server inspection is recorded in
[`docs/free-assets.md`](../../docs/free-assets.md); the place is private and can be opened with
the operator's account at <https://www.roblox.com/games/10782124458>.

In the **Studio edit view** there is no player character until you press **Play**; that is
Roblox's editor behaviour, not a missing avatar. v38's static edit-view map still shows the
original title, six vein models, pickaxe pad, mine mouth, rails, paths, rim rocks and a static
preview of **Mica · Miner**, so the place is never an empty void. The v39 quarry, crew and mesh
pickaxe and the v43 forest ring are built on Play/join. The nine CC0 mesh props are runtime-only too. The interactive
prompts, particles, HUD, portrait cards, first-discovery reveal, cave props and the player's
equipped pickaxe are added on Play/join. The player's own avatar still only appears on Play/join;
the delayed `LoadCharacter` fallback in the server is a safety net, not a way to make an edit-view
avatar.

## The World Atlas

| Territory | Concept | Gate | Materials | Four living gems |
| --- | --- | --- | --- | --- |
| **Verdant Reach** — Amberdeep quarry | W01 green canyon / tutorial | Open | Quartz · Jasper · Copper · Iron | Mica, Sable, Cinder, Halcyon |
| **Hollow Lanterns** — bioluminescent cavern | W02 glowing cavern | Pickaxe Lv 3 | Calcite · Fluorite · Amethyst · Silver | Lumen, Vesper, Amara, Selene |
| **Lost Meridian** — ancient ruins / deep shaft | W03 ruined gate and shaft | Pickaxe Lv 6 | Garnet · Jade · Gold · Relic | Petra, Juno, Auric, Aster |

Each territory is a separate island in the same place. The quarry and the cavern are enclosed;
the ruins are open to the sky but bounded by ruined walls and a hazard line below the walkable
hall. The quarry's expedition gate sits west of the spawn plaza; the cavern and the ruins each
have a return gate and a gate onward. A gate is a server-owned pad: the prompt only identifies
the destination, and the server rechecks both the pickaxe level and the player's distance from
the pad before it moves a character. Arrivals are stamped into the save's
travel log, which fills the **EXPEDITION ATLAS** panel at the top right (`n/3` charted). The HUD
collection strip swaps to that territory's four gems, and a first arrival shows the territory's
name, subtitle and signature landmark.

The **Hollow Lanterns** route is arrival shelf → glowing stream → crystal gallery → ledge alcove →
still pool under the hanging cluster. The **Lost Meridian** route is ruined gate → shaft-overlook
balcony → bridge → east stair down into the excavation hall → west stair up to the north hall →
monumental sealed door. Falling from the bridge drops you into the excavation hall, not out of
the world; only clipping below the hall floor reaches the hazard line, which lifts you back to
the rim.

The concept guide's other five territories (Petrified Wilds, Drowned Vault, Cinderheart, Pale
Crater and Prism Below) are deliberately **not** built in v51. The three launch territories are
the complete playable atlas, and the atlas data is one pure module (`Atlas.luau`) so a future
territory is a data and map addition, not a rewrite of the travel rules.

## Concept art (not in-game screenshots)

These are original key-art illustrations made for this project. They are **concept art, not
captures** of the Roblox place: the in-game HUD portraits are separate procedural vector cards.
The actual player/Mica gameplay still requires the Windows Studio capture described in
[`docs/visual-capture.md`](../../docs/visual-capture.md).

![Mica swings a pickaxe at a mint crystal vein in the cavern](art/mica-mining-key-art.jpg)

| Mica · Common | Sable · Rare | Cinder · Epic | Halcyon · Legendary |
| --- | --- | --- | --- |
| [![Mica concept portrait](art/mica-portrait-thumb.jpg)](art/mica-portrait.jpg) | [![Sable concept portrait](art/sable-portrait-thumb.jpg)](art/sable-portrait.jpg) | [![Cinder concept portrait](art/cinder-portrait-thumb.jpg)](art/cinder-portrait.jpg) | [![Halcyon concept portrait](art/halcyon-portrait-thumb.jpg)](art/halcyon-portrait.jpg) |

[![Watch the concept teaser](art/concept-teaser-poster.jpg)](art/hidden-gems-concept-teaser.gif)

*[Watch the 5-second concept teaser](art/hidden-gems-concept-teaser.gif) (GIF, 2.5 MB) · concept art, not gameplay.* See
[`art/README.md`](art/README.md) and [`art/ART_PROMPTS.md`](art/ART_PROMPTS.md) for provenance,
prompts and the reproduction recipe.

Art files: the five full stills, four 256 px thumbnails, the teaser GIF, its poster,
`art/make_teaser.py` and `art/ART_PROMPTS.md`. Thumbnails link to the full-size pieces.

## The loop

1. Spawn by the crystal field. The pickaxe auto-equips; **click/tap** to swing it at the nearest
   glowing vein in range. The pickaxe swings in a three-variant local arc while the server
   plays Roblox's default tool slash on the character; there is no hold prompt on a vein.
2. Each swing cracks the vein and its HP bar drops. The hit that takes it to zero shatters it
   and pays the breaker for the swings they landed, scaled by their power; a fresh vein takes four. It
   regrows as a random rarity after 5–9 seconds.
3. The first time you find a gem, an original portrait card opens in the discovery reveal and
   the matching framed card in the HUD's **GEMS FOUND** row lights up. It auto-equips if it is
   stronger. The strip shows the four gems of the territory you are in, so Hollow Lanterns and
   Lost Meridian each have their own 0/4 collection.
4. Walk onto an expedition gate pad and hold the prompt to travel. **Hollow Lanterns** opens at
   pickaxe Lv 3 and **Lost Meridian** at Lv 6; the atlas panel marks the current territory, the
   gates you have opened, how many of the three you have charted and your total gems found out
   of twelve.
5. **Mica**, the mint-haired R6 miner, patrols the first seam and plays a real pickaxe slash on
a vein every few seconds, but leaves the last two cracks for you. **Bram** holds the gate with
his lantern and **Nell** walks the trader's route with a pickaxe. They demonstrate the loop;
only the player's own hits award the player gems.
6. Stand on any territory's pickaxe pad and hold **E** to buy the next level (40, 160, 360, …
   gems). Power is `pickaxe level × equipped gem power`, so every discovery speeds the loop up.
7. Find all twelve gems, four per territory, each with its own portrait: the quarry's **Mica**
   (Common), **Sable** (Rare), **Cinder** (Epic) and **Halcyon** (Legendary); the cavern's
   **Lumen**, **Vesper**, **Amara** and **Selene**; the ruins' **Petra**, **Juno**, **Auric**
   and **Aster**. Powers stay 1.25×/1.6×/2.1×/3.0× by rarity; later territories pay more.

## Sound

The mining loop is wired to Roblox-provided, client-shipped sounds for the pickaxe swing,
impact, vein break, first-discovery chime and pad purchase. They need no Creator Store asset ID
or upload quota. That is a code and server check, not a listening test; the mix still needs a
Windows Play session. The licence/provenance research, the v38 Resource Bits props and the v39
Amberdeep map/crew kit are in [`docs/free-assets.md`](../../docs/free-assets.md); the source
models, licences and checksums are in
[`assets/kaykit/resource-bits/`](assets/kaykit/resource-bits/),
[`assets/kaykit/dungeon-remastered/`](assets/kaykit/dungeon-remastered/) and
[`assets/kaykit/rpg-tools-bits/`](assets/kaykit/rpg-tools-bits/) and
[`assets/kaykit/forest-nature-pack/`](assets/kaykit/forest-nature-pack/).

Gems, pickaxe level, discoveries and the equipped gem persist in a DataStore
(`HiddenGems_v1`). The server saves on leave and every 90 seconds. If the save cannot be read
(two attempts), the session is still playable but **writes are disabled** for it, so a
transient DataStore failure cannot replace real progress with a fresh state; `Persistence.luau`
and its fake-store integration spec pin that behavior end to end.

## Files

| Path | What it owns |
| --- | --- |
| `src/shared/Atlas.luau` | Pure World Atlas: three territories, gate levels, materials and progress helpers. |
| `src/shared/Mining.luau` | Pure rarity table, three territory rosters, pickaxe ladder, power and reward math. |
| `src/shared/DayCycle.luau` | Pure seven-minute day/night curve: clock, brightness, ambient, fog and atmosphere keyframes. |
| `src/shared/WildsLayout.luau` | Pure Verdant Wilds trail/mesa plan; validates every branch joins the network and no rock cuts a path. |
| `src/shared/SkyLayout.luau` | Pure Skyreach dock/island/bridge/pine plan; validates bridge endpoints, island links and tree roots. |
| `src/shared/SaveRules.luau` | Pure save policy: never overwrite an unreadable save. |
| `src/shared/Persistence.luau` | Load/save with an injected store; retries, sanitizes and refuses unsafe writes. |
| `src/shared/PropAssets.luau` | The five uploaded v38 KayKit prop IDs and their target sizes. |
| `src/shared/SceneryAssets.luau` | The twenty-one uploaded CC0 map/tool/forest IDs and target sizes. |
| `src/shared/OriginalAssets.luau` | Original project-owned mesh IDs, display names and target sizes: the Tideferry and five Blender pickaxe tiers. |
| `src/shared/Abyss.luau` | Pure v58 Abyss data: six marine bands, four gear tiers, volcano, eight NPCs, structures and validation. |
| `src/shared/SoundAssets.luau` | The one cue table: Roblox-provided paths plus volume, speed and rolloff tuning. |
| `src/shared/Sfx.luau` | Pure factory: cue lookup and Sound property assignment from an injected constructor. |
| `src/shared/Configs.luau` | Shared build, save, mining, garage and card-modal constants. |
| `src/shared/Cards.luau` | Twelve cards: levels 1–100, fusion, weighted passives, leader actives and deck validation. |
| `src/shared/ToolCatalog.luau` | Five pickaxe tiers, six utility tools, deep requirement and server use cooldowns. |
| `src/shared/Deepworks.luau` | Three Cinder tiers, depth bands, local atmosphere values and soundscape mix. |
| `src/shared/Vehicles.luau` | Seven land/hover/water/sub/air machines, including the level-8 Bathysphere: unlock levels, speeds, clearance, cruise depth/height, seats and drive deadzone. |
| `src/shared/Wildlife.luau` | Pure six-species roster and deterministic orbit maths for nineteen ambient creatures. |
| `src/shared/Discoveries.luau` | 28-entry Field Guide catalogue, 22 waystones and 18 repeatable echo sites. |
| `src/shared/Wayfarers.luau` | Orin, Nia and Vael: data-driven dialogue trees and derived quest progress. |
| `src/shared/Mythicals.luau` | Three mythical creatures and their deterministic orbits, sight radii and headings. |
| `src/shared/IKMath.luau` | Pure foot clamp, look cone and IK weight smoothing. |
| `src/server/Main.server.luau` | Live-server entry point; requires the boot module. |
| `src/server/Boot.luau` | World, four-hit veins, pickaxe Tool, shop, player state, DataStore. A module so the cloud inspector can require the exact same startup path. |
| `src/server/WorldMap.luau` | The Amberdeep quarry: modular floors/walls/gate, tunnel, camp, rails, crystals, lighting dressing, and the new south opening. |
| `src/server/Wilds.luau` | The 960 x 720 Amberdeep frontier: nine biome fields, 51 trails, reef basin and dock, Ashen Reach, Mossback, Skyreach and fourteen surface veins. |
| `src/server/DayNight.luau` | Applies the pure cycle to Lighting and owns the live server loop. |
| `src/server/MapKit.luau` | Shared part/placement/arch/crystal helpers for the quarry, wilds and expedition maps. |
| `src/server/HollowLanterns.luau` | The bioluminescent cavern: shell, stream, pool, gallery, hanging landmark and ledges. |
| `src/server/LostMeridian.luau` | The ruined gate, shaft bridge, excavation hall, overlook and monumental sealed door. |
| `src/server/Characters.luau` | Three original R6 crew rigs, default R6 animation tracks, patrols, nameplates and held CC0 props. |
| `src/server/CinderCore.luau` | Ember Shelf, Glasswater Grotto and Molten Abyssal Core shells, six seams each, lifts and the dormant Warden. |
| `src/server/ToolFactory.luau` | Primitive-only drill, scanner, charge, grapple, lantern and flare Tools. |
| `src/server/VehicleBay.luau` | Wilds Garage plus reef/sky/deep outposts, hinged wheels, suspension, altitude/depth hold, auto-replace, server seat input and quick summon. |
| `src/server/AbyssWorld.luau` | Continuous deep water, six zoned shelves, volcano and Forge, seam hosts, air dome, research, elevator and summit stair. |
| `src/server/Survival.luau` | Server-owned oxygen, pressure, heat, dome/sub refill and hull-rating checks. |
| `src/server/RegionNPCs.luau` | Eight regional NPCs with prompts, shuffling subtitle lines, comms cues, head look-at and leg motion. |
| `src/server/CompanionMiners.luau` | Summoned leader miners that follow, mine, play a one-shot ring/beam summon, and recall without touching server rewards. |
| `src/server/Wildlife.luau` | Builds primitive creatures and applies the orbit, timed calls and server-owned ambience. |
| `src/server/LivingWorld.luau` | Builds waystones, wayfarers, mythicals and echo wisps; owns discovery scanning, dialogue validation and quest rewards. |
| `src/client/Main.client.luau` | HUD, hint and discovery toasts built in code, plus the v53 client starters, the v55 Field Guide/resonance modules and the v56 Muse gallery/bond banner. |
| `src/shared/Muses.luau` | Twelve authored Muse titles and lines, the 0–30 bond ladder, rank maths, global album ids and the packed attribute codec. Pure Luau. |
| `src/shared/MuseLayout.luau` | Pure wide/compact gallery geometry: modal bounds, close target, columns, rows and canvas height for any viewport. |
| `src/server/MuseSummon.luau` | Server-owned gem-girl summon driven by `MuseId`/`MuseData`; validates rank, replicates the follower, rank 3 halo and rank 5 crown. |
| `tests/Muses.spec.luau` | Muse roster, thresholds, clamping, global album, encoding and tamper checks. |
| `tests/MuseLayout.spec.luau` | Six-viewport matrix: phone, short landscape, small desktop and desktop bounds, close target and grid fit. |
| `src/client/FieldGuide.luau` | Guide modal, entry/quest/mythical lists, quest tracker, discovery reveals and dialogue panel. |
| `src/client/MiningRhythm.luau` | Nine-pip resonance meter driven by the server-owned MineChain attribute. |
| `src/client/PickaxeAnimator.luau` | Local three-variant swing arcs, trail/motes, impact flash, target highlight and whoosh. |
| `src/client/CardDeck.luau` | 4×3 collection grid, orbitable 3D card, party slots and leader active button. |
| `src/client/DepthAtmosphere.luau` | Cinder-only local fog/atmosphere easing; a no-op on the surface. |
| `src/client/CutsceneController.luau` | Skippable letterbox shots, camera collision, FOV and eased return. |
| `src/client/CharacterIK.luau` | R15 foot planting, tool/steering/lift hand IK and the 25-stud look cone. |
| `src/client/HitFeedback.luau` | Hit-stop, material-coloured camera punch, flash and impact glyph. |
| `src/client/PartyTrail.luau` | One local coloured trail per equipped card. |
| `src/client/ToolAnimator.luau` | Local grip poses and the drill loop. |
| `src/client/ZoneSoundscape.luau` | Client-local wind, drip and rumble beds by Cinder depth, plus ocean and sonar beds. |
| `src/client/AbyssHUD.luau` | Oxygen, pressure, heat, party, tool wheel, depth map, touch and quick-vehicle controls. |
| `src/client/AbyssAtmosphere.luau` | Local ocean fog and lighting grade driven by the server-owned zone. |
| `tests/Atlas.spec.luau` | Headless checks for territory order, gate levels, materials and all twelve gems. |
| `tests/DayCycle.spec.luau` | Headless checks for dawn/noon/dusk/night values, phase wrap and atmosphere ranges. |
| `tests/WildsLayout.spec.luau` | Checks all 35 trail segments connect and none intersects one of the eight mesas. |
| `tests/Mining.spec.luau` | Headless checks for the mining/roster functions. |
| `tests/SaveRules.spec.luau` | Headless checks for the no-overwrite save policy. |
| `tests/Persistence.spec.luau` | Fake-store integration: failed reads never write; recovery, clamping, schema-3 guide fields, schema-4 Muse bonds and schema-5 dive/codex fields work. |
| `tests/LivingWorld.spec.luau` | 28 discoveries, wayfarer quests, mythical orbits, echo sites and the 1–9 resonance chain. |
| `tests/Cards.spec.luau` | Card catalogue, level/fusion economy, deck validation and weighted party bonuses. |
| `tests/Tools.spec.luau` | Pickaxe ladder, tool unlocks, deep requirement and drill/charge/grapple tuning. |
| `tests/Deepworks.spec.luau` | Three ordered tiers, six seams and two anchors each, depth bands and atmosphere. |
| `tests/Vehicles.spec.luau` | Seven vehicle specs, garage unlock rules, Bathysphere depth and drive deadzone. |
| `tests/Abyss.spec.luau` | Six bands, twelve marine seams, six Ignis seams, gear and NPC validation. |
| `tests/Cutscenes.spec.luau` | Shot durations, FOV, easing and shake bounds for the three scenes. |
| `tests/Juice.spec.luau` | Hit-stop, shake, deterministic pitch, debris and flash bounds. |
| `assets/specs/` | Authored three-view, seven-point sheets for the Cinder Descent, tools, vehicles, Warden, card viewport and Gem Muses. |
| `assets/specs/tideferry.md` | Original Tideferry three-view, seven-landmark mesh contract and fallback rules. |
| `assets/specs/abyss.md` | v58 ocean, volcano, forge, survival and verification contract. |
| `assets/specs/pickaxe_starter_and_tiers.md` | Five-tier original pickaxe sheet and Blender upload contract. |
| `assets/original/pickaxes/` | Five Blender sources, GLBs, previews and approved upload metadata. |
| `assets/original/tideferry/` | Blender source, self-contained GLB, Cycles preview and approved upload metadata for the first original ship. |
| `scripts/blender/` | Headless Blender wrapper, Tideferry generator and reproducible source workflow. |
| `tests/PropAssets.spec.luau` | Headless checks for the five model IDs, unique keys and playable target sizes. |
| `tests/SceneryAssets.spec.luau` | Headless checks for all twenty-one model IDs, layout order and target sizes. |
| `tests/SoundAssets.spec.luau` | Headless checks for the five cue records and contract. |
| `tests/Sfx.spec.luau` | Fake-Sound checks for positional and client-local property assignment. |
| `assets/kaykit/resource-bits/` | CC0 source GLBs, glTF/bin originals, shared texture and licence. |
| `assets/kaykit/dungeon-remastered/` | CC0 modular quarry sources, licence, upstream notes and checksums. |
| `assets/kaykit/rpg-tools-bits/` | CC0 pickaxe/lantern/anvil sources, licence and checksums. |
| `assets/kaykit/forest-nature-pack/` | CC0 tree/rock/bush sources, embedded-texture GLBs, licence and checksums. |
| `default.project.json` | Rojo map: shared, server and client scripts, plus the static `FallbackFloor`/`FallbackSpawn` in Workspace. |

There is exactly one RemoteEvent: `HiddenGemsAction`, for the player-selected card deck,
card level/fusion actions, **v55 dialogue choices** and the **v56 Muse choice**. It
validates the action, card ownership, cost, fusion minimum, deck size, conversation node,
choice index, Muse discovery and current distance against the server's own state; there
is no client reward write. All other prompts
are server-side: three pickaxe shops, five expedition gates plus the quarry gate, four Cinder lifts plus the surface
return, the Warden prompt, three wayfarers and the Wilds Garage terminals. Each passes only
the player, and the server rechecks purchase distance/price, tier, vehicle level,
pickaxe-level requirement or quest progress.
Mining is click-only: the equipped Tool's `Activated` event is handled on the server, which
raycasts line of sight, checks range/facing, applies a hit, and pays only on the break. Travel
is also server-side: the client never chooses a destination coordinate or an unlock state.

## Check it

From the repository root (the toolchain lives in `.tools/`):

```bash
.tools/rojo build projects/hidden-gems/default.project.json -o "projects/hidden-gems/build/Hidden Gems.rbxlx"
.tools/luau-analyze --mode=strict projects/hidden-gems/src/shared projects/hidden-gems/tests
(cd projects/hidden-gems && for spec in tests/*.spec.luau; do ../../.tools/luau "$spec" || exit 1; done)
```

Or run the repository's own verifier, which does all three:

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, "scripts")
from lib import roblox
v = roblox.verify("projects/hidden-gems")
for r in v.results:
    print(r.tool, "ok" if r.ok else "FAILED")
print("all green" if v.ok else "failures above")
PY
```

## Inspect the published place

A build and a publish do not prove the live place boots. The Open Cloud Luau Execution API can
load the published place and run one task inside it. The place keeps startup in a module for
this reason: the task requires `ServerScriptService.Server.Boot` and gets the world, veins,
shop and any startup error, without Studio.

```bash
python3 scripts/roblox_inspect.py
```

The same `ROBLOX_API_KEY` needs the Luau Execution scopes
`universe.place.luau-execution-session:write` and `:read`; publish access alone returns
`403 Scope not authorized`. The diagnostic returns a structured `{ok, failures}` assertion; a
task that finishes `COMPLETE` without an assertion, with `ok=false`, or with any failure is a
failed inspection. A task does **not** auto-run the place's scripts and does not run physics,
so this is server inspection, not a playtest or a screenshot.

## What is not checked

The server and client call Roblox globals, so the strict headless checker only covers
`src/shared` and `tests`. This slice has **not been playedtested**: no Studio, no capture and no
visual verdict on the machine that built it. Feel, fun and DataStore behaviour in a live server
still need a Studio session or a published test. The static floor and spawn guarantee somewhere
to stand, not that the full map or HUD started. The nine cave props and fifteen map models are
proven to load, stay anchored and carry textures on the server; no one has seen their framing in
a viewport yet. The three R6 crew models are proven to exist with Animators and animation assets;
no one has seen them animate. The two expedition maps are proven by the live inspector to have
their gates, veins, landmarks, stairs and collision counts, but no viewport has seen the
cavern's hanging cluster, the ruins' shaft silhouette, the stairs in use or a travel prompt in
motion. The player's Tool is proven to take the textured mesh path; no one
has seen the held-item placement. Those are the Windows Studio checks in
[`docs/visual-capture.md`](../../docs/visual-capture.md).
