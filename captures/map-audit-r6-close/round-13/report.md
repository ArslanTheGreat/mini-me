# BETA map audit round 13 of 20

Place: `102583151469622` (Hidden Gems BETA). Saved once with `save_place` as **v784** (ACK: location `TeamCreate`, status `Saved`, version `784`, message `"Saved to Roblox."`; previous saved was v781; Team Create may add intermediate versions). Published stays **v681**. Nothing published. Hollow Lanterns and Lost Meridian were not edited or saved.

## Fixed

1. **Legacy root TravelDoors.** Live `ServerScriptService.TravelDoors.Enabled=false`. Play: `Workspace.TravelDoors` absent, root script disabled, `HG_TravelDoors` has 2 Rifts and 0 `Door_*` parts; log `[TravelDoors] place 102583151469622: 2 built, 0 adopted, 2 standing`; no legacy Handle doors or prompts.
2. **Client WaitForChild warnings.** Live and repo `BetaClient.DeepWellClient`, `GearPanel`, `GirlCompanions` use a `findWait` helper (`FindFirstChild` polling) instead of top-level/timed `WaitForChild`. Play Client LogService: 89 entries, 0 lines with `Infinite yield`, `WaitForChild`, error or stack trace. Remote folders: `DeepWellRemotes` 5, `GearRemotes` 4, `GirlCardRemotes` 5.
3. **Pooled chip shadows.** Live and repo `BetaServer.PhysicalMining` set `CastShadow=false` for new chips and `parkChip`. Play `HG_HitPool`: 15 `Chip` parts, 0 with `CastShadow=true`.
4. **NPC prompt names.** Live and repo `BetaServer.NpcTalk` sets `ObjectText` from `Humanoid.DisplayName`, with a fallback that removes `Person_`/`Girl_`. Play: 11 `HG_TalkPrompt` parts, 0 raw rig names; names Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip, Ottilie, Mica Vale, Pippa Posy.
5. **Dark cave and vault paths.** Live and repo `VillageCavern` adds 5 `Shaft lantern` parts with `ShaftGlow` PointLights (Range 22, Brightness 1.15, Shadows off) along `CavernShaft`. Play: 88 `Step` parts, 0 more than 22 studs from an active light, max 19.7 (was 27/94 over 22, max 38). Live `HG_DeepCavern` adds 4 `Round13CaveGlow` PointLights on existing `PoolRimE/S/W` (Range 64) and `Ramp` (Range 85); Play distance to an active light is 0 for all four parts (was over 22, max 56). Earlier scans: Tier_dark, Tier_vault and `HG_DeepPath` OK; `HG_DeepTrail` still has 2 minor samples over 22.
6. **Town interiors.** Live `HG_Town_G0` adds 9 warm Neon `Interior lantern` parts with `InteriorGlow` PointLights (Range 40, Brightness 1.2, Shadows off) and 9 `Interior hanger` rods in `HG_Town_G6_Interiors` (Archive, Bank, CuttingHouse, Inn, Restaurant, Tavern) and `HG_Town_G7_Interiors2` (CaptainHall, Exchange, GuildHall). Play: 9 lanterns and 9 hangers; nearest active light at each room floor center is 6.4 to 8 studs (was 65 to 127 for Archive, CaptainHall, Exchange; 5 to 6 exterior for Tavern and Inn).
7. **Phone-size gameplay.** Live and repo `GuidanceHud` adds a narrow layout (`width < 460`) and a viewport guard on camera change and `RunService.Heartbeat`. Play on iPhone 17 Pro: Portrait 401x778 gives QuestPanel x12 w377 r389 h114, Reward x275..379, StepDot x371..381, FieldPanel w377, Task1 text/prog/time x28..373, all inside 401; LandscapeRight 750x381 gives QuestPanel x12 w566 r578 h96, Reward x416..566, StepDot x556..566, FieldPanel w566, Task1 time x368..578, all inside 750; back Portrait matches the first layout. Live and repo `FieldBag` compact mode (`p.h < 480`) fixes landscape Gear: Portrait unchanged 342x406 with Contents 318x224; LandscapeRight panel 342x303 with Contents 318x121 (was 342x167 with Contents height -15); all parts inside 750x381, bad 0. FieldBag was opened through its live module `open("Gear")` in Client because ExecuteLuau cannot send mouse input (`VirtualInputManager` lacks RobloxScript capability). DeepWell GUI was checked earlier in round 13 Play and fits Portrait 401x778 (banner 12..389, buttons 337 wide).

## Play and checks

- First Play boot was cut by a Studio start-play MCP timeout and stopped with Studio Shift+F5; all proof numbers come from fresh Play boots after that.
- Final Play on updated place: parts 41,867; active PointLights 932; `HG_HitPool` 15 Chip + 4 Dust (0 Chip shadows); `CavernShaft` 88 steps / 5 lights / 0 dark / max 19.7; `HG_DeepCavern` 4 added lights; town 9 lanterns + 9 hangers; NPC 11 prompts / 0 raw; `HG_TravelDoors` 2 Rifts / 0 doors.
- Edit readback before save: TravelDoors disabled; `GuidanceHud`, `NpcTalk`, `VillageCavern`, `FieldBag` markers present; 9 lanterns + 9 hangers; 4 DeepCavern lights; 30,711 parts in Edit workspace.
- Device simulator restored to `default`; orientation stored remains Portrait (GetOrientationAsync on default returns a landscape value, as expected). Play stopped before Edit readback and save.

## New problems / limits

1. FieldBag real BAG tap and card scroll were not simulated; only the module open layout was proved in Play.
2. Interior lighting and phone HUD looks were checked by bounds and light distances, not by screenshots/visual review.
3. `HG_DeepTrail` still has 2 minor samples over 22 studs from a light.
4. CaptainHall lantern hangs 10 studs above the floor on a 13.6-stud rod from the high roof; check its look in Play next round.
5. Other phone screens (GearGui, Gemkin cards, shop Buy, DeepWell pull reveal) need real tap tests next round.

## Round 14 recommendation

Reload saved v784, tap BAG/SHOP and card scroll on the phone, visually check interior lights and CavernShaft/DeepCavern, fix the 2 `HG_DeepTrail` minor samples if real, test other phone screens with real taps, and continue the 20-round audit.

Lock taken 2026-12-17 03:12 UTC; released 2026-12-17 03:50 UTC. Proof: `captures/map-audit-r6-close/round-13/`.
