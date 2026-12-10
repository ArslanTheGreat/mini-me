Hidden Gems Overnight Autonomous Build & Upgrade Prompt (Master Spec)
Operational master specification and turnkey autonomous prompt engineered for overnight model runs targeting ArslanTheGreat/mini-me (projects/hidden-gems).

Section 1: Master Overnight Execution Prompt (Paste Straight Into Your Coding Model / Harness)
Paste the complete, untouched fenced code block below directly into your autonomous coding harness, container agent, or IDE execution loop.

# TASK: AUTONOMOUS OVERNIGHT EXPANSION & ARCHITECTURAL UPGRADE
Target Repository: ArslanTheGreat/mini-me
Target Subproject: projects/hidden-gems
Operational Mode: Autonomous, test-driven, self-verifying, continuous iteration loop.

## 0. AUTONOMOUS RUN GUARDRAILS & ENVIRONMENT RULES
- Pre-Flight Tooling & Environment Discovery:
  1. Run `git status` and `git log -n 10` to anchor the workspace baseline and identify active branches and recent commits.
  2. Inspect `.tools/`, `default.project.json`, `scripts/pipeline.py`, `scripts/roblox_build.py`, `scripts/lib/roblox.py`, and `scripts/playtest/` to verify available CLI tools and execution scripts.
  3. Probe available binary paths (`which rojo`, `which luau-analyze`, `which selene`, `which blender` or python `bpy`). If a tool is unavailable in the environment, fall back cleanly to Python/test verification scripts and document skipped tool calls honestly in the journal rather than hallucinating successful executions.
- Zero Unapproved Spending: Never invoke paid external APIs or cloud deployment commands requiring billing credentials outside sandbox boundaries. Comply strictly with `config/shield_rules.json`.
- Zero Unapproved Publishing: Keep all Roblox place generation and builds within Rojo project artifacts, Git branches, and local asset directories. Do not publish to live public Roblox place IDs without verification gates.
- Creative Inspiration vs. Original Work: Taking creative inspiration, pacing/layout concepts, animation feel, and creature archetypes from trending games, YouTube videos, and visual references is legitimate design inspiration, not infringement. However, every final asset, map, character, creature, animation, and code module must be an entirely original creation—never rip, duplicate, or re-upload copyrighted meshes, trademarked IP, or proprietary third-party assets.
- Atomic State Preservation: Every successful milestone loop must update `journal/ledger.db` and append a markdown summary entry into `journal/log.md`.
- Token & Context Discipline: Inspect module interfaces, ASTs, and targeted line ranges rather than dumping entire files repeatedly. Checkpoint each completed feature slice cleanly so long overnight loops never degrade.
- Tooling Requirements: Use strict Luau typing (`--!strict`). Validate all Luau code through `luau-analyze` and `selene` when installed. Validate project definitions via `rojo build default.project.json -o build/hidden-gems-nightly.rbxl`.
- Git Policy: Commit cleanly per module with descriptive conventional commits (e.g., `feat(caves): procedural multi-tier cavern generator`). Push commits upstream to `ArslanTheGreat/mini-me`.

## 1. REPOSITORY & SCOPE AUDIT
1. Read, inspect, and map all existing code and metadata:
   - `initiatives/hidden-gems.md`
   - `roblox_build.py` / `scripts/roblox_build.py`
   - `lib/roblox.py` / `scripts/lib/roblox.py`
   - `playtest/` / `scripts/playtest/`
   - `playbooks/roblox.md`
   - Existing Rojo configs, ReplicatedStorage shared modules, and ServerScriptService modules.
2. Fix, refactor, and replace placeholder items:
   - Delete and purge the ugly placeholder starter pickaxe completely (no blocky stick-with-a-bar fallback). Research top-rated Roblox mining simulator pickaxes for silhouette, wrapped handle grips, forged/beveled dual-head curves, rune/crystal core inlays, metallic PBR/MaterialVariant contrast, emissive edge trim, and trail/spark attachments. Author a dedicated 7-point numerical 3-view spec (`projects/hidden-gems/assets/specs/pickaxe_starter_and_tiers.md`), model it cleanly in Blender (`bpy`) with calibrated `Grip` / `ToolHandle` / `RightGripAttachment` CFrames and custom two-handed/one-handed swing + idle + strike animations, and wire in a full visual and stat progression across every tier (Starter Forged Pickaxe -> Hardened Steel -> Titanium -> Obsidian -> Void-Forged).
   - Refactor hardcoded values into centralized data configs (`ReplicatedStorage.Source.Configs.*`).
   - Clean up circular dependencies in Knit/Component frameworks or custom service singletons.

## 2. STRICT ORDER OF OPERATIONS (RESEARCH -> SPECS -> CORE SYSTEMS -> CONTENT -> QA)
Enforce an unbending pipeline order across all work packages:
1. Phase 1 - Deep Market & Technical Research Pass: Synthesize mechanics, write design docs, and update playbooks. Phase 2 (3D Specs) and Phase 4 (Implementation) remain hard-blocked until `toolbox/roblox-game-design.md` and `research/visual-inspiration-log.md` are fully populated with cited YouTube, image, Roblox, and GitHub evidence.
2. Phase 2 - 3D Design Specs: Author all 7-point numerical triplet specs in `projects/hidden-gems/assets/specs/*.md` before generating asset code.
3. Phase 3 - Core Architecture: Establish centralized configs, server-authoritative state management, profile stores, network bridges, and cleanup frameworks.
4. Phase 4 - World & Feature Expansion: Build caves, underwater marine biomes, tools, vehicles, submersibles, juice/cutscenes, IK rigs, and collectible card systems in atomic slices.
5. Phase 5 - Verification & Commit Loop: Static analysis, place builds, automated tests, ledger updates, and upstream pushes.

## 3. DEEP MARKET & TECHNICAL RESEARCH PASS (MANDATORY MULTI-SOURCE VISUAL, VIDEO & REPO GATE)
1. Mandatory Non-Skippable Online Visual, Video & Repo Research Gate: Authoring Phase 2 (3D Specs) and Phase 4 (Implementation) is strictly prohibited until active search, retrieval, inspection, and concrete analysis have been executed and logged across ALL of the following multi-source pillars:
   - Trending YouTube Videos & Roblox Dev Breakdowns: Search, inspect, and analyze trending YouTube videos, devlogs, and gameplay showcases across Roblox mining simulators, cave/abyssal ocean exploration games, volcano/boss RPGs, anime gacha/card collectors, custom R15/IK animation tutorials, and modern simulator HUD design. Extract concrete timestamps and structural observations on camera juice, particle emission curves, cave/ocean depth lighting transitions, NPC voice-line cadence/pacing, and responsive UI layouts.
   - Online Reference Images & Concept Art Galleries: Actively search and inspect reference images across every target asset category before writing its 7-point spec—specifically: (a) ornate forged pickaxes & heavy mining drills, (b) glowing cave crystal clusters, geodes & embedded ore seams, (c) medieval/fantasy mining guild towns, forges, shrines & underwater air-domes, (d) deep-sea coral reefs, kelp forests, trenches, hydrothermal vents & submersibles, (e) volcanic basalt cliffs, caldera lava rivers & Ignis formations, (f) stylized anime "Hidden Gems" character designs & holographic collectible stat cards, and (g) original subterranean/abyssal creatures & regional NPC outfits. Taking design cues, silhouettes, and lighting mood from references is legitimate creative inspiration; ensure all resulting 3D models and code remain completely original creations without ripping or cloning copyrighted assets.
   - Live Roblox Platform & Open GitHub Repositories: Inspect top-performing Roblox experiences (player counts, monetization/gamepass loops, progression pacing, retention hooks) and open-source Roblox GitHub repositories/frameworks (`Knit`, `ProfileService`/`DocumentService`, `Maid`/`Janitor`, `PartCache`, `ZonePlus`, `BridgeNet2`/`ByteNet`, `IKControl` rigs, raycast vehicle suspension chassis) so proven architectural patterns are directly leveraged rather than reinvented.
   - Mandatory Research Evidence Artifacts (`toolbox/roblox-game-design.md` & `research/visual-inspiration-log.md`): Write and commit a structured research dossier detailing at least 15-25 concrete cited YouTube videos, reference image queries/visual breakdowns, Roblox game analyses, and GitHub repos with specific design takeaways mapped directly to `projects/hidden-gems` before Phase 2 or Phase 4 is unlocked.
2. Formulate mechanics around:
   - Dynamic game loops (Mining -> Progression -> Bag Capacity -> Tool Tiering -> Zone Unlock -> Companion Summoning -> Underwater Exploration & Diving Upgrades).
   - Core juice paradigms (Visual impact frames, particle emission curves, directional shake).
   - Server memory optimization (spatial streaming, tagged instance pooling, client-side visual simulation).
3. Record research findings, formulas, and structural architectures into `toolbox/roblox-game-design.md` and update `playbooks/roblox.md` before coding.

## 4. SERVER AUTHORITY & EXPLOIT PREVENTION
1. Zero Client Trust: Enforce absolute server authority for all gameplay mutations:
   - Mining Hits: Client sends target node and timestamp; server validates tool range, cooldown/swing interval, line of sight, and tool damage before registering damage.
   - Gem Rolls & Economy Grants: Drop tables, item drops, currency, companion mining rewards, and bag inventory updates must be evaluated and awarded exclusively on the server.
   - Vehicles & Spawners: Validate terminal proximity and ownership on the server before creating or seating instances.
   - Card Progression: Card leveling, fusing, and loadout slot assignment must be strictly validated server-side against player profile stores.
   - Underwater Survival: Server-validated oxygen depletion rates, depth-pressure limits, and rebreather/gear tier checks.
2. Input Parity: Map all tools, interactions, and vehicles to work identically across PC (mouse/keyboard), Mobile (touch controls/dynamic thumbsticks), and Gamepad.
3. Memory & Lifecycle Hygiene: Use `Maid` or `Janitor` paradigms for connection cleanup, timer destructions, and transient visual instance pooling on player respawn or disconnect.

## 5. MASSIVE WORLD EXPANSION & MULTI-TIER CAVE SYSTEMS
1. Expand world dimensions beyond single-chunk test grounds. Establish massive, interconnected zones with smooth streaming enabled (`StreamingEnabled` with `TargetRadius` and `MinRadius` tuning).
2. Procedural & Static Multi-Tier Cave Network:
   - Tier 1: Overworld surface quarries and crystal bluffs.
   - Tier 2: Bioluminescent Subterranean Caverns (narrow squeeze corridors, descending shafts).
   - Tier 3: Molten Abyssal Core (high environmental heat hazard, magma crusts, high-rarity crystal geoids).
3. Deep Underwater Marine World & Abyssal Ocean Biome (ALL Water Across Map):
   - Continuous Bathymetric Ocean Depth Gradient: Enforce that ALL water across the entire map—never a single isolated or shallow water pocket—is part of a seamless, deep, continuous marine world. Every coastline drops off rapidly into already-deep water and grows progressively deeper the further players travel outward from land, transitioning continuously: Coastal Drop-Offs & Sunlit Coral Reefs -> Giant Kelp Forests -> Twilight Trench Cliffs -> Sunken Ruins & Shipwrecks -> Hydrothermal Vents -> Deep Abyssal Seafloor Caverns.
   - Mesmerizing Underwater Visuals & Depth-Tiered Marine Gems: Dynamic depth-based underwater color grading and transparency, sun god-rays, caustic lighting shaders, bioluminescent particle motes, and depth-gated marine gem types exclusive to each ocean depth layer (e.g., Sunlit Reef Pearls, Twilight Aquamarines, Trench Sapphires, Bioluminescent Abyssal Opals, Hydrothermal Core Gems) embedded flush into reef walls, sunken arches, and trench rock faces.
   - Survival & Traversal Mechanics: Server-validated oxygen/pressure systems, diving suit and rebreather tank progression, underwater swimming/propulsion physics, and custom vertical buoyancy handling.
   - Marine Mining Formations: Embedded surface-normal ore seams, shimmering pearl geodes, hydrothermal vent minerals, and bioluminescent abyssal crystals anchored flush into reef walls, submerged canyons, and trench cliffs.
   - Submerged Architecture: Sub-sea research outposts, underwater air-dome hubs, docking bays, and deep-sea elevator shafts.
4. Volcano Island & Volcanic Biome:
   - Massive explorable Volcano Island located across the open ocean, accessible via boat, hover-skiff, submersible, or bridge/portal progression.
   - Features black-sand basalt shores, towering jagged obsidian cliffs, flowing caldera lava rivers, an active volcanic summit crater, internal volcanic lava-tube cave tunnels, and a specialized Volcanic Forge Outpost.
   - Exclusive high-tier Volcanic/Ignis gems (e.g., Ignis Rubies, Magma Heart Diamonds, Obsidian Shards) embedded in basalt columns and volcanic vents, accompanied by dramatic dynamic volcanic ash and ember atmosphere transitions.
5. Surface & Subterranean Buildings & Hub Structures:
   - Embedded Ore Seams & Surface-Aligned Crystal Formations: Replace all random glowing crystal blocks scattered loosely on flat ground with naturally embedded, surface-aligned ore seams, crystal clusters, and geode veins anchored flush into cave walls, cavern ceilings/floors, cliff rock formations, and boulder outcrops (aligned dynamically via surface-normal raycasting so no mining nodes float or spawn arbitrarily on flat ground).
   - Populate overworld zones, underground tiers, and underwater biomes with functional, fully realized architectural hubs and interactive structures: Main Base Camp / Guild Town, Gem Refinery & Sell Foundry, Tool & Gear Forge, Summon Sanctuary / Card Shrine, Vehicle Garage & Hangar, Underwater Air-Dome Hubs, Submersible Docks, Underground Cave Outposts, and Elevator Stations.
   - Equip each building with readable architectural silhouettes, functional interiors/exteriors, proximity prompts/UI triggers for economy and crafting loops, and clear lighting landmarks guiding player navigation.
6. Implement environmental lighting transitions:
   - Tween `Lighting.Ambient`, `OutdoorAmbient`, `ColorShift_Top`, and `Atmosphere` density smoothly as the player descends below sea level (`Y < 0`, `Y < -250`, `Y < -750`).
   - Zone-specific soundscapes using layered audio groups (wind whistle, dripping water, deep tectonic rumbles, underwater muffled currents, whale calls, sonar pulses).
7. Traversal Landmarks: Carved rope bridges, luminous mushroom groves, ancient extraction elevators, glowing drop shafts, sunken shipwrecks, and abyssal thermal chimneys.
8. Ambient & Interactive World NPCs Everywhere with Randomized Voice Lines:
   - Populate every single region of the world—surface base camp/guild town, quarries, subterranean cave tiers, underwater air-dome hubs, sunken ruins, and Volcano Island outposts—with roaming, patrolling, and stationed NPCs (prospectors, guild scouts, deep-sea divers, forge smiths, lava-tube explorers, shrine keepers, and wandering travelers).
   - Each NPC must feature randomized spoken voice lines (synthesized/configured audio playback with randomized pitch/cadence + synchronized overhead speech bubble / dialogue UI subtitles) triggered both ambiently when players pass nearby and interactively on `ProximityPrompt` / click, with zone-aware banter, lore hints, rare gem tips, and rotating voice pools so lines never feel repetitive.

## 6. EXPANDED TOOL PROGRESSION SYSTEM
1. Move beyond the starter pickaxe into a modular progression architecture (`ToolController` / `ToolService`):
   - Tiered Pickaxes: Starter Forged Pickaxe, Hardened Steel, Titanium, Obsidian, Void-Forged. Each tier MUST have its own distinct custom Blender-modeled silhouette, glowing crystal/rune core, swing trail (`Trail` + `ParticleEmitter` sparks), custom swing/impact animation set, and calibrated grip CFrame—never reusing a generic blocky cylinder/box placeholder.
   - Heavy Drills & Jackhammers: Continuous hold-to-mine beam/drill hitbox with heat/fuel meters.
   - Seismic Gem Scanners: Directional audio-visual pulse pinging nearby rare veins through walls using dynamic highlights and UI billboards.
   - Blasting Charges & Dynamite: Deployable physics explosives with timed fuses, debris knockback, and cluster node destruction.
   - Underwater Diving & Marine Mining Gear: Hydro-Jet Plasma Cutters for marine ore nodes, Diving Suits & Rebreather Tanks (extending dive time and depth pressure thresholds), Sonar Pearl & Geode Scanners, and Underwater Harpoon / Grapple Guns for vertical trench scaling.
   - Utility Gear: Grappling hooks, spelunking ropes, high-candela lanterns, and flare launchers.
2. Ensure each tool defines:
   - Unique animations (Swing, Drill Loop, Detonator Plunge, Underwater Cut/Harvest).
   - Precise collision checks via spatial raycasting or `GetPartsInPart` hitboxes on the client, validated on the server.
   - Modular attribute tables (Damage, MineSpeed, AreaOfEffect, LuckBonus, Durability, DepthPressureRating).

## 7. VEHICLES FOR LARGE-WORLD TRAVERSAL & AUTO-REPLACE SPAWNER
1. Drivable Vehicles & Submersibles:
   - Off-road Mining Buggy: Fast four-wheel surface exploration vehicle with high clearance and spring suspension.
   - Cave Hover-Skiff: Low-friction cavern transport navigating molten lakes and hazard zones via vector forces.
   - Heavy Drill Rig: Armored slow-moving transport capable of breaking brittle rock barriers blocking cave tier gates.
   - Deep-Sea Submersibles / Bathyspheres: High-pressure marine submersibles equipped with forward searchlight beams, vertical ballast depth controls, aquatic propeller physics, and automated exterior sampling claws.
2. Architecture & Handling:
   - Custom physics controllers using `CylinderConstraint`, `SpringConstraint`, `VectorForce`, or physics raycast suspension (`RaycastSuspension` module).
   - Multiplatform input mapping (WASD on PC, dynamic thumbstick/touch buttons on Mobile, Thumbstick2 on Gamepad).
   - Vehicle Garages, Docks & Summon Terminals: Server-managed spawner stations with despawn cleanup timers when abandoned.
3. Seamless Vehicle Auto-Replace Spawn Rule:
   - Whenever a player buys, summons, or spawns a new vehicle or submersible from any garage terminal, dock, or quick-summon button, the server MUST automatically destroy/despawn their previous active vehicle immediately, spawn the new vehicle, and seat the player—with ZERO blocking prompts like "You already have a vehicle out."

## 8. TACTILE JUICE, COMBAT/MINING FEEDBACK & CUTSCENES
1. Feedback Systems:
   - Hit Impact: Directional sparks, rock chunks (`PartCache` or fast visual debris emitters), flash materials (Neon flash for 0.05s).
   - Feel: Hit-stop micro-pauses (freezing tool animation for 20ms on hit), procedural camera impulse/shake scaled by tool power.
   - Dynamic Lighting: Spatially tracked point lights created on strike that fade out over 0.15s.
   - Sound: Material-dependent hit sounds (Stone, Gem, Metal, Volcanic Glass) with randomized pitch (0.9 to 1.1).
2. Cinematic Cutscene Engine:
   - Implement the standardized Shot-by-Shot Cutscene Framework (`CutsceneService` & `CutsceneController`).
   - Boss entries (e.g., Lava Golem emergence, Abyssal Leviathan awakening), zone discoveries, and legendary gem finds.
   - Central config table per cutscene, FOV punch animations, HUD hide/restore routines, character movement freeze, and first-viewing skip flags.

## 9. BLENDER-FIRST SPEC-DRIVEN 3D ASSET PIPELINE (3-VIEW TRIPLET SPEC)
1. Blender-First Modeling of EVERY Visual Element:
   - Every single 3D aspect of the game must be modeled directly using Blender (`bpy` headless Python scripts) following the 3-View Triplet + 7-Point Numerical Spec rules, then exported cleanly (`.fbx`/`.obj` or Rojo/Luau procedural part-assembly equivalents) into `projects/hidden-gems/assets/models/` and wired into the Rojo place file.
   - Research trending Roblox mining, underwater exploration, and anime-collector games on YouTube and reference imagery first, extract visual inspiration, write the 7-point spec in `projects/hidden-gems/assets/specs/*.md`, and model EVERYTHING. Leveraging external visual cues, environmental pacing, architectural silhouettes, and creature archetypes from references is encouraged design inspiration—not copyright violation—provided all resulting 3D models, maps, buildings, creatures, girls, animations, and rigs are built from scratch as original works without ripping, cloning, or infringing upon proprietary meshes or trademarked assets:
     * The maps themselves: surface biomes, rock formations, cave arches, crystals, bridges, extraction elevators, props, continuous deep bathymetric ocean terrain, multi-tiered coral reefs, giant kelp forests, abyssal trenches, sunken temples, shipwrecks, and the massive Volcano Island (basalt cliffs, caldera crater, lava-tube tunnels, and obsidian spires).
     * All Buildings, Outposts & Interactive Structures: model complete architectural sets including the main guild town hall, gem refinery/sell foundry, tool forge, card summon shrine, vehicle garages, underground mining outposts, underwater air-dome bases, research stations, submarine docks, elevator stations, Volcanic Forge Outposts, and structural props—analyzing scale, interior circulation, roofline/facade treatments, and interaction zones from reference games and research before scripting in Blender.
     * Land, Water & Sky: custom sculpted terrain/landforms, stylized water shaders/basins/underground rivers/magma pools, deep-sea water volumes, underwater caustics/god-rays, and custom skyboxes/atmospheres/lighting presets per zone, cave tier, and ocean depth level.
     * Original Creatures, Cave Fauna & Marine Life: invent and model original subterranean and biome creatures (e.g., Crystal Beetles, Magma Wyrms, Lumina Wisps, Stone Golems) as well as deep-sea marine fauna (e.g., Leviathan Rays, Bioluminescent Jellyfish, Trench Anglers, Coral Guardians) with distinct silhouettes, patrol/idle behaviors, and animations.
     * All World NPCs & Biome Outfits: model complete rosters of regional NPCs and character outfits (prospectors, guild scouts, deep-sea divers in dive helmets/rebreathers, forge smiths, lava-tube explorers in volcanic heat-suits, shrine keepers, and wandering travelers) from 3-view specs in Blender, giving each archetype distinct silhouettes, stylized proportions, gear backpacks, tools, and textured accessories.
     * The "Hidden Gems" Girls (3D Character Models): model distinct, original stylized anime/fantasy Hidden Gem girl characters (for both their 3D card viewport avatars and their live in-world summoned follower/miner rigs).
     * All Tools, Vehicles & Submersibles: model every pickaxe, drill, scanner, explosive, underwater hydro-plasma cutter, diving gear, utility item, buggy, hover-skiff, drill rig, and deep-sea submersible from its 3-view numerical spec.
     * All Ore Nodes, Crystal Clusters, Rock Formations, Volcanic & Marine Minerals: replace basic glowing crystal blocks on the ground with custom Blender-modeled multi-faceted crystal clusters, embedded ore veins, cracked geodes, sculpted rock formations/outcrops, hydrothermal vents, exclusive volcanic gem formations (Ignis Rubies, Obsidian Shards, Magma Heart Diamonds), and map-wide depth-tiered marine minerals (Sunlit Reef Pearls, Twilight Aquamarines, Trench Sapphires, Bioluminescent Abyssal Opals, Hydrothermal Core Gems) anchored flush into cave walls, cliff rock formations, reef structures, and trench rock faces using surface-normal orientation.
2. Complete 7-Point Numerical Build Specification:
   - 1. Overview & Dimensions (Studs X/Y/Z).
   - 2. Proportions % (Breakdown of core base, armatures, functional tips).
   - 3. Complete Parts List with exact piece counts.
   - 4. Color Palette with exact Hex codes.
   - 5. Glow / Emissive Parts (SurfaceLights, Neon transparency, ParticleEmitters).
   - 6. Moving / Articulated Parts (Hinges, Motors, Pivots).
   - 7. Conflict Resolution Rule (Hero View takes precedence).
3. Compile all specifications into `projects/hidden-gems/assets/specs/*.md` before building Blender Python scripts or Luau construction scripts.

## 10. INVERSE KINEMATICS (IK) RIGGING & CUSTOM ANIMATION PIPELINE
1. Upgrade character controllers using Roblox native `IKControl`:
   - Foot Placement System: Downward raycasting per foot to detect surface normals and heights, updating LeftFoot/RightFoot IK targets so characters stand realistically on jagged cave floors, boulders, and steep inclines.
   - Dynamic Look-At Tracking: Head and upper torso smoothly look toward interactable points of interest, rare gems, and NPCs within a 25-stud cone using `IKControl.Type = Enum.IKControlType.LookAt`.
   - Tool & Steering Interaction: Hand IK reaching out to grip tool handles, mining buggy steering wheels, and cave elevator switches.
2. Custom Animation Modeling & Rigging:
   - Model/author custom keyframe animations (using Blender/keyframe pose generation + two-pass `TweenService`/Motor6D damping + Roblox native `IKControl`) for player mining swings, drill recoil, vehicle driving/steering, creature idle/walk/attack loops, world NPC idle/talking/gesturing/working routines synced to voice lines, and summoned Hidden Gem girl mining/following animations—so every entity moves naturally rather than using stiff default poses.

## 11. INTERACTIVE & SUMMONABLE "HIDDEN GEMS" GIRLS (3D CARDS & LIVE MINERS)
1. Dual Card & Live In-World Companion Architecture:
   - Every Hidden Gem girl functions as BOTH an inspectable 3D Collectible Card AND physically summonable into the live 3D world alongside the player.
   - Inspection Modal: Inspect collected gems/characters as rendered 3D cards with holographic tilt shaders (using GUI mouse-position parallax and dynamic viewport lighting).
   - Complete Card Stats: Mining Power, Luck / Drop Multiplier, Stamina / Movement Speed, Elemental Affinity (Prismatic, Volcanic, Cryo, Abyssal, Verdant), Rarity Tier (Common to Transcendent).
   - Progression: Card leveling, card fusing, passive aura bonuses, and active mining bursts.
   - Team Loadout Slots: Active party deck (Equip up to 3 Hidden Gem cards to combine stat bonuses and visual trail followers).
2. Live In-World Autonomous Miner Behavior:
   - When equipped/summoned, each girl spawns in-world with her own modeled 3D rig, follows the player smoothly (with `IKControl` foot placement and look-at), automatically targets and mines nearby ore/gem nodes using her elemental mining power/abilities, triggers elemental mining VFX/sparks, and feeds mined gems/bonuses directly into the player's server-validated inventory.
3. Data Storage: Serialize cards cleanly into user profile stores with schema versioning and rollback protection.

## 12. OVERHAULED, GAME-INSPIRED HUD & UI/UX
1. Modern Simulator/RPG Layout Hierarchy:
   - Research top-performing modern Roblox simulators, RPGs, and anime collectors (clean visual hierarchy, high-contrast rarity badges, compact layout).
   - Radial & hotbar tool selector wheel with keybind/touch support.
   - Compact telemetry bar displaying currency, bag capacity, current depth (Y-level), environmental heat/hazard meter, and an Oxygen / Dive Pressure gauge.
   - Summon party quick-bar showing equipped Hidden Gem girls with live cooldowns and quick-summon/recall toggles.
   - Dynamic minimap / cave-depth indicator tracking nearby veins and landmarks.
   - Quick-access vehicle and submersible summon button triggering seamless auto-replacement.
   - Responsive design scaling seamlessly across Mobile, Tablet, Desktop, and Gamepad viewports.

## 13. CONTINUOUS ITERATION & LIVE VISUAL VERIFICATION LOOP
Execute the overnight loop systematically:
1. Write modular code (`.luau`), Blender Python generation scripts (`bpy`), and asset models inside `projects/hidden-gems/`.
2. Run static analysis:
   - `selene src/`
   - `luau-analyze --strict --definitions=luau_defs/ src/`
3. Verify Rojo project build:
   - `rojo build default.project.json -o build/hidden-gems-nightly.rbxl`
4. Run automated test suites:
   - Execute internal playtest test runners (`playtest/run_tests.py` or Jest/TestEZ Luau suites).
5. Live Visual Clip & Screenshot Verification Loop:
   - Verify not only via static code analysis and unit tests, but also through the live visual capture loop in `scripts/playtest/` (Studio MCP client / Windows capture harness producing live screenshots and video clips + `review.json` / vision check).
   - Visually detect and fix broken geometry, floating parts, clipped cameras, broken animations, or overlapping HUD elements overnight.
6. Self-Correction Gate:
   - If a compile, test, or visual review error occurs, isolate the offending file, inspect lines, fix root causes, and re-run.
7. Commit & Ledger:
   - Record cycle details into `journal/ledger.db`.
   - Add status reports to `journal/log.md`.
   - Push completed branches and master commits to `ArslanTheGreat/mini-me`.
8. Morning Digest: Output a comprehensive morning summary documenting new features, architecture trees, test coverage, and playtest verification results.

## 14. CONCRETE ACCEPTANCE RUBRIC ("DONE MEANS")
A nightly run is only complete when ALL of the following criteria are satisfied:
0. Multi-Source Research Dossier Verification: Mandatory research gate completed with at least 15-25 concrete cited YouTube videos, image reference breakdowns, Roblox game teardowns, and GitHub repo analyses logged into `toolbox/roblox-game-design.md` and `research/visual-inspiration-log.md` prior to any 3D spec authoring or code implementation.
1. Starter & Tiered Pickaxe Overhaul: Placeholder blocky pickaxe completely purged and replaced with a custom Blender-modeled, research-backed forged pickaxe (wrapped grip, beveled curved head, crystal core inlay, swing trail, custom swing/strike animations, and calibrated Grip/ToolHandle CFrames), verified visually via screenshot/clip capture.
2. World Expansion, Map-Wide Continuous Ocean & Volcano Island: Multi-zone overworld connected to 3 distinct subterranean cave tiers, a continuous bathymetric deep ocean across the entire map (rapidly dropping off coastline into deep water and deepening further from land with reefs, kelp forests, trenches, hydrothermal vents, abyssal seafloor, and depth-tiered marine gems), and a massive open-ocean Volcano Island (basalt shores, obsidian cliffs, lava rivers, caldera crater, lava-tube caves, Volcanic Forge, and exclusive Ignis gems) with dynamic atmospheric transitions and layered soundscapes.
3. Tool, Vehicle & Submersible Suites: Full tool roster including underwater diving/mining gear (Hydro-Jet Cutters, Rebreathers, Sonar Scanners) along with drivable vehicles and Deep-Sea Submersibles deployed with cross-platform PC/Mobile/Gamepad controls and seamless auto-replace spawning.
4. Tactile Juice & Cutscenes: Hit-stop micro-pauses, debris particles, dynamic strike lights, screen shake, and server-triggered/client-rendered cutscenes fully functional.
5. Blender-First 3D Pipeline: All visual elements (maps, buildings/outposts, air-domes, land/water/sky, embedded crystal clusters/ore veins/marine pearl formations, creatures, marine fauna, world NPCs and outfit variants, girls, vehicles, submersibles, tools) modeled via Blender/3-view triplet specs.
6. IK & Custom Animation Rigging: R15 `IKControl` foot surface placement, dynamic head look-at tracking, and custom keyframed animations for player, creatures, marine life, vehicles, and girls.
7. Ambient & Interactive World NPCs with Randomized Voice Lines: Regional NPCs deployed across all surface, subterranean cave, underwater, and volcanic biomes with randomized voice lines/dialogue audio + UI speech bubbles, interactive prompts, terrain IK foot placement, player head look-at tracking, and talking/working animation loops.
8. Dual 3D Cards & Live Summonable Girl Miners: Interactive 3D inspectable cards and live in-world companion miners deployed.
9. Overhauled HUD & UI/UX: Polished, responsive layout with radial tool selector, telemetry bar with Oxygen/Pressure indicator, summon party quick-bar, and minimap.
10. Server Authority & Exploit Gates: All mining hits, drop tables, currency grants, companion rolls, and vehicle/submersible spawns validated server-side with clean `Maid` lifecycle teardown.
11. Verification & Commit Hygiene: All Luau code cleanly passes static analysis, Rojo build verification, automated test suites, and live visual capture checks (screenshots/clips); entries are appended to `journal/ledger.db` and `journal/log.md`, and commits are pushed to `ArslanTheGreat/mini-me`.
Section 2: Reference Frameworks & Prompt Templates Included in This Spec
These standardized, model-neutral reference templates provide the precise rules and patterns required during execution.

1. Inverse Kinematics (IK) Animation Upgrade Reference
Apply native Roblox IKControl instances to standard R15 character models to replace static animation poses with reactive, physics-aligned body movement.

Core Architecture & IK Types

Character (Model)
├── Humanoid
├── HumanoidRootPart
└── AnimationController / IKManager (Script)
    ├── IK_Foot_Left (IKControl -> EndEffector: LeftFoot, Target: Attachment)
    ├── IK_Foot_Right (IKControl -> EndEffector: RightFoot, Target: Attachment)
    ├── IK_Head_Look (IKControl -> EndEffector: Head, Target: Attachment)
    └── IK_Hand_Grab (IKControl -> EndEffector: RightHand, Target: Attachment)

Module Blueprint: Dynamic Character IK Controller

--!strict
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local LocalPlayer = Players.LocalPlayer
local Character = LocalPlayer.Character or LocalPlayer.CharacterAdded:Wait()
local Humanoid = Character:WaitForChild("Humanoid") :: Humanoid
local RootPart = Character:WaitForChild("HumanoidRootPart") :: BasePart
local LeftFoot = Character:WaitForChild("LeftFoot") :: BasePart
local RightFoot = Character:WaitForChild("RightFoot") :: BasePart
local Head = Character:WaitForChild("Head") :: BasePart

-- Attachments and IKControls setup
local function createIK(name: string, ikType: Enum.IKControlType, endEffector: BasePart, chainRoot: BasePart): (IKControl, Attachment)
    local targetAttachment = Instance.new("Attachment")
    targetAttachment.Name = name .. "_TargetAttachment"
    targetAttachment.Parent = Workspace.Terrain

    local ikControl = Instance.new("IKControl")
    ikControl.Name = name
    ikControl.Type = ikType
    ikControl.EndEffector = endEffector
    ikControl.ChainRoot = chainRoot
    ikControl.Target = targetAttachment
    ikControl.SmoothTime = 0.1
    ikControl.Weight = 1
    ikControl.Parent = Character:WaitForChild("Humanoid")

    return ikControl, targetAttachment
end

local ikLeftFoot, leftFootTarget = createIK("LeftFootIK", Enum.IKControlType.Position, LeftFoot, Character:WaitForChild("LeftUpperLeg") :: BasePart)
local ikRightFoot, rightFootTarget = createIK("RightFootIK", Enum.IKControlType.Position, RightFoot, Character:WaitForChild("RightUpperLeg") :: BasePart)
local ikLookAt, lookAtTarget = createIK("LookAtIK", Enum.IKControlType.LookAt, Head, Character:WaitForChild("UpperTorso") :: BasePart)

-- Raycast Configuration
local raycastParams = RaycastParams.new()
raycastParams.FilterType = Enum.RaycastFilterType.Exclude
raycastParams.FilterDescendantsInstances = {Character}
raycastParams.IgnoreWater = true

local RAY_DOWN_OFFSET = Vector3.new(0, 3.5, 0)
local RAY_DISTANCE = 5.0
local FOOT_VERTICAL_OFFSET = 1.05

RunService.RenderStepped:Connect(function(deltaTime: number)
    if Humanoid.Health <= 0 then return end

    -- 1. FOOT PLACEMENT (Left & Right)
    for _, legData in ipairs({
        {part = LeftFoot, target = leftFootTarget, ik = ikLeftFoot},
        {part = RightFoot, target = rightFootTarget, ik = ikRightFoot}
    }) do
        local origin = legData.part.Position + Vector3.new(0, 1.5, 0)
        local result = Workspace:Raycast(origin, Vector3.new(0, -RAY_DISTANCE, 0), raycastParams)
        if result then
            local hitPoint = result.Position + Vector3.new(0, FOOT_VERTICAL_OFFSET, 0)
            legData.target.WorldPosition = hitPoint
            legData.ik.Weight = 0.95
        else
            legData.ik.Weight = 0
        end
    end

    -- 2. DYNAMIC LOOK-AT TARGETING
    local lookTargetPos = nil
    local closestDist = 28
    local cameraCFrame = Workspace.CurrentCamera.CFrame

    -- Find candidate interest node (Gems, Nodes, NPCs)
    local gemFolder = Workspace:FindFirstChild("ActiveOreNodes")
    if gemFolder then
        for _, node: Instance in ipairs(gemFolder:GetChildren()) do
            if node:IsA("BasePart") then
                local toNode = (node.Position - Head.Position)
                local forward = Head.CFrame.LookVector
                local angle = math.deg(math.acos(forward:Dot(toNode.Unit)))
                local dist = toNode.Magnitude
                if dist < closestDist and angle < 75 then
                    closestDist = dist
                    lookTargetPos = node.Position
                end
            end
        end
    end

    if lookTargetPos then
        lookAtTarget.WorldPosition = lookTargetPos
        ikLookAt.Weight = 0.85
    else
        -- Default to camera forward target
        lookAtTarget.WorldPosition = Head.Position + (cameraCFrame.LookVector * 15)
        ikLookAt.Weight = 0.35
    end
end)

2. Roblox Cutscene Prompt Template & Lava Golem Reference
Standard template and reference configuration for cinematic sequences.

Master Cutscene Generation Template

# CUTSCENE PRODUCTION BLUEPRINT
## 1. THE MOMENT
- Scene Trigger: [e.g., Player steps onto Zone 3 Abyssal Gateway / Interacts with Boss Altar]
- Purpose: [Introduce major threat / reveal discovery / landmark entrance]
- Duration: [Total run time in seconds, e.g., 6.5s]
- Location: [Exact coordinate space / relative node]

## 2. THE SHOTS
- Shot 1:
  - Duration: [X.X seconds]
  - Camera Start: [CFrame or Relative Position]
  - Camera End: [CFrame or Relative Position]
  - Focus Target: [Instance / Part]
  - Camera Movement / Easing: [Linear / Quad / Cubic / Out / InOut]
  - FOV: [Start FOV -> End FOV, punch timing]
- Shot 2:
  - Duration: [X.X seconds]
  - Camera Start: [CFrame]
  - Camera End: [CFrame]
  - Focus Target: [Instance / Part]
  - Camera Movement: [Easing style]
  - FOV: [Start FOV -> End FOV]
- Shot N:
  - [...]

## 3. CAMERA RULES
- Collision Safety: Camera raycasts against world geometry to prevent clipping inside cave walls.
- Transition: Smooth interpolation via TweenService; zero harsh teleport snaps.
- Safe Area & Viewport: All subjects centered within mobile 16:9 and 4:3 safe bounds.

## 4. EFFECTS AND SOUND
- Particles: [Keyframe-timed particle emitters, debris bursts, smoke plumes]
- Lighting Shifts: [Temporary atmosphere tint, depth of field adjustment, brightness flash]
- SFX: [Asset IDs or sound roles, trigger times, volume ramp, reverb switches]
- Screen Shake: [Decay rate, frequency, magnitude, trigger timestamp]

## 5. PLAYER EXPERIENCE
- Controls: Freeze player physics & disable movement input cleanly on start.
- Interface: Animate HUD fade out (CanvasGroup.Alpha or transparency loop); restore post-cutscene.
- Skip Logic: Skip prompt appears if player has already viewed scene; immediately cuts to end state.
- Return to Player: Final shot eases back to standard player camera angle over 0.6 seconds.

## 6. HOW TO BUILD IT
- Centralized Data Table: All shot details structured in a typed Luau dictionary.
- Client/Server Division: Server fires an un-replicated RemoteEvent to the trigger player (or nearby cluster); client executes all camera tweens locally.
- Cleanup: Ensure absolute destruction of transient cams, connection disconnections, and reset of Lighting properties via Metatables/Maid.

## 7. VERIFICATION
- Test run on 60 FPS desktop and simulated 30 FPS mobile viewport.
- Verify camera does not clip through terrain.
- Verify controls reliably restore even if cutscene is interrupted or aborted.

Reference Implementation: Lava Golem Boss Intro Sequence

--!strict
-- CutsceneData_LavaGolem.luau

export type ShotConfig = {
    duration: number,
    startCFrame: CFrame,
    endCFrame: CFrame,
    startFOV: number,
    endFOV: number,
    easingStyle: Enum.EasingStyle,
    easingDirection: Enum.EasingDirection,
    onStart: (() -> ())?,
}

export type CutsceneConfig = {
    id: string,
    skippable: boolean,
    shots: { ShotConfig },
}

local LavaGolemScene: CutsceneConfig = {
    id = "BossIntro_LavaGolem",
    skippable = true,
    shots = {
        -- Shot 1: Wide establishing shot of the boiling magma chasm
        {
            duration = 2.5,
            startCFrame = CFrame.lookAt(Vector3.new(240, -680, 520), Vector3.new(240, -710, 420)),
            endCFrame = CFrame.lookAt(Vector3.new(240, -685, 490), Vector3.new(240, -710, 420)),
            startFOV = 70,
            endFOV = 65,
            easingStyle = Enum.EasingStyle.Quad,
            easingDirection = Enum.EasingDirection.Out,
            onStart = function()
                -- Trigger environmental rumble sound and ambient light pulse
            end,
        },
        -- Shot 2: Upward tracking shot as the Golem breaks through the magma crust
        {
            duration = 2.8,
            startCFrame = CFrame.lookAt(Vector3.new(215, -715, 390), Vector3.new(240, -700, 420)),
            endCFrame = CFrame.lookAt(Vector3.new(205, -690, 375), Vector3.new(240, -680, 420)),
            startFOV = 60,
            endFOV = 48, -- Dramatic zoom punch
            easingStyle = Enum.EasingStyle.Cubic,
            easingDirection = Enum.EasingDirection.InOut,
            onStart = function()
                -- Trigger explosion debris, screenshake magnitude 3.5, roar audio
            end,
        },
        -- Shot 3: Hero reveal profile as the Golem roars and slams the arena floor
        {
            duration = 1.8,
            startCFrame = CFrame.lookAt(Vector3.new(240, -690, 360), Vector3.new(240, -685, 420)),
            endCFrame = CFrame.lookAt(Vector3.new(240, -692, 370), Vector3.new(240, -685, 420)),
            startFOV = 55,
            endFOV = 62,
            easingStyle = Enum.EasingStyle.Quad,
            easingDirection = Enum.EasingDirection.Out,
            onStart = function()
                -- Arena shockwave VFX, rock blast particles
            end,
        }
    }
}

return LavaGolemScene

3. 3D Design Spec Method
Structured methodology for converting 3D asset concepts into precise numerical construction specifications before generating code.

Step | Phase Name | Execution | Deliverable
01 | Visual Triplet Generation | Generate or define 3-view reference assets: Hero Perspective, 3-Sided Turnaround (Front, Side, Top), and Exploded Structural Schematic. | -
02 | 7-Point Numerical Spec | Author an unambiguous specification detailing dimensions, percentages, exact part counts, hex codes, emissive properties, and kinematics. | -
03 | Procedural Luau Generation | Convert the finalized specification into modular Rojo model code or Luau procedural asset generators. | -

Step 2: The 7-Point Numerical Spec Template

# 3D ASSET BUILD SPECIFICATION
## 1. Overview & Footprint
- Asset Name: [Name of the asset]
- Functional Role: [Tool / Vehicle / Ore Landmark / NPC / Prop]
- Bounding Box Dimensions: [Width (X) x Height (Y) x Depth (Z) in Roblox studs]

## 2. Proportions Breakdown (%)
- Core Base / Chassis: [XX]% of total volume
- Structural Framework: [XX]% of total volume
- Functional Articulation / Working Head: [XX]% of total volume
- Decorative Accents: [XX]% of total volume

## 3. Complete Parts List & Exact Counts
- Main Structural Frame: [Count] parts ([Part type: Block, Cylinder, Wedge, MeshPart])
- Fasteners & Connectors: [Count] parts
- Functional Trim / Edge Guides: [Count] parts
- Total Instance Count: [Exact total count, e.g., 28 parts]

## 4. Materials & Hex Color Palette
- Primary Structure: [Hex code, e.g., #27272A] | Material: [e.g., DiamondPlate, Metal, SmoothPlastic]
- Secondary Accent: [Hex code, e.g., #E11D48] | Material: [e.g., Metal, Neon]
- Mechanical Elements: [Hex code, e.g., #71717A] | Material: [e.g., Steel, CorrodedMetal]
- Emissive / Gem Insets: [Hex code, e.g., #38BDF8] | Material: [Neon]

## 5. Glow, Particle & Emissive Nodes
- Neon Parts: [Names of parts, surface transparency, emission multiplier]
- Light Instances: [SurfaceLight / PointLight: Color, Range, Brightness, Shadows enabled]
- Particle Emitters: [Rate, Lifetime, Texture, LightEmission, Drag, Spread]

## 6. Moving & Articulated Assemblies
- Root Part: [Identified PrimaryPart]
- Hinges / Motors / Welds: [Specific Motor6D or WeldConstraint connections between Part A and Part B]
- Limits & Constraints: [Rotation limits, spring stiffness, or sliding distance]

## 7. Conflict Resolution Rule
- Standard Rule: In any geometric or spatial discrepancy between turnaround diagrams, exploded drawings, or textual descriptions, the **Hero View** defines absolute ground truth.

Worked Spec Example: Tier 4 Heavy Seismic Jackhammer

# 3D ASSET SPECIFICATION: HEAVY SEISMIC JACKHAMMER (TIER 4)
## 1. Overview & Footprint
- Asset Name: Tool_HeavySeismicJackhammer_T4
- Functional Role: Advanced Mining Power Tool
- Bounding Box Dimensions: 1.8 Studs (X) x 4.6 Studs (Y) x 1.4 Studs (Z)

## 2. Proportions Breakdown (%)
- Handle & Power Manifold: 25% (Y-axis: 3.45 to 4.6)
- Engine Housing & Piston Chamber: 40% (Y-axis: 1.6 to 3.45)
- Impact Chuck & Seismic Bit: 35% (Y-axis: 0.0 to 1.6)

## 3. Complete Parts List & Exact Counts
- 1x Handle Bar (Cylinder, Orientation: 90 deg on Z)
- 2x Rubber Grips (Cylinders, sleeved on Handle Bar)
- 1x Engine Block (Block, beveled edges)
- 2x Exhaust Manifolds (Wedges, mirrored on X-axis)
- 1x Pneumatic Piston Cylinder (Cylinder, centered along Y-axis)
- 1x Impact Collar (Block with union bevels)
- 1x Heavy Chisel Bit (Wedge + Inverted Wedge chisel head)
- 2x Seismic Indicator Cells (Small Neon cylinders)
- Total Instance Count: 11 BaseParts, unified under 1 Model.

## 4. Materials & Hex Color Palette
- Primary Casing: #1E293B (Slate Navy) | Material: SmoothPlastic
- Reinforced Framework: #475569 (Industrial Steel) | Material: Metal
- Shock Grips: #0F172A (Hardened Rubber) | Material: Rubber
- Bit Tip: #E2E8F0 (Tempered Carbide) | Material: DiamondPlate
- Seismic Crystal Inset: #06B6D4 (Prismatic Cyan) | Material: Neon

## 5. Glow, Particle & Emissive Nodes
- Indicator Cells: 2x Neon Cylinders, Color #06B6D4, SurfaceLight (Brightness 1.2, Range 4 studs).
- Impact Dust Emitter: 1x ParticleEmitter placed at chisel tip, Rate 0 (triggered via code on strike), Lifetime 0.4s, Size curve 0.5 to 2.2 studs.

## 6. Moving & Articulated Assemblies
- Root Part: `ToolHandle` (located inside the Handle Bar center, Grip CFrame adjusted for standard R15 right-hand grasp).
- Dynamic Elements: Chisel bit attached via `PrismaticConstraint` with 0.3 stud vertical travel to deliver physical piston recoil during operation.

## 7. Conflict Resolution Rule
- The angled isometric Hero View defines exact proportions and chisel bevel alignment.

4. Collectible Card System Schema & Loadout Architecture
Data schema and slotting system powering the Hidden Gems character cards.

--!strict

export type CardRarity = "Common" | "Rare" | "Epic" | "Legendary" | "Transcendent"
export type ElementalAffinity = "Prismatic" | "Volcanic" | "Cryo" | "Abyssal" | "Verdant"

export type CardAttributes = {
    miningPower: number, -- Base damage multiplier applied to equipped tools
    dropMultiplier: number, -- Increases gem drop yield percentage
    staminaSpeedBonus: number, -- Movement speed multiplier while exploring
    luckBonus: number, -- Increases rare vein spawn probability
}

export type CardAbility = {
    id: string,
    name: string,
    description: string,
    cooldown: number,
    isPassive: boolean,
}

export type SummonedMinerBehavior = {
    modelAssetId: string, -- Rigged 3D model path or asset ID
    followDistance: number, -- Distance maintained behind player
    miningRange: number, -- Search radius for autonomous node targeting
    swingInterval: number, -- Attack speed / mining swing rate
    elementalVFX: string, -- ParticleEmitter & spark preset name
    autoDeposit: boolean, -- Directly route yield to player inventory
}

export type HiddenGemCard = {
    instanceId: string, -- Unique UUID for owned card instance
    cardTemplateId: string, -- Catalog ID
    characterName: string,
    rarity: CardRarity,
    element: ElementalAffinity,
    level: number, -- 1 to 100
    fusionRank: number, -- 0 to 5 stars
    attributes: CardAttributes,
    activeAbility: CardAbility?,
    passiveAbility: CardAbility,
    summonedBehavior: SummonedMinerBehavior, -- Live in-world companion & mining profile
}

export type PlayerDeckProfile = {
    equippedParty: { string }, -- Max 3 Card instanceIds
    inventory: { [string]: HiddenGemCard },
}

Player Deck Profile
├── Slot 1: Active Leader (Grants Active Ability + 100% Stat Contribution)
├── Slot 2: Support Specialist (Grants Passive Ability + 50% Stat Contribution)
└── Slot 3: Utility Scout (Grants Passive Ability + 50% Stat Contribution)

Cards are displayed in-game through a 3D ViewportFrame card canvas with dynamic mouse-parallax rotation, rendering 3D character avatars with their elemental particles active inside the card frame.

5. Autonomous Verification Checklist & Morning Digest Format
The overnight loop must conclude by compiling an autonomous verification digest formatted to the structure below.

# MORNING SYSTEM DIGEST: HIDDEN GEMS OVERNIGHT RUN
## 1. RUN OVERVIEW
- Repository: ArslanTheGreat/mini-me (projects/hidden-gems)
- Execution Cycles Completed: [X cycles]
- Final Git Commit Hash: [SHA]
- Static Analysis Pass Rate: [100% / Luau & Selene clean]
- Rojo Place Build Status: [SUCCESS / hidden-gems-nightly.rbxl built]
- Live Visual Capture Status: [SUCCESS / screenshots & clips verified via review.json]

## 2. COMPLETED FEATURE DELIVERABLES
- Online Research Dossier Gate: Completed with [X] cited YouTube videos, image reference galleries, Roblox titles, and GitHub repos logged in `toolbox/roblox-game-design.md` and `research/visual-inspiration-log.md` prior to spec authoring.
- Starter Pickaxe Replacement: Production mesh integrated with refined Grip/Attachment CFrames.
- Blender-First 3D Assets: [X] models built (maps, buildings/outposts, air-domes, land/water/sky, embedded crystal clusters/ore veins/marine pearl formations, creatures, marine fauna, world NPCs and outfit variants, girls, vehicles, submersibles, tools) via 3-view specs.
- Cave Generation, Ocean World & Volcano Island: [X] biomes generated; [X] subterranean cave tiers, continuous map-wide bathymetric deep ocean (reefs, trenches, vents, abyssal floor with depth-tiered marine gems), and massive Volcano Island (caldera, lava tubes, basalt cliffs, Ignis gems) online.
- World NPCs & Randomized Voice Lines: [X] regional NPCs active across all surface, cave, marine, and volcanic outposts with randomized audio voice lines, dialogue bubbles, IK foot placement, and look-at tracking.
- Expanded Tool Suite: [X] tools implemented across Jackhammers, Scanners, Blasting Charges, and Hydro-Jet Marine Gear.
- Drivable Vehicles, Submersibles & Auto-Replace: [X] vehicles and submersibles implemented with physics suspension/ballast and seamless auto-replace spawner.
- Tactile Juice & Cutscenes: Hit-stop, debris particles, dynamic lighting, and [X] cinematic boss/zone sequences.
- Custom Animation & IK: Custom keyframed animation sets, R15 IKControl foot placement, and look-at tracking for players, NPCs, creatures, and companions.
- Hidden Gems Girls (Cards & Miners): 3D inspectable card UI and live in-world companion miners deployed.
- Overhauled HUD & UI/UX: Radial tool selector, telemetry status bar with Oxygen/Pressure indicator, summon party quick-bar, and dynamic minimap.

## 3. AUDIT & TEST SUITE METRICS
- Total Automated Test Cases: [Total]
- Passed: [Count] | Failed: [0] | Skipped: [0]
- Visual Review Anomalies Detected / Resolved: [0 / 0]
- Ledger Transactions Logged: [X entries written to journal/ledger.db]

## 4. IMMEDIATE RECOMMENDED NEXT STEPS
- [Item 1: Tuning economy curves for Tier 3 Molten gem drop rates & Abyssal Pearl yields]
- [Item 2: Multi-player synchronization stress tests on Cave Hover-Skiffs and Deep-Sea Submersibles]
- [Item 3: Playtesting card fusion balance, companion mining throughput, and rebreather depth curves in end-game zones]
