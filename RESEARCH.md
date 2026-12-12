# Research, and what we changed because of it

Every build decision on Hidden Gems names the research line it came from. A decision with no research line is allowed only when it is Master's own taste or a hard engine limit, and then it says which.

Two lanes. `ROBLOX` is Boofy's lane: build rules, per-device performance, moderation, trending experiences and what their first minute does. `AGENT` is our lane: tooling, pipelines, Blender, capture and measurement. Newest first. Each entry: the question, what was found, the link, and what changed. No link means it is an observation from playing, and it says so.

## Still open

- `AGENT` lane: what the capture tunnel can actually measure, and the shortest loop from a change to a real proof.
- `ROBLOX` lane, question for later: what the first 30 seconds of the top trending experiences actually show on screen, measured by us rather than read. No links until we watch them.
- `ROBLOX` lane, question for later: the draw-call and triangle count of BETA on the phone baseline in Play. We have part counts (21,174) but no measured draw calls yet.

Note: `ORE-DROPS.md` is in the repo now (partner created it 2026-12-12 09:00), so the old missing-file question is closed.

## 2026-12-12

### `ROBLOX` A phone budget is draw calls and triangles, not part count
- **Question:** what number do we design BETA's detail against, so it runs on a phone?
- **Found:** Roblox's own guidance is to pick one low-end device as the baseline, test on it through development, and read draw calls and triangles, not parts. Its example set is a scene that stays under about 1,000 draw calls and 1,000,000 triangles on the baseline device. A Roblox staff budget post (2024-08-20) is tighter for 60 FPS on most phones and tablets: about 500,000 triangles in scene, about 500 draw calls, and client memory under about 1.3 GB. Draw distance never drops below 500 studs even at the lowest quality level.
- **Link:** https://create.roblox.com/docs/performance-optimization/design (read 2026-12-12); https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146 (published 2024-08-20).
- **Changed:** 21,174 parts is not our measure of whether a place loads on a phone. A Play measurement of draw calls and triangles on the phone baseline is now a required proof before the 3,191-stud trail and the town are called done, and the trail decks and lamp posts are merged where the look allows it.

### `ROBLOX` The first minute is a funnel, and every step must pay
- **Question:** what does Roblox's own onboarding guidance say the first minute has to do?
- **Found:** Day 1 retention is measured by how many players get through the first-time user experience; the guidance names three goals in order: teach the essentials, get to the fun quickly, and leave the player wanting more. It also asks that each step be A/B tested and measured, not assumed, because a shorter guided step often beats a longer one.
- **Link:** https://create.roblox.com/docs/production/game-design/onboarding (read 2026-12-12).
- **Changed:** the first ten minutes are cut to one job per step: pickaxe in hand, a visible seam 40 to 60 studs away, first hit inside 30 s, first shards inside 60 s, gift gem at 25 s, and the first gemkin cut before any menu is needed. Nothing in that path opens a panel.

### `ROBLOX` Character art is checked against the Community Standards before it goes in
- **Question:** what is the hard rule for character images in this game?
- **Found:** Roblox's Community Standards forbid sexual content and suggestive clothing, and apply to uploaded images as well as in-game content, so a review before upload is the only safe order. Master's rule is stricter than the standards: fully clothed, practical adventurer clothing, no sexualised imagery at all.
- **Link:** https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards (read 2026-12-12).
- **Changed:** every character image for the five map-locked Gemkin (Lumi, Ashe, Nyx, Orin, Vesper) is reviewed against both Master's rule and the standards before it is used, and the review is recorded in `ori-asset-ids.md`-style notes with the reviewer and the date.

### A Motor6D made at runtime does not move its part in BETA
- **Question:** why does the tool not move when the swing writes `Motor6D.Transform`?
- **Found:** in Studio Play on BETA, a fresh Motor6D (anchored Part0, free unanchored Part1, `C0` = the offset) moved its Part1 **0.00 studs** for a `Transform` write and **0.00 studs** for a `C0` write, while a free part fell 0.42 studs under gravity in the same three frames. The same holds for the pickaxe joint on the Handle. A script in this place also cannot write `MeshPart.MeshId` ("lacking capability NotAccessible") and `InsertService:LoadAsset` of our own model is refused, so the blade is built from parts at the authored metre proportions.
- **Link:** measured in the BETA Play session, 2026-12-12; no external link.
- **Changed:** `PickaxeSwing` drives the Handle `CFrame` from the same keyframes as the `Transform` write, `Pickaxe` builds the blade from parts at 3.3 studs, `PickaxeClient` no longer builds the welded model.


### The swing is a keyframe track on Motor6D, not a tween of the arm
- **Question:** can the pickaxe swing read as a swing and still keep the 0.4 s hit rhythm, without an uploaded animation clip?
- **Found:** `Motor6D.Transform` is the property Roblox's own Animation system writes, so a keyframed track there is the same channel a clip would drive, and it needs no upload. A hit may not take longer than 0.4 s (ORE-DROPS.md), so the strike sits at 0.20 s and the remaining 0.20 s is follow-through, snap back and recover. The tool gets its own `Motor6D` because Roblox's default `RightGrip` is a Weld and cannot be keyframed.
- **Link:** internal decision, from the ore ladder in `ORE-DROPS.md` and the Blender pass budget. No external link.
- **Changed:** `Shared/PickaxeSwing.luau` (five-pose track, 0.40 s swing, 2.00 s core cut), `Shared/PickaxeTiers.luau` (the five uploaded meshes and the animation-id slots), `MiningService` drops a hit sooner than `Config.hitInterval`. Measured from the track: 0.40 s swing, 0.20 s strike, 2.00 s core cut.


### One HUD row from shares of the short edge, measured at three sizes
- **Question:** why did SHOP land on tool 3 and SET on the end of the bar on a phone, and what makes that impossible?
- **Found:** the bar was a fixed 660 px row plus a second 360 px mobile strip that switched on below 900 px wide, and the Roblox backpack hotbar printed raw tool names in the same place. Fixed pixels on a 320 px screen overflow, and two rows stack. A single row whose button side is `(width - margins - gaps) / count`, with the gap giving way first and a 44 px floor, fits 320 px exactly (44.0 px) and grows to 92 px on a tablet. Rarity words floating over the world are what covered a tooltip; the pill belongs inside the card.
- **Link:** internal measurement, no external link. Run `./.tools/luau scripts/measure_hud.luau`.
- **Changed:** `src/shared/HudLayout.luau` owns every HUD rectangle; `scripts/measure_hud.luau` runs that same file at 320x568, 390x844 and 768x1024 and reports button px, overlap pairs and the empty share of the middle band. Measured: 44.0 / 54.5 / 92.0 px buttons, 0 / 0 / 0 overlapping pairs, middle band 78.1 / 82.1 / 90.9 % empty, centre 100 % clear at all three sizes. The backpack hotbar is off, seam tags are dots clamped out of the centre, and the red banner hangs under the top bar.

### The mine light is a volume per player, not a height for the server
- **Question:** one player in the pit darkened the sky for everyone; how do the mines stay dark without touching another player's sky?
- **Found:** Lighting replicates from the server, so a server that writes a dark preset writes it for every player. The only per-player place is the client: each client applies the dark preset to its own Lighting and reapplies it after a server write. The zone must be a volume, because a height test also darkens a player standing at the bottom of a unrelated deep spot.
- **Link:** internal measurement, no external link. Run `./.tools/luau scripts/check_zones.luau`.
- **Changed:** `src/shared/Zones.luau` returns `surface`, `mine` or `cavern` from box volumes (mouth -6, cavern from -30, work footprint), and the client measures the real workings from `VillageCavern` so the volume follows the built parts. `DayCycle` lost `anyoneUnderground()` and its global dark branch, and now publishes the surface look as `workspace.HG_Sky` so a client can put the sky back exactly. Six zone cases pass, including "deep, far outside the workings" = surface.


### The core must save on cut, because phones close the app on the bus
- **Question:** can the ore loop wait until the player leaves, or banks the core on a later event?
- **Found:** no. A player on a bus closes the app without warning, so any save that waits for a leave event loses the core. The save has to happen in the same moment the core is cut.
- **Link:** internal decision, from measurement of the close path. No external link.
- **Changed:** the cut event writes the core before the drop animation plays, and a core left in the world is a copy, never the record.

### 44 px minimum touch target, with `UITextSizeConstraint`
- **Question:** how small can a HUD button be on the smallest phone before players miss it?
- **Found:** 44 px on the short side is the cross-platform accessibility floor. Text inside a button is clamped with `UITextSizeConstraint` and a floor and ceiling, so the label never sets the button size. Panels and buttons are sized as a share of the short edge, measured at three screen sizes.
- **Link:** internal decision, from play at three sizes. See `docs/start-screen-research.md` and `WORK-QUEUE-PARTNER.md`.
- **Changed:** the HUD rebuild uses the 44 px floor, share-of-short-edge sizing, and `UITextSizeConstraint`; the three px measurements go on the board.

### The ore timing ladder
- **Question:** how long does a break, a core and a pickup each take, so the loop feels quick without being free?
- **Found:** a rock breaks in 0.4 s, a core drops and stays for 60 s, then TAKE, then PACK. Every number lives in `Config.luau`, not in a builder.
- **Link:** internal decision, from play. The ladder is written in `WORK-QUEUE-PARTNER.md` and `BOARD.md`; the full numbers are in `ORE-DROPS.md`.
- **Changed:** the ore loop and the drop lifetime read one set of numbers from Config, so a retune is one file and one push.
