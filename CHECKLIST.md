# Hidden Gems — Full Prompt Checklist

Updated 2026-12-09. This is the tracking sheet for the large prompt. Tick an item only
when the proof exists in the repo or in a live capture.

## A. Process

- [x] Read the v2 plan (`PROMPT.md`) and run one slice per run.
- [x] Make a checklist for a large prompt and tick it as work lands.
- [ ] Hit every slice S1..S9. S1 and S8 have v2 specs; S2–S7 and S9 were built in
  earlier passes without a v2 spec. See the slice table at the end.

## B. Research (proof)

- [x] Four viewed S8 images: Snipe icon, Snipe page, amethyst cluster, live courtyard.
  Log entries R-005..R-008; `check_research.py --slice S8` prints `GATE OPEN`.
- [x] Twelve written sources, including NOAA Mariana Trench, USGS Kahoʻolawe and three
  YouTube devlogs (metadata only).
- [x] Underwater and volcano references studied: reef, kelp, trench, vent and volcano
  visual prompts 6–12.
- [x] Originality rule: no copied mesh, texture, character or logo.
- [ ] Video research with a viewed timestamp. The three YouTube sources are
  metadata-only; this sandbox cannot watch video.

## C. Summon and gem girl

- [x] Server-owned summon: rank validation, 5 s cooldown, replicated girl.
- [x] HUD `SUMMON MUSE` button and Boot `SummonMuse` action.
- [x] Twelve Muse plans with face, hair, dress, chest gem, rank 3 halo and rank 5 crown.
- [x] Summon ring, beam and shard gather.
- [x] Live stills and clips of the summon.
- [ ] Nameplate renders. The plate exists on the head (server and client) but did not
  appear in any still.

## D. World and captures

- [x] Surface, reef, volcano and Cinder stills and clips.
- [x] Wide and close views.
- [x] Cinder floor re-captured with a test light; the crane is not in frame and the
  game lighting is still dark.
- [ ] Volcano wide shows a flat lava plane.
- [ ] New biome or map work. The tour shows the existing biomes.

## E. Blender 7-step model

- [x] Blender runs with `LD_LIBRARY_PATH=.tools/sysroot/usr/lib/x86_64-linux-gnu`.
  The Gem Muse bust GLB, 7-point spec and preview exist. The bust is a gallery asset,
  not the live girl.

## F. Update and friend parity

- [x] Fresh build at `projects/hidden-gems/build/Hidden Gems.rbxlx`.
- [x] Server-owned state; the local-only girl is gone.
- [x] The old `MuseCompanion` module is gone. The catalog runtime strings now say
  `MuseSummon.luau`; the last `MuseGirl` comment is updated.
- [x] Save the built world into the place. `preview` builds in Edit and calls `save_place`;
  the bridge no longer blocks it. Publishing is still the operator step.

## G. Errors and audits

- [x] Fixed `Highlight.OutlineSize`, the `AbyssWorld` table/Vector3 calls, the spec
  contradiction, the cooldown message, dead code and stale docs.
- [x] Build, strict `luau-analyze` and 526 tests pass.
- [x] One audit this turn.

## I. This prompt (2026-12-09, second pass)

- [x] Popping animated start screen with a Play button. The title letters pop, the Play
  button pulses and the whole panel now scales in. The built place has it; the live tab
  is the old place.
- [x] Faster run speed: base 22, spawn 24.
- [x] More zoomed-out captures: surface, reef and volcano.
- [x] Tool capture: the pickaxe swing clip. The vehicle did not spawn in the live tab
  (no VehicleSeat); the built place has the vehicles.
- [x] HUD research: R-009 (Roblox UI/UX guide). The survival panel shows the scan count.
- [x] Interactive creatures: a Scan prompt on every wildlife creature with a toast and a
  call sound. The live tab has no Wildlife folder; the built place has it.
- [ ] Snipe animal inspiration: the scan uses the bright-focal-animal read; no new
  creature model.
- [ ] Every slice: S1 and S8 have v2 specs; S2–S7 and S9 do not.

## J. World event (2026-12-09, third pass)

- [x] Mythical sighting: attaches to the existing `LivingWorld` mythical body, with a
  pillar of light, ground ring, Photograph prompt, scan reward and server-wide
  announcement. `MythicalSightings.luau`; no second creature is built.
- [x] Late joiners get the sighting attributes through `Players.PlayerAdded`.
- [x] The Field Guide discovery is the existing `LivingWorld` codex award at
  `sightRadius`; the photograph adds the scan and the reveal.
- [x] Reveal: a 2.2 s client camera orbit on the photograph, with a server flash.
  `MythicalReveal.luau`; reduced motion skips it.
- [x] HUD sighting banner: name, biome and live countdown in gold, moved below the
  atlas (y 244) so it no longer overlaps the top-right panel. `AbyssHUD.luau`.
- [x] NPC reaction: a regional NPC comments when the player has an active Muse.
  `RegionNPCs.luau`.
- [x] Research: R-010 Afiyu event timer, R-011 GameDrakes hatch reveal, R-012 Terra
  Mania field journal. `check_research.py --slice S8` still prints `GATE OPEN`.
- [x] Build, strict `luau-analyze` and the Python suite pass.
- [ ] The built place is not published. The live tab is the old place; the operator
  must open `projects/hidden-gems/build/Hidden Gems.rbxlx` and publish.

## K. Spotlight and brain (2026-12-09, fourth pass)

- [x] Daily Muse spotlight: one of the twelve girls per UTC day, in the HUD and tagged
  in the gallery. The featured Muse earns 2 bond points per vein instead of 1.
  `MuseSpotlight.luau` and `MuseSpotlight.spec.luau`.
- [x] Research brain: `scripts/research_brain.py` scores the research log, progress and checklist
  and writes `brain/state.json`, `brain/REPORT.md` and `brain/history.jsonl`.
- [x] New research road: R-013 Dress to Impress daily themes, R-014 ProfileStore session
  locking, R-015 Kenney CC0 asset library.
- [x] Build, strict analyze, Luau specs, Python suite and the research gate pass.
- [ ] The spotlight is not seen in a viewport; the built place has it.

## L. Snipe read and feel (2026-12-09, fifth pass)

- [x] Sky Manta climbs 200 studs above cruise: Space reaches Y 602, not 472.
- [x] Hit feedback emits a 14-particle spark burst at the hit point.
- [x] Surface grade: saturation 0.20, contrast 0.14, bloom threshold 1.0.
- [x] Snipe research: R-016 map read (six-zone valley).
- [x] Surface seams sit in a rock collar (11-stud mouth, eight tall stones); deep
  seams are in the Cinder caves.
- [x] Abyssal Forge builds: seam tables convert to Vector3 before make_deposit; the
  six underwater zones and their veins exist.
- [x] The hub ferry sign no longer doubles with the outpost marker or the gate sign.
- [x] The life-support panel hides at the surface and shows underwater.
- [x] The reef zone label shows heat only in the caldera.
- [x] The hub path has no stacked gate board.
- [x] Night keeps a readable ambient (brightness 0.8-0.95) instead of going black.
- [x] Build, strict analyze, Luau specs, Python suite and the research gate pass.
- [ ] The new grade and sparks are not seen in a viewport; the built place has them.

## M. Start screen and Edit preview (2026-12-09, sixth pass)

1. [x] Start screen shows in Play. The intro tweens were built but never played; `track()`
   now calls `tween:Play()`. Real Studio stills: `captures/start-screen-fixed/01-*` and
   `02-*`. The `pcall` fallback did not fire, and no player-data wait sits in front of the
   screen. The title now parks a scriptable camera on the harbor pier `(0, 11, 208)` looking
   south; the before/after Play pair is `captures/hero-camera/02-start-screen-settled-1.jpg`
   and `03-after-play-1.jpg`. The camera returns to the character on PLAY. **The live-world
   page is superseded by section N; those stills are not evidence for the opaque page.**
2. [x] Edit preview shows the built world before Play. `preview` built in Edit, renamed
   `HiddenGemsWorld` to `StaticMap`, saved the place and read it back (`static=10174` at the
   preview save; the current open place reads 10,171, `hidden=false`). Shots:
   `captures/preview-fixed/03-saved-place-1.jpg` (primary), `02-hub-1.jpg` and the older
   `01-overview-1.jpg`. The saved open Studio place now has the world (Studio version 153). The zip
   ships no stale `.rbxlx`; the open place is the fixed preview, and a fresh Rojo build still runs
   `start_capture.py --preview` once to bake it.
3. [x] PLAY click works. `moveTo` + `mouseButtonClick` clicked the real button
   (`x=1277 y=818`); the screen destroyed and the HUD showed (`start=false hud=true`).
4. [x] Clip recorded: `captures/start-clip2/clip-1.mp4`, 9.13 s. It records 2.5 s of the
   title, then clicks Play, then the handoff and HUD.
5. [x] Trending research added (sources 11–13) and applied: live world background, top and
   bottom shade bands, a full-bleed cover and one big PLAY.
6. [x] Post-design capture: `captures/start-screen-final3/`. The live world shows under a
   0.42 tint; the outer shade bands cover the other HUD pills.
7. [ ] Phone, tablet, console and reduced-motion viewport checks.
8. [x] Publish the rebuilt place: place version 125 (Open Cloud HTTP 200). The published
   `StartScreen` source reports `tween:Play()` and `BACKDROP = 0.42`, and the layout module
   is present. **Version 125 is the live-world page; the opaque page in section N is not in
   it.**
9. [ ] Publish the harbor hero camera. It is in the built place and the open Studio place
   (saved as version 153). Open Cloud returned `Server is busy` six times while the place
   was open; press File → Publish to Roblox in Studio, or close the place and retry the
   Cloud publish.

## N. Opaque start page (2026-12-09, seventh pass)

1. [x] The blurry live-world page is retired. The start page is an opaque authored poster:
   bright indigo-to-cyan sky, gold horizon, cyan sea, eight rays and a faceted teal-and-gold
   gem, with a ten-letter HIDDEN GEMS masthead and a research card. No live world and no
   screenshot backdrop shows through.
2. [x] Loading row and gate. The loader owns the PLAY slot; a title, 10 px readiness bar,
   shimmer and status line fill the wait. PLAY is hidden and inactive until
   `game:IsLoaded()`, `workspace.WorldReady == true` and the player character exist. The
   bar stops at 90% until ready, the page shows for at least 2.4 s, and a 40 s timeout
   reveals PLAY with a warning instead of trapping the player.
3. [x] Server readiness. `Boot.luau` sets `Workspace.WorldReady = true` right after
   `build_world` succeeds, before the store, player and vehicle/wildlife loops. The client
   also waits for the character.
4. [x] Reduced motion. The shimmer, title-cycle tween, gem/burst drift and button pulse
   are removed; the bar snaps, the loader hides and PLAY appears at its end state. The
   loader and PLAY share the slot, so nothing jumps.
5. [x] Build, strict analyze and focused start-page tests pass (10/10 Python tests and the
   full Luau spec run).
6. [x] See the new page in a Studio viewport. Seen on 2026-12-09: the loading page, the
   ready PLAY and the after-Play HUD are `captures/splash/01-loading-1.jpg`,
   `03-ready-1.jpg` and `04-after-play-1.jpg`. The client read `WorldReady=true`, and a real
   click at `x=1277 y=803` entered the harbor. The open place is saved as Studio version 153.
   The first 1:1 capture showed the CanvasGroups softening the title/card; the page now uses
   plain frames and the new ready frame is sharp. The three TikTok sheets and the YouTube
   thumbnails are in `docs/video-research/`; the YouTube player itself is blocked.
7. [ ] Publish the opaque page. The build contains it; the live place is still version 125.
   Publish is the operator step.

## H. Slice table

| Slice | Status | Proof |
| --- | --- | --- |
| S1 Pickaxe tiers | Done (v2 spec, previews, live swing) | `assets/specs/s1.md`, `captures/action-clip/` |
| S2 Embedded ore | Built earlier, no v2 spec | `MapKit.luau`, `WorldMap.luau` |
| S3 Ocean depth | Built earlier, no v2 spec | `Deepworks.luau`, `captures/world-tour/reef-*` |
| S4 Cave tiers | Built earlier, no v2 spec | `CinderCore.luau`, `captures/world-tour/cinder-*` |
| S5 Volcano island | Built earlier, no v2 spec | `Abyss.luau` volcano, `captures/world-tour/volcano-*` |
| S6 Juice | Built earlier, no v2 spec | `Juice`, `Sfx.luau` |
| S7 Vehicles | Built earlier, no v2 spec | `VehicleBay.luau` |
| S8 Muses and cards | Done (v2 spec, server summon, world tour) | `assets/specs/s8.md`, `captures/world-tour/` |
| S9 HUD | Built earlier, no v2 spec | `AbyssHUD.luau` |
