# Resume — Hidden Gems mine on the BETA place

Place: universe 10783977372, place 102583151469622. Every pass prints `game.GameId` (must be
10783977372) and the Workspace BasePart count.

## Pass 139 state — the mine reads, and the cave belongs to the player in it

Saved as BETA **v356** under the lock; not published. Pushed to the place: `Shared/CaveLight`,
`BetaServer/VillageCavern`, `HoleGrid`, `PhysicalMining`, `ZoneLight`,
`BetaClient/UndergroundLight`.

**What was actually wrong with the mine.** Two causes, both outside the light values:

1. `HG_HoleGrid` (pass 82) had a `shard` row at y -62 and a `vault` row at y -113. Both sit inside
the tunnels, 13 and 5 studs above the real floors, so every 12 x 12 slab it made became a false
floor across the dark tier and the vault. Live count of those slabs inside the mine: **0** after
the fix.
2. Every tier's ceiling was two half slabs at x +-9.5 with an 8-stud slot down the middle, so the
sun came straight into the tunnel. Each tier is now one slab at `w + 2.4` wide.

**The light, and it is the player's own.** Three named areas - `LightZone_Mine`, `LightZone_Vault`,
`LightZone_DeepHall` - each a box measured from the built parts, the smallest one wins, and a
0.4 s fade. `UndergroundLight` is the one client writer of Lighting; `ZoneLight` writes no colour
and only holds the surface clock while someone is underground. Measured in one Play, on the client:

| area | brightness | ambient | outdoor | fog | fog range | clock |
| --- | --- | --- | --- | --- | --- | --- |
| LightZone_Mine | 0.45 | 34/34/42 | 30/30/38 | 58/60/70 | 0..260 | 14.0 |
| LightZone_Vault | 0.30 | 26/22/36 | 22/20/32 | 20/20/28 | 6..120 | 15.0 |
| LightZone_DeepHall | 0.50 | 40/34/30 | 34/30/28 | 48/44/40 | 0..200 | 14.5 |
| surface, after leaving | 2.20 | 85/78/76 | 188/165/144 | 156/144/132 | 0..1200 | 8.58 |

The last row is the proof that the town keeps its own day cycle: the surface values came back
unchanged. The lamp rule is one value per cluster: dark **2.6 / range 22 x16**, timber 2.2/20 x13,
vault 2.6/22 x20, village 2.2/20 x3. The dark tier's fill went 0.50 to 0.90, timber 0.80 to 1.00,
vault 0.35 to 0.60.

**A seam reads at a glance.** 52 seams under `BETA_Nodes` (timber 13, dark 16, vault 20, village 3),
every one with a `GradeTag`: one line, the numeral only. Grades spread I 6, II 11, III 12, IV 13,
V 10; `Seam_dark_1` reads **III**. The core a break pops carries that same number, so the numeral
on the wall is the numeral in the bag. The cut face went from 0.62 to 0.45 toward white so it stops
blending into the pale wash, and the three crack lines went to 0.05 transparency.

**The dead lantern.** Two, not one: (3980.5, -105.5, 613.8) inside `E_DescentStair` and
(3980.1, -0.1, 697.8) in open air at its head. Both `LanternPost` hosts were invisible 1.5 x 12
posts with a 26-stud light off. `Cavern.clearBuriedLanterns` now takes the host out, and the boot
log says **2 buried lanterns taken out**, 0 lights left in either box.

**Dust and sound on the contact frame.** Unchanged from pass 137 and checked again: one strike on
`Seam_dark_3` took it from `MineStr` 2 to 3, stage 3, and `MineAir` went `emits` 3 to 4 and
`played` 3 to 4 in the same call. The client fires that call from the impact frame (12 of 33, 0.4000 s).

**What this pass could not show.** The only capture path in this Studio renders with its own
fixed light: setting the client's `Brightness` to 0 and its `ClockTime` to 0 changed a capture by
3/255, so a still cannot show the cave's darkness. The stills in `captures/p139` show the tiers,
the closed ceiling, the seam lines and the grade tag, and nothing about the light.

## Pass 45 state — the bible sweep

`BetaServer/BibleSweep` runs last. It audits the whole place, fixes it, then audits again.

Allowed materials: SmoothPlastic, Grass, Wood, WoodPlanks, Slate, Neon, Glass.
Allowed colours: cream `250,244,230`, light slate `206,212,214`, warm stone `226,216,196`,
coral `242,126,110`, honey `228,178,106`, leaf `138,206,120`, deep leaf `112,184,96`,
turquoise `78,224,230`, and the rank colours C light slate, B leaf, A turquoise,
S violet `176,132,242`, SS white.

| | before | after |
| --- | --- | --- |
| parts checked | 19,368 | 19,368 |
| bad material | 1,496 | 1 |
| bad colour | 6,310 | 0 |
| material changed | — | 2,235 |
| colour changed | — | 14,325 |

Bad materials before: Metal 897, Fabric 175, Plastic 104, Rock 101, Cobblestone 92,
CorrodedMetal 41, Limestone 38, Water 18. The biggest bad colour was `198,148,84` x2004.

Value steps: 2,962 touching pairs shared one value; 2,432 were stepped. Rims: 75 targets, 14 added,
all with FillTransparency 1 and OutlineTransparency 0.1. Mine rock is light slate, never cream.

Rank colours are now one table in four places: seams (`VillageCavern.TIERS`), creature rims,
HUD band tags and the pull cards.

Dust per seam: timber 10, dark 15, vault 25, spawn outcrop 10, Mica +1. Live from the server:
cost 50, ten pull 450, duplicate refund 25, rates C 60 B 28 A 9 S 2.5 SS 0.5, pity 40 and 200.

Creatures return 45 s after a kill, in the same tier, with a rank-coloured gem at the drop.
The SWING button stays on every device.

First minute, walked: spawn at HG_Spawn `4000,0,812`; nearest seam `VillageOutcrop_1` at
`4012.8,4.2,817.7`, 14 studs; three hits break it; dust 10 and NEXT 1/11; at 50 dust the portal
pulses and the toast `THE DEEP WELL IS READY - 50 GEM DUST` shows.

### Not done or open
- **Mine interiors wash out.** After the sweep the tier walls are light slate, but the accepted
  outdoor Lighting (Brightness 1.5, Atmosphere Haze 1.1, Density 0.38) scatters inside a closed
  room and reads as white fog. The tier fill and seam glow are already down to 0.8/0.45 and
  0.5/0.45; the cause is the global Atmosphere, and changing it moves the accepted village look.
- The spawn view does not show the mine mouth or the portal: they are 366 and 242 studs away.
  Three outcrops now sit 14 to 16 studs from the spawn.
- No real 1280x720 render: the bridge has no window resize (`screen_capture` takes only camera
  and look). The HUD was checked by computing every rect and TextSize at 1280x720 and every
  label is now 18 px or more.
- One part still fails the material list; it is not ours (a Plastic part outside the characters).
- C rank is light slate, so a common seam is pale against the cream plaza. The bible fixes that
  colour, so the contrast comes from the rim only.

## Pass 44 state — life in the mine

### Dust economy (Fix 1)
`Cavern.DUST_BY_TIER = { timber = 10, dark = 15, vault = 25, village = 10 }`, and Mica still adds
+1 on every seam. The first five seams of a session print their own line. Measured, 30 seams in
one sitting: timber 10, 20, 30, 40, 50, 60, 70, 80; dark 95, 110, ... 230; vault 255 ... 530.

### Vault floor (Fix 2)
`Arena floor` is slate `146,150,156` now, with a cobblestone inset and a thin violet Neon rim at
0.35 transparency. Its light is `190,170,255` at brightness 0.3, and the vault seam glow went from
2.2 to 1.0 with range 20.

### Life in the mine (`BetaServer/MineLife`, `BetaClient/MineLifeClient`)
- Critters: `RockBeetle` (7 parts, timber), three `GlowMoth` (5 parts, dark), `CrystalCrab`
  (7 parts, vault), each on a closed waypoint loop with a bob. All parts CanCollide false, so they
  never block a player or a seam. Live count at rest: 7 (1 beetle, 3 moths, 1 crab, 2 bats).
- `BurrowWorm` (120 HP) pops up 4 studs from a dark basalt seam you break, stands for 12 s,
  hits anyone within 8 studs for 8 and knocks them back.
- `CaveBat` pair in the vault: swoop path, 6 damage on a 2.2 s cooldown inside 6 studs.
- Health: `Mine_Health` on the player, 0-100, floors at 10 so a creature never kills. It regens
  4 every 0.5 s once 4 s pass without a hit. The bar sits bottom left above the tabs.
- Hit: `MineLifeRemotes/Swing` (RemoteEvent), 34 damage, 11 stud reach, 0.35 s rate limit, white
  flash 0.09 s, a 1.6 stud shove. On drop the model fades in 0.45 s and pays dust:
  beetle 3, moth 2, crab 6, worm 8, bat 4.
- Trigger: a `SWING` button bottom right, plus mouse, touch and F. The button is the path that
  was proven; the raw InputBegan path could not be proven through the test harness.
- Girls: on a worm pop, if the player owns `miner` or `fighter`, that girl is cloned into
  `workspace.MineAssist`, walks to the creature and swings (15 damage every fourth 0.25 s step),
  then leaves after 14 s.

### Measured in one sitting
- 30 seams → 530 dust.
- Ten pull: 530 → 280 (450 spent, 8 duplicates × 25 = 200 back), collection `miner:3,fighter:7`,
  pity 10/40 and 10/200, best rank B, eleven rows on the summary card.
- Crab: HP 80 → 46 → 12 → dead; dust 0 → 6; live 7 → 6.
- Worm: spawned at a dark seam, HP 120 → 75 → 0; assist `Assist_Girl_miner` / `Assist_Girl_fighter`
  present beside the seam each time; health 100 → 44 → 12 at the floor test.

### Not proven or weak
- No clean photo of a girl landing a hit: the wave that spawned the assist also had the DeepWell
  banner open across the middle of the screen. The state and the damage are real, the picture is not.
- The dark tier reads washed-out white within about 8 studs of a broken seam (bloom plus the fill
  light). The vault floor is fixed; the dark basalt brightness is not.
- `Mine_Swings` attribute counts swings; it exists for testing and can stay.

## Pass 43 state — the toy look pass (landed)

Rule change for this pass only: Material and Color of village parts may change. Nothing is
moved, resized or deleted, and their arena is untouched.

`BetaServer/ToyPalette` runs last in `VillageCavern.start()` and works from an allow list. It
skips `VillageCavern`, `DeepWellPortal`, `DeepWellGirls`, `BETA_Nodes` and characters, and it
leaves Neon, Glass, Ice, Fabric and every material it does not know alone.

| role | how it is found | colour | material |
| --- | --- | --- | --- |
| ground | Grass, LeafyGrass, Ground, or a name with grass/fern/moss/hedge/lawn/turf/bush/crop | leaf `138,206,120` / `112,184,96` | Grass |
| paving | name has street/path/road/court/market/plaza/paving/tile/threshold | cream `250,244,230` / slate `206,212,214` | SmoothPlastic |
| stone | Slate, Rock, Limestone, Concrete, Cobblestone, Brick, Plaster, Marble, Sandstone, Sand | cream `250,244,230` / creamDeep `226,216,196` | SmoothPlastic |
| roof | name has roof/gable/awning/canopy/chimney | coral `242,126,110` / `214,98,86` | SmoothPlastic |
| wood | Wood, WoodPlanks | honey `228,178,106` / `198,148,84` | SmoothPlastic |
| water | Water, or a name with water/pond/falls/river | turquoise `78,224,230` / `52,190,205` | unchanged |

Value steps: the two tones of a pair are picked on a 9-stud grid
(`floor(x/9)+floor(z/9)+floor(y/9)`), so no two neighbouring surfaces get the same value.

Interactables: `PlazaWellHead`, `Shopfront`, `Shop_Sign`, `WellHead` take butter colour and a
`ToyRim` Highlight with a coral outline. The mine mouth, the seams and the Deep Well keep their
own rims; their accent colours already sit inside the palette.

Real counts, 18,517 village parts:

| | before | after |
| --- | --- | --- |
| Slate | 3260 | 0 |
| Rock | 654 | 18 |
| SmoothPlastic | 1788 | 12041 |
| Grass | 4426 | 4544 |
| parts changed | — | 15395 |
| top colour | `115,157,95` x554 | cream `250,244,230` |

Frames in `captures/pass43`: `before-1-street` / `after-1-street` (camera `4240,9,842` to
`4120,2,742`), `before-2-mouth` / `after-2-mouth` (`4360,10,828` to `4360,-4,872`),
`before-3-vault` / `after-3-vault` (`4360,-110,1104` to `4360,-114,1166`), all at ClockTime
15.5, and `dusk-street-2` at ClockTime 17.9 with the 54 window lights on.

Tier 3 is inside `VillageCavern`, so the palette does not touch it; its frame looks the same on
purpose. The vault floor still carries a magenta slab from its own accent light.

## PULL x10

`DeepWell.pullMany` charges 450 once and calls `rollOnce` ten times: same rates, same pity, same
duplicate refund of 25. The client sends `InvokeServer(10)` and draws a ten-row summary card with
the best rank and the pity after. Syntax clean, **not played end to end**: 450 Gem Dust is 45
seams and one session can reach only 33 (330). To prove it, lower the cost, raise the dust per
seam, or play two sittings.

## Pass 42 state

| item | numbers |
| --- | --- |
| portal | (4240, 0, 800), ring 14.4 across, beam 80 tall, sign `DEEP WELL`, 4 rune stones |
| girls | Mica at (4231, 0, 807), Riya at (4249, 0, 807), 22 and 21 parts |
| window lights | 54 PointLights, range 11, brightness 0.55, inside existing `Window light` panes |
| tier 1 | fill amber 255,186,112 at 1.15, seam glow 0.75, seams now (150,225,200) |
| tier 2 | fill blue-white 186,212,255 at 0.95, seam glow 0.9, seams now (110,200,255) |
| pull 1 | rank A, NEW, MICA, dust 50 → 0, pity A 0/40, S 1/200 |
| pull 2 | rank C, DUPLICATE +25, MICA, dust 55 → 30, collection miner:2 |
| pull 3 | rank C, DUPLICATE +25, MICA, dust 74 → 49, collection miner:3 |
| pull 4 | rank S, NEW, RIYA, dust 93 → 43, pity 0/40 and 0/200 |
| dust per seam | 10 (11 if the Miner is owned), granted on the server when `Spent` flips |

## How the Deep Well is built

`ServerScriptService/BetaServer/DeepWell` owns everything that matters: the portal, the Gem Dust
ledger, the roll, the pity counters and the collection. `StarterPlayerScripts/BetaClient/DeepWellClient`
only draws: the Gem Dust chip, the banner screen, the reveal card and the collection line.

- Rates: C 60, B 28, A 9, S 2.5, SS 0.5. Cost 50 Gem Dust per pull.
- Pity: 40 pulls forces A or better, 200 forces S or better. Both counters are saved.
- Duplicate: the girl is already owned, so the card says DUPLICATE and 25 Gem Dust comes back.
- The pull is a `RemoteFunction`; the server rolls, the client draws. There is no client roll.
- Gem Dust comes from mining only. `VillageCavern` connects a second listener to every cavern
  seam prompt: when `Spent` flips to true it calls `DeepWell.addDust`, once per break.
- Girl rigs: blocky parts, clothes on the body, no skin, faces drawn with a SurfaceGui. Idle
  breathing, walk and cheer run on a Heartbeat loop; they turn to face the nearest player in 34.

## Not proven

- **Rejoin persistence.** `DataStoreService` answers `StudioAccessToApisNotAllowed` in this
  Studio (both their `HiddenGemsBeta` store and ours are refused), so the profile lives in memory
  for the session only. The DataStore code path is written and guarded, but it has not run.
  Fix: Game Settings → Security → "Enable Studio Access to API Services", or test on a
  published test place.
- The x10 button is greyed on purpose and says COMING SOON.
- The portal at night is readable at about 40 studs, not yet measured at 100.

## Pass 41 state

- Drift: `Promenade_Bedrock`, `PromenadeOuter_Bedrock` and the `Wellmouth cliff` parts are solid
  from y 10 down to −420 over z 862–1078. They go into collision group `CavernSolid`, which does
  not collide with the player. Nothing in the village moved, resized, deleted or re-coloured.
- Tiers are 30 wide (timber, dark), the vault 36. The character holds still at 60 frames in all
  three tiers.

## Pass 46 - physical mining, mine mood, wayfinding

Code:
- `src/server/PhysicalMining.luau` (new): four seam stages INTACT / CRACKED / CHIPPED / BROKEN from real swings, cracks and chunk loss on the face, a chip per hit that falls and fades, per-material sound (stone 1.15, timber 0.75, vault 1.85 pitch on `rbxassetid://6895079853`), shake for timber, flash for crystal, collapse into chunks, gem core pops in rank colour and is picked up by touch, tool tiers 1-5 (gap 0.62 / 0.52 / 0.44 / 0.38 / 0.32, every third hit double from tier 3), nudge back and 60 ms hit-stop, prints `[Mining] ... swing n/4 stage=... tier=... pick=...`.
- A physical break calls `MiningService._hit` (dust, `BETA_Cores` card) and pays `DeepWell.addDust` itself with `DUST_BY_TIER`, because the prompt never fires on a swing. Printed as `[Dust] seam ... paid 10, dust now 10`.
- `MineLife`: remotes `Impact`, `Pickup`, `CorePop`; `Swing` now carries the camera look vector and calls `PhysicalMining.strike`.
- `MineLifeClient`: wind-up / strike / follow-through on `RightShoulder`, trail part in the pick tier colour, hit-stop on the breaking blow, core pop flash, `CORE COLLECTED`, and a client mine mood (below y -20: haze 0.95, density 0.34, brightness 0.86, warm ambient; above: 0.45 / 0.18 / 1.5).
- `VillageCavern`: `applyPalette` now Haze 0.45 / Density 0.18 (town crisp). `Wayfinding` model: beams over the mine mouth (4360, 872) and the well (4195, 782), 4.2 x 170 studied with name labels, plus a two-sided quest board at the spawn (4000, 10, 808): "FOLLOW THE BEAMS / VIOLET: MINE TURQUOISE: DEEP WELL". Nothing in the village moved.

Numbers (Studio play, live):
- Seam_timber_1 4348,-29,910: 0/4 INTACT, 1/4 CRACKED, 2/4 CHIPPED, 3/4 BROKEN, 4/4. `[Mining] seam broke in 4 hits`.
- Break pays: dust 0 -> 10, `Cores` 0 -> 1, card "Tier 2 core / Grade II of 5".
- Core popped at the seam and was picked up by touch: cores left 0.
- Atmosphere: village haze 0.46 density 0.18 brightness 1.49; mine haze 0.94 density 0.34 brightness 0.86.
- Frame time with effects on: 60 frames in 1 s, 16.7 ms per frame.

Captures `captures/pass46/`: stage-0-intact, stage-1..4, reaction-dark, reaction-vault, core, pickup, mine-interior, village-dusk, spawn-beams, spawn-wide, village-beam, hud-viewport.

Not done:
- Real 1280x720 HUD photo. The bridge has no window resize, so it needs the manual Device step in `docs-720p.md`; the HUD photo here is the normal 2449x1106 viewport.
- The neon beams read pale under the crisp sun (violet looks warm white, turquoise pale blue); the name labels carry the meaning instead.
- Rejoin persistence still unproven (DataStore blocked in Studio).

## Pass 47 - the animated world

Code:
- `src/client/WorldMotion.luau` (new, one LocalScript, one `RunService.Heartbeat`): every effect lives in `workspace.WorldFX` and is made once. Lists grow from `workspace.DescendantAdded` plus a re-scan only when the player has moved 50 studs, because the world streams.
  - Waterfall: the sheet lanes are grouped by z, the lane with the tallest drop is the curtain (found 3974,-336,-748, 81 wide, 94 tall). 40 pooled streaks scroll the face in 14-26 stud verticals, 3 foam bands travel lip to base on their own phases, 3 dark lanes breathe, 2 splash rings pulse at the base, lip and base spray, one drifting mist cloud (wind drift 7,1.5,9), and one looped water sound at the base (built-in swim clip at 0.55 speed, since uploads are not allowed) with rolloff 12..240.
  - Water everywhere (fixed in this pass: the wash guard returned before building): a slow drifting quad and a shore wash line on every `ReachStream` and `Jade spring pool` (18 surfaces).
  - Plants: 192 plant models found at spawn and more as they stream; a 10 models per frame round robin, phase offset from world position, so the swell travels across the town.
  - Fire and light: lantern and window light flicker on 10 nearest per frame, chimney smoke on the first 8 chimneys (86 in the place), forge glow pulse at `Forge_Mass`.
  - Gems: intact seam shards shimmer, crystals get a pulsing PointLight inside 150 studs, loose `GemCore` parts get a sparkle emitter and a bob inside 70 studs once the pop tween ends (`Landing` attribute).
  - Distance: waterfall 320 studs, water wash 160, plants 120, lanterns 120, seams 90, crystals 150, cores 70, smoke 220, forge 220.
- `PhysicalMining`: the core gets `Landing = true` for 0.5 s so the bob does not fight the pop tween.
- `VillageCavern`: the wayfinding beams are SmoothPlastic now (violet 128,52,214 and teal 14,146,168) with the name labels, so violet reads violet from the spawn.

Numbers (Studio play):
- Falls: face 3974,-336,-748, width 81, height 94, built from 20 sheets in the tallest lane of 480.
- Effect set after the wash surfaces exist: 106 parts + 8 particle emitters (38 waterfall, 62 water wash, 6 anchors).
- Frame time with everything on: 60 frames in 1 s, 16.7 ms.
- Tier swing counts in one second of rapid clicks: pick 1 +3, pick 2 +3, pick 3 +6, pick 4 +6, pick 5 +6 (the gate is 0.62 / 0.52 / 0.44 / 0.38 / 0.32 s).

Captures `captures/pass47/`: falls-0..3, falls-foam-1/2, falls-base, falls-mist, pool-wash, sway-a, sway-b, town-dusk-a, lantern-flicker, sunset-b, smoke, seam-shimmer, trail-0..2, core-glow, core-sparkle, reaction-dark, reaction-vault, tier-1..5.

Not done:
- Real 1280x720 HUD photo, same blocker as pass 46: the bridge cannot resize the Studio window. `docs-720p.md` holds Master's step (Test tab -> Device -> 1280x720 -> Play).
- Water sound is a looped built-in swim clip, not a waterfall recording.
- Lantern flicker and plant sway cannot be proven by a still; only the frames and the code show it.

## Pass 48 - the town people

Code:
- `src/server/TownFolk.luau` (new, ModuleScript, started from `VillageCavern` after `BibleSweep`): nine people built the way the Deep Well girls are built - anchored parts in R6 proportions, face, hair, hat, apron / hammer / broom / lantern, name plaque and a line. No Humanoid, no seam attribute, no creature attribute, so the pickaxe cannot target them and the creature counts never see them. All parts `CanCollide = false`, so they cannot block a door or a path.
- One 10 Hz loop drives pose, walk, look-at and the bubble. A person turns to face the nearest player inside 12 studs and shows the bubble inside 11 studs.
- Walkers follow two round loops with a floor check at every waypoint, and each waypoint arrival is printed.
- Name plaques and bubbles are small surface boards on the head, not BillboardGuis: billboards do not draw in this Studio client at all, while surface text does.
- Placement: each standing person is checked with a 2.4 x 4.2 x 2.4 clearance box and moved around a short ring until clear.

Numbers (Studio play):
- 9 people, 280 parts: Marlow (shop), Ida and Nell (queue), Sedge (well), Bram (forge), Toby and Rowe (walkers), Pip (sweeper), Ottilie (sitter).
- Clearance `clear true` for all nine; nearest doorway 111, 114, 116, 119, 134, 152, 153, 228 and 303 studs.
- Loops: Toby 4100,800 -> 4140,800 -> 4140,770 -> 4100,770; Rowe 4000,806 -> 4060,806 -> 4060,782 -> 4000,782.
- Lines, all 12 words or less: "Tools and lanterns, all of it good." / "I have been waiting all morning." / "One lantern is all I need." / "Dust wakes the Deep Well." + "Girls come out and fight beside you." / "Cores for me, better picks for you." / "Fine day for walking about." / "The falls are loud today." / "Somebody has to keep this street clean." / "Good spot to watch the well."

Pass 47 gaps closed:
- Swing trail lasts 0.42 s now and is photographed in the air (`trail-air-0`).
- The water loop is muted (`Volume = 0`): a swim clip at 0.55 speed does not read as a waterfall, so it stays silent until a real water asset is allowed.

Captures `captures/pass48/`: shopkeeper-close, shop-queue, queue-close, queue-two, well-keeper, smith, toby-a/b, rowe-a/b, pip-a/b, ottilie-a/b, trail-air-0..3, trail-0..3.

Not done:
- The look-at is shown by the person facing the camera in the close frames, but no frame pair proves the turn over time.
- Name plaques are small and sit under the HUD bar in close frames.
- Real 1280x720 HUD photo still needs Master's Device step in `docs-720p.md`.

## Pass 49 - everybody on the standard R15 character

Code:
- `src/server/People.luau` (new, shared builder): `Players:CreateHumanoidModelFromDescription(desc, R15)` gives a real Humanoid for every person, so the stock idle, walk, sit and cheer animations run from the public R15 ids (507766666, 507777826, 2506281703, 507770677). Body colour, height and width come from the HumanoidDescription, so nine people differ; hair, a hat, a face, a name tag and a line are small welded parts and surface boards. Role props are welded: Marlow an apron, Bram a hammer, Pip a broom, Sedge a lantern, Ottilie a stool.
- `src/server/TownFolk.luau` rewritten to build through `People.build` with `People.stand`, `People.walkLoop` and `People.sit`. No part-built bodies remain, so there are no doubles.
- `src/server/DeepWell.luau`: `buildGirl` now builds on the same R15 rig with her accent colour on the shirt and a gem on the chest; the old part body and its pivot loop are gone. Girls keep their `Girl_miner` / `Girl_fighter` names for MineLife and the palette sweep.
- Placement puts the feet on the floor from the rig's own foot part, so nobody floats or sinks.

Numbers (Studio play):
- town 9 rigs, 9 Humanoids, 199 parts; girls 2 rigs, 2 Humanoids, 44 parts.
- Clearance `clear true` for all nine and the nearest doorway per person: 111, 114, 116, 119, 134, 152, 153, 228, 303 studs.
- Loops: Toby 4100,800 -> 4140,800 -> 4140,770 -> 4100,770; Rowe 4000,806 -> 4060,806 -> 4060,782 -> 4000,782. Waypoint arrivals print `[People] <name> reached waypoint n`.
- Walkers finish their loops: `Toby reached waypoint 2,3,4,1,2,3,4` and `Rowe reached waypoint 2,3,4,1,2` in one 40 s run. A humanoid often gives up 3-5 studs short, so `People` reissues `MoveTo` with a 3-stud step every 0.8 s, and after eight nudges steps the root 4 studs along the line; the arrival radius is 4 studs.
- The build has two gem girls, MICA and RIYA, not four: there is no third or fourth girl in the data.

Captures `captures/pass49/`: <stem>-front and <stem>-side for marlow, ida, nell, sedge, bram, toby, rowe, pip, ottilie, mica, riya; scale-with-player; turn-before; turn-after.

Not done:
- The turn pair is weak: both frames show Marlow facing the camera because his home already faces the plaza.
- Boards above the head are small surface boards, not engine nametags, because this Studio client does not draw billboards or nametags.
- Real 1280x720 HUD photo still needs Master's Device step in `docs-720p.md`.

## Pass 50 - guidance and quests

Code:
- `src/server/Guidance.luau` (new): the five-step opening chain, the exact spot each step wants, the four quest givers, and three field tasks on their own timers. The server owns every count and publishes it as player attributes (`Q_Title`, `Q_Line`, `Q_Prog`, `Q_Reward`, `Q_Accepted`, `Q_State`, `Q_Target`, `Q_Beam`, `Q_Where`, `Q_Daily`, `Q_D1_*`, `Q_D2_*`, `Q_D3_*`).
- `src/client/GuidanceHud.luau` (new): the quest panel under NEXT (title, one line, progress, reward on the right), the field-work panel, one gold world marker (soft column, ground ring, facing label) built on the client only, and the 30 s idle pulse.
- Chain: break your first seam (10 dust), break five seams (15), reach dark basalt (20), earn 50 dust (25), pull your first girl (30). A step only completes once it is accepted, so nothing is skipped, and no step gates mining or the Deep Well.
- Givers: the quest board and its post, Marlow, Sedge and Bram each carry a ProximityPrompt "Accept quest", enabled only while the current step is offered.
- Field work after the chain: break 20 seams (40 dust, 15 min), defeat 3 creatures (30 dust, 20 min), clear a whole tier (60 dust, 30 min). The timer is printed in words; a missed window just rolls over.
- Small fixes: Ottilie moved to 4210,795, clear of the well rim, so her legs no longer clip it.

Proof (captures/pass50/): step1-start, step2-offer, offer-marlow, step3-mine, step3-dark, step5-offer, field-work, idle-pulse, marker-far, fix-ottilie, fix-ottilie-side, turn-before, turn-after.

Printed state, real play (E taps at the prompts, seams broken through the seam prompts, one real pull through `DeepWellRemotes.Pull`):
- start: `step=1 state=step prog=0 of 1 title=BREAK YOUR FIRST SEAM reward=+10 dust`
- mid: `step=2 state=step prog=3 of 5`, then `step=3 state=offer prog=1 of 1 title=GO DOWN TO DARK BASALT`
- finished: `[Guide] Mundane_Lion finished the opening chain | chain finished 5/5 | counts breaks=7 dust=50 pulls=1 kills=0`
- field work: `seams 0/20 resets in 14 min | beasts 0/3 resets in 9 min | sweep 0/1 resets in 29 min`
- idle pulse: `[Guide] idle pulse fired after 30 s at 22:25:15`, and the HUD attribute read `fired at 22:25:15 after 30 s`.

Known gaps:
- The board's own prompt was created and enabled, but my E press at the board did not accept in two tries; the Marlow and Sedge prompts did accept. Not fixed.
- Step 4 has no dedicated photo; the frame named step5-offer was taken while step 5 was offered.
- The marker close-up does not read well because the marker sat inside the Deep Well portal glow; only marker-far shows it clearly.
- Bram beside the forge flames was not framed; fix-bram-forge shows him from behind.
- The turn pair is Marlow: she starts facing her shop wall (profile to the camera) and turns to face the player in the second frame.
- The screenshots cannot drive the camera: `CameraType.Scriptable` is overridden by the default camera each frame, so every frame is the player's own third-person view.

## Pass 51 - Seam Rush, and the board prompt fix

Board fix: a ProximityPrompt on the thin quest board and post was created and enabled but never shown to the client (a control prompt on a thick part at the same spot fired at once, with a probe on both `ProximityPromptService.PromptShown` and `PromptTriggered`). `Guidance` now also builds a low wooden tap pad (`QuestBoardTap`, 7 x 1.2 x 3) at the foot of the board and puts the "Accept quest" prompt on it. Proof: `[Guide] Mundane_Lion accepted step 2 five_seams` from one real E press at the board, with the step offered before and accepted after.

Code:
- `src/server/SeamRush.luau` (new): a rich vein opens every 300 s in a random tier, open for 90 s, 3x hits (12), triple pay (30/45/75), always drops a core, carries a 260-stud gold beam with a RUSH sign and a glow, and closes on its own. The heavy core welds above the player's shoulder, walk speed 12.8 instead of 16 (-20%), and banks within 14 studs of Marlow's shop.
- `src/client/RushHud.luau` (new): one line for the announcement ("RUSH - TIMBER WORKINGS · 69 s left · triple dust") and one line while a core is carried. No sound, no popup.
- `PhysicalMining.luau`: a rush seam pays through `SeamRush.paid`, so the triple replaces the normal tier pay.
- `VillageCavern.luau`: starts `SeamRush` after `Guidance`.
- A `ServerStorage.RushControl` folder holds BindableFunctions Open/Report/Close, so a Studio session can drive the real running round.

Proof (captures/pass51/): rush-beam-far, rush-beam-near, rush-still-open, rush-closed, rush-core-held, rush-core-banked.

Printed state:
- `[Rush] open at 22:49:48, round 4, tier timber at 4360,-32,914, 12 hits (3 x 4), pays 30, open for 90 s`
- T0 `left=89 s` seam present, T+60 `left=27 s` seam present, T+95 `rush closed`, seam gone, `[Rush] closed at +91 s (the window ran out), tier timber`
- `[Rush] triple dust paid: 30 for Mundane_Lion (3 x 10), dust now 30`
- `[Rush] Mundane_Lion carries the heavy core, walk speed 12.8 (was 16.0, -20%)`, banked `walk speed back to 16.0`
- The five-minute cycle fired on its own: `open at 22:49:22` after `[Rush] next opens in 300 s`.

Known gaps:
- The far beam photo shows the gold column small and partly behind the town's own geometry.
- The rush seam is a clone of a tier seam, so it looks like its tier with a glow and beam rather than a unique vein.
- Two hit counters exist side by side (MiningService per player and the seam's Hits); a break takes the full 12 presses for one player, verified, but a second player starts his own count.

## Pass 52 - The Claim and the Shelf

Code:
- `src/server/Claim.luau` (new): scans for flat clear ground past the shop and builds 6 plots, each a 20 x 20 stud square with a low fence, a three tier shelf, a hoist (two uprights, a bar and an arm that tips up), a sign post with four text lines, and two thick tap pads (claim and collect). Claiming is free, instant and one per player. The shelf takes the player's best core (`Save.profile.cores`) and best girl (`DeepWell.state.collection`); the sign reads "name · PLOT n", the core label, the trickle rate and the girl's name. The trickle is 1 + 0.4 x gem grade + 1.2 for a girl, capped at 12 dust a minute, paid every 30 s. Offline crew banks the same rate for at most 8 h and the sign reads "8 h of dust waiting: N"; one tap collects it. A `ServerStorage.ClaimControl` folder holds BindableFunctions Report/Claim/Refresh/Pay/Simulate/Collect so a Studio session drives the real plots.
- `src/server/VillageCavern.luau`: starts `Claim` after `SeamRush`.
- `src/server/SeamRush.luau`: the rush is now its own vein, not a tier seam clone: a jagged dark boulder of four tilted chunks, 14 thin neon gold cracks on its face, a leaning "RUSH" board standing in the rock and a small glow, all under a beam raised to 340 studs and nudged 6 studs toward town.

Proof (captures/pass52/):
- claim-row: the row of plots from the town path, boards PLOT 1 to PLOT 5 in frame, fences and hoists.
- claim-plot, claim-sign, claim-shelf: one plot up close; the claimed board reads "Mundane_Lion · PLOT 2", "Tier 2 core (II)", "trickle 2.6 dust a minute", "girl RIYA".
- hoist-down / hoist-up: the same frame before and during a payment; the arm centre goes from y 8.27 to y 9.42, the hook from 7.50 to 8.87 and the rope from 7.55 to 9.84.
- claim-offline: the board reading "8 h of dust waiting: 1248".
- rush-vein-near, rush-vein-100, rush-beam-spawn.

Printed state:
- `[Claim] plot 1 at 4210,0,720 clear of the nearest doorway Door step 176 studs` ... `plot 6 at 4310,0,730 ... 128 studs`, then `[Claim] 6 plots built past the shop, cap 12 dust a minute, offline cap 8 h`.
- `[Claim] Mundane_Lion claimed plot 2 at 4230,0,730, trickle 1.0 dust a minute (cap 12)` from a real E press on the claim pad.
- Rate after a core and a girl: `rate 2.6` (1 + 0.4 x 1 + 1.2), sign line `trickle 2.6 dust a minute`.
- `[Claim] plot 2 paid 1.30 dust (2.6 a minute), hoist arm from y 8.3 to y 9.4, hook y 8.9`.
- `[Claim] plot 2 simulated a return after 8.0 h: 2.6 dust a minute x 480 min = 1248 waiting (cap 8 h)`, then `[Claim] Mundane_Lion collected 1248 dust of offline crew, dust now 1385.1`.
- Rush: `[Rush] open at 23:34:23, round 1, tier timber at 4361,-32,934, 12 hits (3 x 4), pays 30, open for 90 s`. 12 hits at the real tier 1 cadence: 12 x 0.62 = 7.44 s. Measured wall clock for the same 12 key presses through the test bridge: 10.44 s, because the bridge adds about 0.25 s a press.

Known gaps:
- The rush vein opens inside the cavern tiers, and every free spot found sat against a cavern wall: rush-vein-near is jammed against bedrock and rush-vein-100 looks into rock, so "reads from 100 studs" is not shown. The beam shot from the spawn shows a gold column rising past the rooflines, but the vein itself is not readable in any pass 52 frame.
- DataStore is blocked in Studio, so plot ownership and the offline clock are not persisted across a rejoin; the 8 h cap is proven with `Claim.simulateReturn`.
- The plot 2 board in hoist-down/hoist-up reads "shelf of finds" because that session claimed the plot after the shelf items were earned in the earlier session.

## Pass 53 - Equipment for the girls

Code:
- `src/server/GirlGear.luau` (new): three sockets (head, hands, charm), five grades with the bible colours, one stat per socket (health / dust per hit / ability charge). Items come from three places only: a broken seam drops a tool, the rush core bank at Marlow's shop drops a charm, a killed creature drops a helmet. Each item is a real part welded on the girl in the world: helmet on the head, pick in the right hand, charm on the chest, coloured by grade (S and SS glow). `ServerStorage.GearControl` has Grant / Equip / Best / Clear / State / Look for Studio.
- `src/client/GearPanel.luau` (new): the gear panel, opened from the girl card's GEAR button or with G. Three socket rows with the item, its grade chip and its one stat, plus EQUIP BEST and TAKE ALL OFF. Small and on the right, out of the way of mining.
- `src/client/DeepWellClient.luau`: the reveal card carries a GEAR button that opens the panel on that girl.
- `src/server/PhysicalMining.luau`: every landed hit pays the equipped tool's dust; a break can drop a tool part.
- `src/server/SeamRush.luau`: the core bank drops a charm; `SeamRush.FIRST_SPOT` and `RushControl.OpenAt(tier, spot)` let a test choose the spot of the next round; a "village" tier name and pay exist for a surface vein.
- `src/server/MineLife.luau`: a killed creature drops a helmet.
- `src/server/VillageCavern.luau`: starts `GirlGear` after `Claim`.

Sockets and trades: every girl has all three sockets. Her trade gives full power on her own socket and half on the other: MICA full on hands, half on head; RIYA full on head, half on hands; the charm is full on both. A part only fits its own socket, and a part of the wrong kind is refused.

Proof (captures/pass53/):
- girl-closeup, girl-geared: MICA with a green B helmet, an A tool in her hand and a glowing S charm on her chest.
- girl-before: the same girl with every item off.
- riya-helmet: RIYA with the B helmet.
- gear-panel: the panel with helmet - health, tool - dust per hit, charm - ability charge, each with its grade.
- claim-sign, claim-plot: the claimed plot with the gem and the girl on the shelf in the same session as the claim.
- rush-vein-near, rush-vein-100, rush-beam-spawn.

Printed state:
- `[Gear] Mundane_Lion hands A fitted on MICA: dust per hit 2.5 -> 4.5 (a 4 hit timber seam: 10 -> 18 dust)`
- `[Gear] Mundane_Lion head B fitted on RIYA: health 100 -> 140`
- `[Gear] Mundane_Lion charm S fitted on MICA: ability charge 100 -> 145`
- `[Gear] Mundane_Lion fitted the best gear on MICA: helmet +40 health, tool +2 dust per hit, charm +45 ability charge`
- `[Gear] refused: MICA's charm socket takes a charm. A tool will not fit.`
- `[Gear] Mundane_Lion's gear is on MINER: B helmet (CREATURE)|A tool (SEAM)|S charm (BANK)` and `Look` lists Gear_helmet, Gear_helm_brim, Gear_helm_crest, Gear_tool_handle, Gear_tool_head, Gear_tool_band, Gear_charm_cord, Gear_charm.
- `MICA[helmet=B helmet (CREATURE),tool=A tool (SEAM),charm=S charm (BANK)] hp 120 charge 145 | RIYA[...] hp 140 charge 100`
- A core banked in the new pass: `[Gear] Mundane_Lion found a B charm (BANK), +20 ability charge`.
- `[Rush] open at 23:53:11, round 4, tier village at 4240,0,762, 12 hits (3 x 4), pays 30, open for 90 s`.
- Claim in the same session as the shelf: `[Mundane_Lion · PLOT 2] [Tier 2 core (I)] [trickle 2.6 dust a minute] [girl RIYA]`.

Known gaps:
- The vein-on-open-ground photos missed. The vein opened on clear paving at 4240,0,762 and I aimed the camera at the plots instead, so rush-vein-near and rush-vein-100 show the plot row, not the vein. Only the earlier frame shows the gold beam and its cap above the rooflines; the vein itself is readable only in a close frame with the camera jammed against the rock.
- The gear is shown on the two shared world models, so one player's outfit is what everybody sees; the equipment state itself is per player.
- Item drops, health and charge are new numbers with no fight or ability behind them yet: the charm only changes the charge cap.
- Gear is not saved, and neither is the plot (see below).

DataStore answer (not enabled):
- Claim already asks for a store (`store = DataStoreService:GetDataStore(STORE)`) and writes each plot with `SetAsync("plot_" .. index, { owner, name })`, but nothing ever reads it back, and the offline clock uses `lastSeen`, a table in server memory. So today a rejoin keeps neither the plot nor the hours away.
- One line starts it: after the plots are built, `plot.owner = (store:GetAsync("plot_" .. plot.index) or {}).owner`. The offline clock needs the timestamp saved with it for the math to work, so that is a second line: store `last = os.time()` in `savePlot` and set `lastSeen[plot.owner] = saved.last` on start. DataStore is left off.

## Pass 54 — canon rename, economy table, save-on-cut, plot flag

- Backup first: tag `pre-canon` and branch `backup/pre-canon` at `83b93b0`, both on origin (checked with `git ls-remote`).
- Rename is text only, done by a transformer that touches double-quoted strings and `--` tails, never identifiers. 17 files changed. `dust` -> Shards, `town`/`village` -> Wellmouth, MICA -> Mica Vale, RIYA -> Pippa Posy. The exact token `"village"` is skipped: it is the seam tier id used as data (`SeamTier`, `DUST_BY_TIER.village`, `TIER_RANK.village`, `PAY.village`, `OpenAt` default). Object names (`VillageCavern`, `TownFolk`, `DustChip`, attributes `PaidDust`, `DW_Dust`) keep their words because they are identifiers, not text.
- `src/shared/GemkinData.luau` (new, pushed to `ReplicatedStorage.Shared.GemkinData`): six families with exact colours (Ember, Tide, Verdant, Gale, Umbra, Radiant), and three starters with grade (PROPOSED), mood, two greetings, two Field Guide lines and card ids. Mica Vale is Verdant, Pippa Posy Radiant, Tavi Flint Ember (data only, `model = false`, no rig in the world). DeepWell girls now carry `family` and `starter`, names read Mica Vale / Pippa Posy.
- `src/shared/Config.luau` (new in the repo, pushed to `ReplicatedStorage.Shared.Config`, version `canon-0.1`): the whole economy block `Config.economy` with comments and PROPOSED marks, plus `Config.savePlots = false`. Written table in `docs/ECONOMY.md` (1105 words).
- Systems read Config now: VillageCavern `DUST_BY_TIER`/`DUST_PER_SEAM`, SeamRush `PAY`, MineLife creature pay, PhysicalMining swing gaps, DeepWell pull costs and refund, Claim trickle and offline caps. What cannot move yet is listed in `docs/ECONOMY.md` section 7 (GirlGear per-hit gear pay, Deep Well pity counters, per-node `Pick` attribute).
- Save bug: `MiningService` used to save a cut core only 35% of the time (and then only on leave). Now `Save.save` writes at once and prints what it wrote; `MiningService` saves the moment the core is cut. `src/server/Save.luau` and `src/server/MiningService.luau` are now in the repo. Proof from Play: `[Save] core cut for Mundane_Lion, saved now=false cores=1 shards=0 pick=1` (store=false because Studio blocks DataStore; the table is the profile).
- Plot persistence behind one value: `Claim.savePlot` returns early unless `Config.savePlots`, `Claim.restorePlots` reads each `plot_<n>` and the saved `last` clock, and `Claim.start` calls it. Play prints `[Claim] plot saving is off (Config.savePlots = false); plots live for this session only`.
- Studio: all 24 modules pushed, Play ran clean, `Config.version=canon-0.1`, 16 economy keys, 6 families, 3 starters with card ids, `Cavern.DUST_BY_TIER.vault=25`, `Claim.TRICKLE_CAP=12`, `OFFLINE_CAP=28800`, HUD reads `0 SHARDS` / `+10 Shards`, and a real cut through the tutorial prompt made `cores=1`.
- No geometry moved, nothing deleted, no publish, no uploads.

## Pass 55 — the look: rustic Wellmouth, lit by fire

- `src/server/RusticLook.luau` (new, 863 lines, started last from `VillageCavern`): one run paints, lights, raises the walkways and dresses the town. Set `workspace.HG_LookOff = true` to get the pre-look town for a before frame.
- Repaint: colour and material only, never position, size or parent. 9282 parts repainted, 380 already matched, 13 groups left natural (5 never-touch groups + 8 nature groups). Rules: name first (roof -> rusted sheet or dark timber, timber -> WoodPlanks, stone/floor -> Slate, iron -> CorrodedMetal, cloth -> Fabric, windows -> Glass), then a stable position hash so an unnamed part keeps the same palette slot every run.
- Light: 86 lanterns along D1_RimPlaza and HG_Town_G2_Street (a ring at 30-stud steps on the plaza, a line every 30 studs on both sides of the street), each with post, arm, iron hook, cage and a warm PointLight; 3 braziers in the workings; 3 lantern strings over the street; a candle shrine with three flames. 167 lantern flames and 170 flickering lights from this pass, 411 lights in the place now. Flicker runs on every third heartbeat.
- Dusk: clock 18.1, brightness 1.50, warm ambient and colour shift, pass-45 atmosphere kept, warmed and thicker. The waterfall keeps its own light.
- Heights: a mid terrace on four posts with braces, straps and a rail, reached by an 8-step timber stair off the plaza; a 40-stud rope bridge with hand ropes and end posts over the street, standing on two end decks.
- Props: 2 windlasses at the mine mouth, 3 timber scaffolds with ladders and straps on the tier walls, a bell on a post at the town centre, 3 lantern strings, a cart with a broken wheel, a candle shrine near the shop, crystal crates and ore sacks by the hoist, 24 moss patches on stone walls, 13 clutter clusters (barrels, rope coils, sacks, hanging herbs). Every prop is CanCollide false and clears the pads by 6 studs.
- Proof: 5 before/after pairs in `captures/look/` from the same camera spots (plaza, street, shop, minemouth, tier2 = landing 2 of the descent), shot before and after with the same PivotTo. Town part count unchanged at 16731; PlazaWellHead 4195,3,782.1 and Bank_Threshold 4345.5,12.4,900 unchanged.
- Known issues: the white panels along the street fence still read flat (they are not lanterns and no palette rule names them); only 3 of 5 brazier spots were clear; Studio's software renderer reported 66.67 ms per frame, which is not a phone measurement.
- No geometry moved or deleted, nothing published, no uploads.

## Pass 56 — the three fixes, then the wallets, the bench and the tests

- Fix 1, pale fence panels: name rules for promenade, pad, cap, panel, picket, paling, hoarding and sign (stone slab or painted timber board), plus a guard that turns any near-white sheet to stone. 439 pale fence-line parts were repainted this run.
- Fix 2, the three heights: the route is now one walk, street -> 8-step timber stair (with a hidden collidable ramp under the steps) -> 20x10 terrace -> 78-stud rope bridge over the street -> 14x14 landing -> 8-step stair down. Decks, steps, posts and rails are CanCollide so nothing can fall through; hand rails sit 3.6 studs above the deck. Two joins were closed this pass: the bridge now overlaps both the terrace and the far landing, and the stair top meets the terrace edge.
- Fix 3, braziers: each spot retries up to 8 positions, moving 4 studs into open air, and prints the move. 4 of 5 braziers light now; the two deep spots (4300,985 and 4300,1085) found no clear air in 8 tries and say so.
- `src/shared/WalletLogic.luau` (new, pure Luau): one wallet table, add, spend, no-negative, normalise, save round trip, and the HUD rule (only held currencies show).
- `src/server/Wallet.luau` (new): the profile owns the wallet (`profile.wallet`), every add and spend prints one line, and the wallet publishes to the client as `W_Shards`, `W_Glimmer`, `W_Lumen`. Old saves migrate their shard count into the wallet.
- `src/server/CuttingHouse.luau` (new): a stone plinth, timber bench, iron anvil, chiselled block, a board on two chains and a 0.35 s prompt at 4148,764. A cut takes the core, pays shardPerCut and glimmerPerSeamCut, writes the profile in the same call, and puts the core back if the wallet refuses. A Studio hook `ServerStorage.CuttingControl` fires one cut for a test.
- Wiring: claim trickle and every old `DeepWell.addDust` payout go through the wallet; Deep Well pulls spend Shards and pay 5 Lumen; Seam Rush pays its triple Shards plus 3 Glimmer.
- `src/client/WalletHud.luau` (new): a right-hand column of chips that appear only when the balance is above zero.
- Tests: `tests/wallet.spec.luau`, 21 checks, all pass with `.tools/luau` (add, spend, refusals, no negative, normalise, save round trip, HUD rule).
- Play proof: mined a seam node with real keys (cores=1, `[Save] core cut ... saved now`), cut it at the bench through the hook: `[Wallet] add shards +18 -> 18 src=cut Tier 1 core (II)` and `[Wallet] add glimmer +3 -> 3`, profile saved with cores=0. A claim payout then printed `[Wallet] add shards +1 -> 111 src=deepwell addDust`. HUD showed Shards 18 and Glimmer 3.
- Known gaps: the old DeepWell "0 SHARDS" chip still shows a zero at the top right (the hide edit did not take effect); the bench screenshot does not show the bench clearly; the scripted walk is camera-steered, not a human thumb, and it slipped off the ramp/street, so I cannot claim a clean end-to-end walk yet.
- No geometry moved or deleted, nothing published, no uploads.

## Pass 57 — the loose ends, then the whole cast

- Fix 1, the zero chip: the chip is `dustChip` in `src/client/DeepWellClient.luau`, not the balance label. It now hides whenever the amount is zero, on the tween and on the reset. Proof: `captures/look/zero-shards-hud.jpg` shows the HUD with no Shards chip at all.
- Fix 2, the bench prompt: the prompt was never broken; the harness tapped E for less than the 0.35 s hold. A real key hold fires it: `[Cutting] Mundane_Lion has no cores` came from the prompt, not a hook. The bench itself was buried 2 studs under the plaza deck; `CuttingHouse.start` now takes the highest of the bench spot and the approach spot and adds the 2-stud deck, so the bench stands at 4148,3.4,764. `captures/look/bench-prompt.jpg` shows it.
- Fix 3, the Lumen pull: `ServerStorage.DeepWellControl` has `Seed` (60 Shards into the live wallet) and `Pull`. Proof: `[Wallet] add shards +60 -> 60 src=test seed`, `[Wallet] spend shards -50 -> 10 src=deepwell pull`, `[Wallet] add lumen +5 -> 5 src=deepwell pull`. HUD in `captures/look/deepwell-pull.jpg` shows 10 Shards and Lumen 5.
- `src/server/TownDresser.luau` (new): all nine folk get palette skin, cloth and one warm accent, a sash, and a prop in the right hand (ledger, basket, fish, lantern, hammer, rope, key ring, broom, pot). One Heartbeat drives the work loop per trade (hammer, mend, wipe, stir, sweep, coil, jangle, swing, sort). A 0.35 s loop turns each one to face the nearest player within 12 studs. Print: `[Folk] 9 of 9 dressed in the palette, 9 props moving, facing loop on`.
- `src/server/TownFolk.luau`: all nine lines rewritten in the new words (Shards, Glimmer, Lumen, Wellmouth, Cutting House). No line says dust, town or village; all clean.
- `src/server/CreatureSkin.luau` (new): every creature model with a Kind and MaxHP is skinned to the palette (beetle stone/rust, moth stone/brass, crab rust/stone, worm moss/timber, bat shadow/copper), eyes go Neon warm or cold, a crest part is welded on, and a Heartbeat sways the crest and pulses the eye light. New spawns are caught by DescendantAdded. Print: 7 creatures, 5 kinds, `7 crests moving`.
- Pictures: 9 folk in `captures/cast/Person_*.jpg`, 7 creatures in `captures/cast/CREATURE_*.jpg` and `captures/cast/{RockBeetle,GlowMoth,CrystalCrab,CaveBat}.jpg`. Two work loops: `captures/work/workloops.gif` (6 frames of Bram hammering, 6 of Ottilie stirring).
- Known gaps: the bench prompt bubble does not draw in the captured frame even though the prompt is enabled, Default style and fires; the creature photos for the moth and one bat show the creature small in its tunnel; the folk read orange under the dusk sun; the GIF is 12 stills, not a recording.
- Part C, still untouched (live counts, parts off the palette): HG_HangingGardens 2921, HG_Abyss 1313, HG_CliffFoundations 934, HG_SpringveilFalls 793, HG_Gloaming_Reach 524, HG_Giant_Trees 312, HG_AbyssVeil 243, HG_SwitchbackMistGarden 223, HG_RimGeology 118, HG_TreeSpots 39, HG_RouteRepairs 30, F_SunlitLedge 26, Z_PitBackdrop 6. Partly painted, leftovers: HG_Wellmouth_Workings 314 of 2346, HG_Verdant_Pass 86 of 1679, HG_SunlitQuarter 32 of 456, HG_WellmouthWalkways 28 of 2075, HG_Town_Dressing 18 of 597. Outside the town group: Foliage 711, VillageCavern 422, BETA_Nodes 420, Cabins 387, ConstructionZone 265, Tools 264, ClaimPlots 180, Billboards 90, Props 50, DeepWellGirls 44, DeepWellPortal 27.
- No geometry moved or deleted, nothing published, no uploads.

## Pass 58 — the whole map in one pass

- `src/server/WorldPaint.luau` (new): four batches after RusticLook, colour and material only, no shape, no position, no size, no delete.
- Batch 1, the thirteen big groups: 7214 parts painted (HangingGardens, Abyss, CliffFoundations, SpringveilFalls, GloamingReach, GiantTrees, AbyssVeil, SwitchbackMistGarden, RimGeology, TreeSpots, RouteRepairs, SunlitLedge, PitBackdrop). 268 Neon parts kept as lights.
- Batch 2, the town leftovers: 7031 parts painted across HG_Wellmouth_Workings, HG_Verdant_Pass, HG_SunlitQuarter, HG_WellmouthWalkways, HG_Town_Dressing. 122 Neon kept.
- Batch 3, outside the town group: 2750 parts painted across Foliage, VillageCavern, BETA_Nodes, Cabins, ConstructionZone, Tools, ClaimPlots, Billboards, Props, DeepWellGirls, DeepWellPortal. 108 Neon kept.
- Batch 4, the audit: a sweep then a fresh eye rule over the whole place. Sweep painted 2075 parts the batches had not reached (mostly seamed props and a few aisle faces). Audit: 19820 parts in the world, 260 parts in dressed characters skipped, 0 still plain.
- Total painted 19070. Seam pieces added 0.
- Dark rule: the Abyss, the PitBackdrop and the Gloaming Reach are painted from shadow, soft shadow, dark stone and dark rust only, and every colour is clamped to a luma of 0.34 or less, so the pit stays in gloom.
- Nature rule: moss and timber greens, warm stone, muted water glass. No pale sheet, no plastic, no neon added.
- Pictures in `captures/p58/`: four before/after pairs (pit-gardens, pit-falls, pit-abyss, pit-cliffs), the wide town from above, a street view and the mine mouth, plus five walk shots. The pit pairs were shot with the fog turned down for the photo only (Atmosphere Density 0.02, Haze 0), because the haze hides the pit interior; the fog is restored to 0.30 / 3.0.
- Walk: the player walked from 3800,902 to 3949,736 (the mine mouth) with real W key holds, and the street and mine-mouth shots are third person.
- Decisions for the owner: 498 Neon parts were left as they are (seam cores, the Deep Well portal, lantern panes, the shop glows) because the game reads them as light or as rank; say if you want them painted too. 260 parts inside the nine dressed folk were skipped on purpose.

## Pass 59 — the gem girls become cards

- `src/shared/CardArt.luau` (new): one drawn card, no images. A 2:3 vertical card with a family wash, a brass frame, a crest (leaf, sun or flame on a disc), a shoulders-up portrait built from shapes (hair, head, eyes, brows, mouth, high collar, tunic), the name, the role, the rank badge, the level and the bond bar. Portraits are modest and normal clothes.
- `src/server/GirlCards.luau` (new): met, bond, party (max 3), card or chibi per girl, revealed. The two modelled companions (`DeepWellGirls/Girl_*`) are hidden, not deleted: parts transparent, no collide, no query, lights and blips off. Print: `[Cards] 2 modelled companions hidden, cards on, party of 3, bond 0..100`.
- `src/client/GirlCardsClient.luau` (new): a BillboardGui at the right shoulder (2.1 x 3.15 studs, 2.2 studs right and 4.0 up, gentle bob) that faces the camera by construction; a chibi instead when the player picks chibi (default is the card); the party edge at the right with the other two as small cards, swapped with Q or a tap; the collection page (CARDS button bottom left, or C) showing every girl, greyed if not met, with family colour, rank and bond; the reveal cinematic (3 s, tap or Space to skip).
- Bond is wired to real play: a cut adds 4 to Mica (`src/server/CuttingHouse.luau`), a hit on a creature adds 3 to Pippa (`src/server/MineLife.luau`). At 100 she reveals once; a second 100 prints no reveal.
- Play proof: `[Cards] bond Mica Vale 0 -> 4 of 100 src=cut`; `[Cards] met Pippa Posy (fight)`, `[Cards] bond Pippa Posy 0 -> 3 -> 6 -> 9 src=fight` while a CrystalCrab took 3 hits and died; `[Cards] bond Mica Vale 96 -> 100 of 100 src=cut` then `[Cards] reveal Mica Vale fires once, card is now hers`; a following add at 100 printed no second reveal.
- Pictures in `captures/p59/`: card-shoulder, chibi-shoulder, party-edge, collection-grid, reveal-mid.
- Stone share, from the pass 58 answer: a street-band rule in `WorldPaint.classifyBuilt` puts one part in three between z 856 and 946 into stone grey, warm stone or pale mortar, so the street reads built beside the timber.
- No right-mouse zoom exists anywhere in the build: nothing binds the second mouse button, and the card is the only companion.
- Known gaps: the gear panel still works on stats only, because its models are hidden; Tavi still has no world model and no gear, as decided; the fight bond only rises when the player is the one hitting.

## Pass 60 — chibi on the shoulder, cards following, and the shapes

Part A, the right way round (owner: "what sits on the shoulder is actually chibi versions of the girls"):
- `src/client/GirlCompanions.luau` (new) owns the companion. The lead girl's **chibi** rides the right shoulder by default: about 2 studs tall, her hair colour, her family colour on the skirt, a small crest on the back, eyes, a soft point light, hovering and bobbing, facing out.
- Her **art card** floats out to the right and a little ahead (3.2 studs right, 3.5 up, 4.4 ahead), about 3 studs tall, and follows a smoothed anchor so it lags and turns behind the player as they run. It never sits between the camera and the player.
- Both show at once. **B** switches the floating cards (clean screen), **V** switches the chibi to carry size (1.6x, about 3.2 studs). Prints: `[Companions] chibi on the shoulder, 1 floating cards, cards on, chibi shoulder`, `[Companions] chibi carry size`, `[Companions] floating cards off`.
- Party of three: the lead has the chibi and her card; the other two are floating cards further out and back, fanned (4.5 and 5.7 studs right, 6.8 and 8.4 ahead).
- Default mode is now chibi in `GirlCards.luau`; the collection, the edge stack and the reveal are unchanged. Nothing binds the right mouse button.

Part B, the shapes (`src/server/RusticForms.luau`, new, started from `VillageCavern`):
- Trees: 102 rebuilt as gnarled, leaning, split-trunk trees: root flares, two trunk sections, three heavy boughs, five overlapping flat canopy slabs in moss and olive, three bare tips, four strands of hanging moss. One in 13 is a landmark at 1.8x, one in 17 is dead with bare limbs only. 367 old lollipop canopies and straight trunks hidden (transparency 1, shadow off, collision untouched). 2052 new parts.
- Rocks: 60 boulder spheres broken into 180 ledges and slabs. 60 spheres hidden.
- Silhouettes: 70 roof ridges, 24 fence braces, 15 crate iron bands, 40 water kerbs.
- Print: `[Forms] done: 2381 new parts this pass`.

Audit of default forms still left (spheres and big cubes, by part name in `HG_Town_G0`): spheres/RimLeaf=366 spheres/GiantCrown=156 spheres/Flower=147 spheres/Ivy=116 spheres/Balcony flower=108 spheres/Cloud=98 spheres/Leaf tuft=90 spheres/Shrub=81 spheres/Soft cloud shoulder=72 spheres/Berry flower=54 spheres/Layered green crown=48 spheres/Lawn flower=45 spheres/Vine leaf=45 spheres/MistBank=45 spheres/Wall ivy=45 spheres/Blossom=44 . Biggest: GiantCrown 156, RimLeaf 366, the flower and blossom balls (147 + 54 + 45 + 44), the clouds (98 + 72), shrubs 81, ivy and vine leaves (116 + 45 + 45), balcony flower 108.

Pictures in `captures/p60/`: before/after tree-a, after tree-b, tree-c, cave-mouth, town-wide; a-chibi-shoulder, a-card-trailing, a-chibi-carry, a-party-fan, a-cards-off; audit.txt.

Not done: tree-b and tree-c before shots were taken from poor angles (inside a beam and inside the cave mouth), so those pairs are weak; only tree-a is a clean pair.

## Pass 61 — the roster, 43 girls from one table

- `src/shared/Roster.luau` (new) holds every girl as one row: id, name, family, rarity, role, signature ability, hair, skin, cloth, hair style, find zone and slot. Cards, chibis, the collection, the party and the find spots all read from it. A 44th girl is one line.
- 43 rows, five tiers, counts printed: `[Cards] roster: 43 girls, Prism=2 Radiant=4 Lustrous=7 Polished=12 Rough=18`. Six families spread across the tiers. Starters kept: Mica Vale (Rough, Verdant), Pippa Posy (Polished, Radiant), Tavi Flint (Rough, Ember).
- Bond by tier, slowest at the top: Prism cut 1 / fight 1, Radiant 2/2, Lustrous 3/2, Polished 4/3, Rough 5/4. The cut and the fight call the roster amount now (`GirlCards.addBond(player, "mica", nil, "cut")`).
- Card art from the row: family wash, family crest (flame, wave, leaf, feather, moon, sun), portrait with hair style, name, family and role, rarity gem, level, bond bar. Rarity is the frame: Rough thin, Polished brass, Lustrous thick with a gem, Radiant gold with corner diamonds, Prism white double frame with a white band and a white top strip.
- Chibi from the row: her hair, her family skirt and collar, crest on the back, height by tier (Rough 1.9 to Prism 2.4 studs), and the shoulder offset grows with her height.
- Collection page: grouped by rarity, top tier first, a count per tier (`PRISM 2 / 2`), a family filter row, a bond bar on every card, greyed with her find spot if not met, one scroller so it works on a phone.
- Found in the world: 37 find spots built (plinth, crest, name board). Walk within 14 studs and she is met. Print: `[Cards] finds: 37 placed in the world, 6 waiting on a route`.
- Not placed yet, because the Great Tree route does not exist: Orla Quill (Prism), Brannoc Wisp (Radiant), Ode Ashby (Lustrous), Sera Thistle (Polished), Dora Penry (Polished), Ede Prowse (Rough). The other 37: Wellmouth street 11, plaza 7, Cutting House bench 5, mine mouth 8, bottom of the mine 6.
- Proof: `captures/p61/` — c-tier-prism, c-tier-radiant, c-tier-lustrous, c-tier-polished, c-tier-rough, c-card-sable, c-card-orla, c-card-ines, c-card-brannoc, c-chibi-prism-sable, c-chibi-prism-orla, roster.txt.
- Not painted this pass, as asked: the default spheres from the pass 60 audit.

## Pass 62 — the last balls, and the Great Tree climb

Part A, `src/server/RusticShapes.luau` (new), started from `VillageCavern` after `RusticForms`:
- Crowns: 570 balls hidden, 4560 plates. Five overlapping tilted layers per crown, dark olive to umber, plus a notched outer plate per layer so the edge is ragged. Landmark crowns are wide (ball width x 1.45) and read from the plaza.
- Shrubs and leaf tufts: 171 balls hidden, 753 plates. Three to six thrown plates per cluster, low and tilted.
- Flowers and blossoms: 398 balls hidden, 2220 parts. Thin stem, four or five petal plates, muted petal colours.
- Ivy and vine leaves: 206 balls hidden, 1131 parts. Broken strips with a gap and hanging ends, not a band.
- Clouds and mist: 215 balls hidden, 645 slabs. Two wide plates with cut corners, thin and 0.55 transparent (0.8 for mist).
- Print: `[Shapes] done: 9309 new parts this pass`. Nothing deleted; every old ball is transparency 1 with shadow off.

Part B, the Great Tree climb (`src/server/GreatTreeRoute.luau`, `src/shared/TreeRoute.luau`, both new):
- From the plaza edge at (4104, 12, 786): stairs to the first deck (4124, 22.8), a rope bridge with gaps between planks to the second deck (4141), a long stair to the bough landing (4160, 33.6), a hollow in the trunk at (4160, 33.6, 776), a bridge out, a last stair, and the lookout at (4160, 40.2, 762).
- Every walked surface is collidable. Every deck and stair edge has a hand rail at 3.6 studs with posts. Supports run to the ground. Ropes are decorative only.
- At the top: a lantern with a warm light and a carved stone mark that says "the climb is done".
- Print: `[Route] great tree climb: 242 parts, 6 stops`.
- The six waiting girls now stand at the six stops: Orla Quill first deck, Brannoc Wisp rope bridge, Ode Ashby second deck, Sera Thistle bough landing, Dora Penry trunk hollow, Ede Prowse lookout. `Roster.zones.tree.built` is true and her find spot comes from the stop, so `[Cards] finds: 43 placed in the world, 0 waiting on a route` — 43 of 43.
- Proof in `captures/p62/`: before and after at street, plaza, cave mouth, mine bottom and the town wide; route-from-plaza, route-bridge, route-top; route.txt.
- Still default and not in the pass 62 list: the big tan building domes over the town (named Dome, not canopy), and the leftover balls outside the five named groups.

## Pass 63 — the last stragglers, the joins, and light per area

Part A, `src/server/RusticFinish.luau` (new), started from `VillageCavern` after the route:
- Domes: 7 capped (MapDome, MuseumDome, ArchiveDome, VaultDome, TowerCap1, TowerCap2, TowerCap3), 77 parts. Five shrinking eight-sided slate bands with a quarter-turn between each, a shingle band at the foot, three timber ribs and a brass finial. The tan domes are hidden, not deleted.
- Small ball sweep, by group: plants 125 hidden (250 plates), flowers 83 (498 parts, stem and five petals), goods 31 (62 boxes with an iron band), lamp housings 39 (78 parts). Balls further than 420 studs from the town were left.
- Climb joins: 8 post braces, 8 stone feet, 32 corner rail returns, 13 staggered plank ends, 3 deck roofs with posts, a rope wrap on every post. `[Finish] done: 1110 new parts this pass`.
- Drop test: stood on the rope bridge at (4131.9, 25.4, 786.0), walked off the side, fell and landed at (4132.7, 3.0, 795.6) with health 100 — about a 22 stud drop onto the town floor. Nothing was passed through.

Part B, `src/server/AreaLight.luau` (new):
- One dim baseline: clock 19.0, brightness 0.45, ambient (24,24,32), outdoor ambient (22,24,34), fog end 1200, atmosphere density 0.17.
- Street: 26 lantern pools at 1.2, range 14, warm (246,190,120); two gaps left dark; a cool sky fill at 0.12 from 120 studs up.
- Plaza and bench: one bench spot at 3.0, range 30, warm (255,200,130); four edge lights at 0.5, range 16, cool (150,160,190); one warm core at 1.4.
- Mine mouth: mouth 2.4 range 26; tier one 1.2 range 18; tier two 0.7 range 14.
- Bottom tier: four lanterns at 0.6, range 12; the seam core at 2.6, range 16, pale teal, the brightest thing in frame.
- Climb: 8 canopy dapple spots at 0.9, range 20; lookout lantern at 2.0, range 24.
- Haze is local: 7 mist slabs in the pit only; the street and plaza have none.
- 50 lights in all, shadows off. Numbers are in `captures/p63/numbers.txt`.

Proof in `captures/p63/`: before-night and after-night at street, plaza, cave mouth and bottom tier; after-dome; after-climb-dusk; after-lookout-night; numbers.txt.

Known gaps: the capped domes read as stepped slate bands, not a smooth cone; the mine camera sits inside rock at the lower tiers unless the camera is put on the player; watch circles and marker parts from the game UIs appear in some shots.

### Pass 63, follow up on the light baseline
- Bug found in Play: `RusticLook` runs after `AreaLight` in `VillageCavern` and overwrote the rig with brightness 1.5 and clock 18.1, which made the night shots flat. The rig is now started a second time after the look pass and reads back brightness 0.22, ambient 0.06. Night shots retaken.
- The bottom tier picture could not be framed: the camera at that depth sits inside rock. The rig is there (4 lanterns at 0.6, seam core at 2.6) but it is not proved by a picture.

## Pass 64 — clutter at the edges, and the two proof gaps

Part A, `src/server/Clutter.luau` (new), started from `VillageCavern` before the light rig:
- Rule kept in code: a corridor test keeps the middle of the street, the plaza walk, the climb line, the way to the mine mouth and the bottom walk clear, and a find spot keeps 4.5 studs around it. A cluster that fails the test is not built.
- Street: 48 parts in 12 clusters — crates, leaning boards, a hand cart, barrels, a sack, coiled rope on a hook, a stump with an axe, a slate stack, a bucket, a broom, a lantern stand. Spacing and lean differ per cluster.
- Plaza and Cutting House: 28 parts in 6 clusters — cutting mat with offcuts, whetstone and oil pot, a beam scale with weights, a ledger on a stand, a crate of cut cores, a queue rail.
- Mine mouth and tier one: 40 parts in 12 clusters — mine cart on a short rail, timber props, pack walls, a ladder, a winch, graded stone piles, boot prints, a canary lamp.
- Climb: 21 parts in 6 clusters — a carved sign at the bottom, rope coils, a basket on a pulley, a shrine in the hollow, a seat at the lookout.
- Print: `[Clutter] done: 137 parts, walking line clear`.

Part B:
- Frame time measured on the client with Heartbeat over 2.5 s at night with the 50 lights on: street 59.6, mine mouth 59.6, bottom tier 59.6. Studio caps at 60, so this shows no headroom and does not prove a phone holds 30. No phone was measured.
- The bottom tier picture is still not proved: two camera attempts landed on rock. The seam cores sit at about (4200, -118, 505), not at the (4046, -18, 770) spot the light rig uses, so the rig and the seams are in different places. That is a real mismatch to fix next pass.
- The mine mouth picture is taken from inside the mine building, not from the open mouth.

Proof in `captures/p64/`: clutter-street, clutter-plaza, clutter-mine, clutter-climb, clutter-wide, bottom-tier, numbers.txt.

## Pass 65 — the mine tells the truth, the world moves, and a quality setting

Part A, `src/server/MineMap.luau` (new), started from `VillageCavern`:
- Real floors, from a grid of downward rays: y 30 (x 3960..4160, z 740..780), y 20, y 10, y 0 (109 points, x 3960..4300, z 620..800), y -110, and the deep tier at y -120 (98 points, x 3960..4240, z 460..620).
- Seam cores: 3 at (4202, -118, 505), floor under them at y -115.
- Lift: 21 parts, lowest at (4164, -120, -985). No part carries the name "deep well".
- Reachable by walking: yes. Four ramps link the mouth to the deep tier: RampRimStair (4000, -9, 689), RampDescent1 (4000, -20, 660), RampDescent2 (4045, -60, 600), RampDescent3 (4095, -100, 555). Drop from the mouth is 130 studs.
- `AreaLight` now finds the seam cores at runtime and puts the bottom rig on them: (4202, -118, 505), floor y -115. The old guessed rig at (4046, -18, 770) is gone.
- `Light.check()` raycasts from every rig light to the nearest floor and turns off any light more than 20 studs away. Result: 24 lights, 0 wrong. The sky fill is exempt by name.

Part B:
- `src/client/WorldMotionClient.luau` (new): one slow tick at 0.12 s on the client, so nothing is sent over the network. Water 6, wind 70, fire 12, cast 1, total 89. By area: street 22, plaza 22, climb 22, deep mine 13, mine 10.
- `src/client/QualityClient.luau` (new): G or the QUALITY button switches high and low. Low turns global shadows off, drops part shadows (up to 4000 parts) and halves the lights.

Proof in `captures/p65/`: mine-mouth, mine-tier-one, mine-tier-two, mine-bottom, mine-deep-well, mine-map.txt.

Known gaps: the bottom tier picture is still dark and does not show the seam cores lit; the find labels are world BillboardGuis, so they still appear in the mine pictures; the cast count is 1 head, so NPC work loops and creature idle motion are not done; no video clips were recorded, only stills.

## Pass 66 — motion, photo mode, HUD, and what the deep tier really is

- `src/client/PhotoModeClient.luau` (new): P hides every billboard, find label, prompt, name tag and ScreenGui, and P again restores them. Print: `[Photo] on, 235 things hidden`.
- `src/client/WorldMotionClient.luau`: added a cast pass. It found 0 NPC work loops: the nine `Person_` models have no Motor6D named "Right Shoulder" and no anchored arm, so nothing could be driven. Creature idle found 2 models, and both are the hidden girl models, not the real creatures.
- `src/client/GirlCompanions.luau`: the party card breathes (1.2% size pulse) and only for a met girl; the chibi blinks and bobs.
- `src/client/HudClient.luau` (new): one bar with Shards, Glimmer, Lumen (only when held), the claim trickle and the party card row; button pops on SWING, CARDS, QUALITY, BAG, GEMS, PARTY, MAP, SHOP, SET; BENCH and DEEP WELL panels in plain words with costs and what happens when you cannot afford it.
- The HUD bar overlaps the existing "NEXT: THE VAULT" strip at the top left. That is a real overlap and it needs moving next pass.
- Deep tier: the seam light was raised from 2.6 to 6.0 (range 16 to 26) for the shot. The shot shows the three seam cores lit, but it also shows grass, boulders and sky: the y -120 floor at x 3960..4240, z 460..620 is open ground, not a mine tier. The mine map measured floors, not rooms, and this is the limit of that method.
- Proof in `captures/p66/`: hud-full, hud-photo, bottom-tier, notes.txt.

## Pass 67 — the mine truth

- Scanned every group whose name points at the mine, with bounding box, part count and a ray straight up for the roof. The real mine is `VillageCavern`: MineMouth (roof 3), CavernShaft (roof 70), Tier_timber (roof 7, y -35..-18), Tier_dark (roof 8, y -77..-58), Tier_vault (roof 12, y -119..-92). Seams: Seam_timber_* at y -30, Seam_dark_* at y -72, Seam_vault_* at y -114.
- The three `Node_Seam` cores at (4176..4228, -118, 505) have no roof: that is open ground, which is why the pass 66 shot showed grass and sky. They are not the mine.
- Verdict: the tiers exist and are roofed. Only the camera and the rig were wrong.
- The bottom rig now sits on the real vault seams: (4348, -114, 1143), floor y -117. Rig check: 24 lights, 0 wrong.
- Photo in photo mode: `captures/p67/vault-tier.jpg` — a roofed chamber with timber posts, two braziers and the crystal seams in the wall.
- HUD: the bar moved from y 46 to y 116 and the card row to y 154, clear of the NEXT strip.
- Not done this pass: NPC rigs with shoulder joints, creature idle on the real creatures, the ramp chain print with depth per step, and the Part C shots.

## Pass 68 — rigs, creatures, vault dressing

- `src/server/CastRigs.luau` (new): nine townsfolk rigs, each with a tool part, a WeldConstraint to a hand and a `WorkShoulder` Motor6D from the torso to the tool. Prints each name, tool and loop.
- `src/client/WorldMotionClient.luau`: drives `WorkShoulder` when it exists, so the tool swings and the body stays still.
- `src/client/CreatureIdle.luau` (new): the seven real creatures (CaveBat x2, GlowMoth x3, RockBeetle, Mundane_Lion) get breathing, a head or crest turn and a wing or leg sway. 14 motions, but the two wing creatures have no turn (their Crest is not anchored) and the lion only breathes.
- `src/server/VaultDress.luau` (new): 80 parts in the vault tier (pack walls, four timber props, worn floor, boot prints, ore sacks, rail and cart, lantern on a hook, a shaft of light), three seam cores lit at 4.0, the surface outcrops at the three Node_Seam cores (pit lip, moss, broken stone), the ramp chain print and the stand test.
- Stand test reads floor y -115, not -117: the vault floor under the chair centre is 2 studs higher than the AreaLight number.
- Photos are weak: `vault-dark.jpg` is still overexposed and white, so it does not say "deep underground". `folk-swing-day.jpg` shows two dark figures but not a readable mid-swing.

## Pass 69 — the picture method, and the mood that still is not right

- `src/client/PhotoHelper.luau` (new): one helper for proof pictures. Set `workspace` attribute `HGShot` to `name|distance|height|angle` and it puts the camera on the floor a player stands on, then prints the camera, its height above that floor, the distance to the target and whether the sight line is clear. It caught a bad camera by printing `blocked by Ceiling`.
- `src/server/VaultDress.luau`: vault mood added. Ambient (20,19,22), brightness 1.1, fog 12 to 90, fog colour (14,14,18). 72 bright tier parts set to slate (58,56,54). Cores neon at 4.0 with range 20. Lantern 1.3 range 16. One warm fill 1.1 range 46 inside the room. Shaft spot 0.9.
- The two vault pictures (`captures/p69/vault-wide.jpg`, `vault-wide-b.jpg`) are still too dark. An earlier pass with ambient 0 was darker still. The mood needs a third try.
- `src/server/CreatureShells.luau` (new): neck pivots. The lion and the beetle got one. The bats and moths print "no body or head found" although they have `Body` and `Crest` parts. Unexplained.
- Not done: a folk mid-swing picture, and the five phone shots.

## Pass 70 — the bracket says the light is not the problem

- Four-setting exposure bracket from one helper camera (`captures/p70/vault-a..d`). The four frames are near identical. The vault is a pink walled room with a white floor that blooms out, so the fault is the room's own surface colours, not the light values. All four fail.
- `src/server/CreatureShells.luau`: the cause was timing. The `Crest` part is not a child when the server starts (`children 8, body Body, crest nil`). The lookup now uses `FindFirstChild(name, true)` and runs again on demand. Result: 7 of 7 creatures have a neck pivot, 20 motions on 7 models.
- `src/client/CreatureIdle.luau`: recollects every 8 s so a joint added later is picked up.
- Not done: the folk mid-swing picture and the five phone shots.

## Pass 71 — surfaces measured, and the pale floor is the glow

- `src/server/VaultSurfaces.luau` (new): prints a colour and material census of the vault region, then applies a dark slate/wood/cloth palette and prints the census again.
- Measurement: the vault has **no pink part** (0 pink-ish parts before and after). The pink is a colour cast from the warm fill light on pale stone.
- 155 parts recoloured: ceiling to slate (58,58,62), walls to dark wood (70,54,40), steps and floor to (72,68,64), pack stone (80,76,70), sacks (122,110,92) Fabric, 29 extra lamp glasses dimmed.
- Left alone because they are named `Shard*`: 118 wood planks at (96,70,48). They are the bulk of the room and they are the next thing to fix.
- The floor still glows: at fill 1.1 the room is nearly black, at fill 2.4 the floor washes pale pink. No middle value found yet.
- Not done: the folk swing picture and the five phone shots.

## Pass 72 — the fill sweep, and what is actually bright

- Vault recolour extended in `src/server/VaultSurfaces.luau`: the 118 `Shard*` planks to (74,56,40) Wood, any part above value 200 (the pale floor) to (66,62,58) Slate, ceiling panels to (58,58,62).
- The fill light is neutral (200,200,205) at range 50; the lantern flame stays warm (246,200,140).
- Six-step fill sweep 1.0 to 2.0 from one helper camera (`captures/p72/vault-fill-*.jpg`). The six frames are near identical, so the fill is not the lever.
- The close shot shows the real bright surfaces: a pale ceiling slab and a pale floor at about value 250. The room is also big (61 x 27 x 75 studs) with a 7 stud shaft.
- Folk swing pictures exist but are not proof: the folk read as very large figures and the HUD labels are visible.
- Phone shots still not taken.

## Pass 73 — ray, not name

- Ray casts from the vault camera name the real parts: `VillageCavern.Tier_vault.Ceiling` (214,201,176 Concrete, 14x3x80), `Tier_vault.Wall` (214,201,176, 2.4x26x80), `Tier_vault.Floor` (132,130,124 Slate, 36x2x80). The ten brightest parts were all `Lantern` and `Lantern cage` at 255.
- `src/server/VaultFix.luau` (new): recolours ceiling (60,60,64), walls (70,54,40), floor (62,58,54), lanterns (210,170,120 at 0.9 range 14), and any other part above 90. After: ten brightest are 210, so no 255 remains.
- Also narrows the room to about 30 by 50 with pack walls, four props and beams, and sets the shaft to 4.5 studs wide.
- Pictures `captures/p73/vault-fixed-wide.jpg` and `vault-fixed-close.jpg`. The cream ceiling and wall are gone. The floor still reads pale and a large pale slab sits at the left: neither is a `Tier_vault` child, so neither was touched. Next: ray-cast the floor again and read the full path of what is hit there.
- Not done: the folk swing picture and the five phone shots.

## Pass 74 — pictures only

- `captures/p74/`: 01-folk-swing (Bram the smith, hammer up, camera (4174.3, 4.2, 808.6)), 02-hud-street and 02-hud-phone (9:19.5 crop), 03-collection and 03-collection-phone (crop), 04-bench (THE CUTTING BENCH, 10 Shards), 05-deepwell (THE DEEP WELL, 25 Shards), 06-button-press (no punch caught), 07-vault-wide.
- The panels open by clicking the HG_Hud buttons at (45, 868) for BENCH and (45, 826) for DEEP WELL; CARDS is at (45, 956).
- The mid-press frame missed the animation. The capture takes about a second, so a 0.15 s punch is gone.
- Phone frames are crops with a thin border, not a rendered phone layout.

## Pass 75 — the loop, played

- The loop does not work. Placed at the timber seam (4347, -30, 909), the character is at (4016, -112, 407) two seconds later. Placed on the find spot "Find sable" at (4034, -18, 768), the same thing happens.
- Six SWING clicks produced no `[Mining]` line, no `[Wallet]` line, no core: shards 0, glimmer 0, cores 0.
- 43 find spots exist, one per girl (`Find sable` ... `Find ede`). Only Mica Vale is met, because `STARTER = "mica"` is met in a blank profile.
- The likely cause to check next: the find plinths are at y -18 over open air, the character falls, and a fall guard puts them at (4016, -112, 407). Nothing at a plinth ever runs.
- Not done: the HUD overlap fix and the press picture.

## Pass 76 — who moved the player

- **Culprit: `VaultDress`.** Its pass 68 stand test did `root.CFrame = CFrame.new(4348, floorY + 3, 1143)`, so every player was pulled to the vault centre. Rewritten to a raycast that prints the floor and moves nobody.
- After the fix, a player placed on `Find sable` stays: (4034.0, -14.6, 768.0) after 5 s.
- A player placed at the timber seam still ends at the village spawn (3994.8, 4.0, 816.6), even though the seam has `Floor` at y -34. Cause not found.
- `src/server/FindGround.luau` (new): 43 plinths each got a slate step and two rock lips, 129 parts. All 43 now have ground within one stud. It also adds a ledge if a seam has no floor.
- The find-spot walk-up still does not fire: standing on the sable plinth left met at 1 (Mica Vale).

## Pass 77 — two blockers measured, neither fixed

- Seam: the character is replaced within 3 s of being placed at (4347,-30,909)+(-6,2,0). Killer not identified; the 6 s sampler failed to parse, so there is no health trace. Mine floor is at y -34, so it is not a fall.
- Walk-up: `GirlCards.watchFinds` runs on the server every 0.6 s, radius 14, over all 43 spots, and is started from `Cards.start()`. It fired in the pass 76 session (Sable Vane, Ines Marrow, Tamsin Vell met at the bottom of the mine) but not at the vault centre now. The stored spot positions and the visible `Find` plinth parts disagree: `Find sable` is a part at (4034,-18,768), but Sable Vane was met at the bottom of the mine.
- Next: print the stored `findSpots` positions against the part positions, and find what kills a player at the seam.

## Pass 78 — the spot table says the data was never wrong

- `Cards.finds()` added to GirlCards, and `src/server/FindTruth.luau` prints one row per girl: id, name, check position, `Find <id>` position, distance, which is right.
- Result: 43 girls, **0 of 43 disagree**, every distance 0.2 studs. The check and the plinths use the same points.
- The real fault found: a live edit of GirlCards reloads the module and empties `findSpots`, so the watcher loops over nothing until a server restart. `Cards.finds()` now calls `buildFinds()` when the table is empty.
- Walk-up still not proven: standing on Sable Vane's point left met at 1. The three `[Cards] met` lines in the log cannot be dated to this run.
- Not done: the seam sampler and the loop.

## Pass 79 — samples in a file, and the walk-up fires

- `src/server/DebugProbe.luau` (new): writes every sample into StringValues under `HG_Log_*`, one per half second, and `Probe.dump()` reads them back.
- Walk-up: **it works**. `captures/p79/walkup-good.txt` shows the player standing 3.5 studs from Sable Vane's spot for 8 s, `met 1 -> 4` at the first watcher tick after a restart.
- Two real faults fixed in `GirlCards`: the watcher died on a live reload (it now starts itself), and the plinths had no ground (the player fell to -363 and the character was removed; every plinth now has an 8x1.4x8 slate ground part and is solid).
- Seam: still open. `captures/p79/seam.txt` shows the player at (4006, 4, 815) from the first sample, so the placement did not hold; there is a second mover I have not found.
- The loop was not played.

## Pass 80 — the seam killer is missing ground

- Killer: no floor under the seam. `captures/p80/identity.txt` shows the same character falling -22 to -102 with hp 100 and no events; the fall-out-of-world then puts them on the only enabled SpawnLocation, the stray pad at (4019,-116,409).
- `src/server/SeamFloor.luau` (new) builds a 26x2x26 slate floor at the seam plus landing, steps and lips. `stands-after-floor.txt` shows the player standing for 6 s with no death.
- Second fault: `DeepWell.addDust` returned 0 when it had no profile, so a broken seam paid nothing (`paid 10, Shards now 0`). It now pays the wallet directly.
- Blocking the loop: after ~2 s the character (`Workspace.Mundane_Lion`) ignores every CFrame write (`move.txt`), so the run has to place it in the first second.

## Pass 81 — not anchored; the stale character was the illusion

- `anchor.txt`: 30 samples, `anchored=false platformStand=false sit=false state=Running parts=25` every time; all 9 anchored roots are NPCs. The only player-anchoring line in the repo is `People.luau:339`, and it never ran on the player.
- `Probe.place` now reads the character fresh, uses `model:PivotTo`, clears velocity, sets Running and confirms the write. Three late placements all held at the moment of writing.
- `FloorPatch.luau` (new) fills holes, but its vault filter matched 0 plinths, so the route walk is not proven.
- Loop money works: `shards=20 cores=1` after mining, `Cut I: +12 Shards`, `shards=32`. `MiningService.reward` used to throw when `profile.cores` was nil.
- Open: the character returns to a spawn about a second after a place.

## Pass 82 — it falls, and the grid is filled

- Answer: a fall, not a jump. `fall.txt` shows vy=-25.45 then 0.8 in one sample; `identity.txt` shows the long fall. The hole was the second timber seam row at x 4319-4324, outside the 26-stud SeamFloor.
- `HoleGrid.luau` (new): ray straight down every 4 studs over timber, shard, vault and route. 1341 holes found, 1341 filled with slate. `fall2.txt` shows the same stand point holding for 5 s at y=-26.95.
- Loop in one run: 20 Shards mined, core popped, `Cut III: +57 Shards`, 77 Shards, plinth reached at 3.4 studs.
- Bond is a number now: `bond_sable=0`. It does not move on a direct `CuttingHouse.cut`; the bench path `ServerStorage.CuttingControl` is what adds bond.
- Pictures: `01-plinth-met.jpg`, `02-seam-stand.jpg`, `03-hud.jpg`. No reveal picture because nothing revealed.

## Pass 83 — the reveal needed 20 cuts, and the bench cannot see the core

- Reveal was unreachable: `BOND_MAX=100` against `cutBond` 1-5. `Roster.tierBond` is now 5-25 a cut and 5-20 a fight, so 4 cuts or 5 fights reveal.
- Bench door fault: `CuttingControl:Invoke("Cut")` answers `no cores` while the same profile reads `cores=1`. Two `Save` instances, because a module was pushed mid-session. Profile needs one owner.
- HUD fixed: wallet row at y=174, chips at 25% scale, quest panel at y=214. `01-hud-wide.jpg` shows no text on text. Narrow width not testable here.
- Fight bond not reachable: `MineLife.damage` is local, no public single-hit door.
- No continuous run and no reveal picture, because the cut does not pay yet. R7 audio not started.

## Pass 84 — one owner, a fight door, bond by rarity, and the floors at boot

- `Save` cache now lives in `ServerStorage.HG_SaveRegistry`, so a replaced module shares one profile table.
- `MineLife.playerHit(player, model, amount)` exists and calls the real `damage()`; it answered "not a live creature" because `alive` is filled by `MineLife.start()`.
- `Roster.tierMax`: Rough 40, Polished 60, Lustrous 80, Radiant 100, Prism 120; `GirlCards` clamps and reveals per girl.
- HUD numbers at 1920/480/320: row bottom 208, panel top 214, clear at all three.
- Real fault: the seam floor and hole grid were only built by probes, never by a normal boot. `GirlCards.start()` now builds both.
- New blocker: after the boot grid, a fresh session could not place the character at all (dist stuck at 603.3). Continuous run, pictures and R7 audio not done.

## Pass 85 — placement works, the board rides, the bench still cannot see the core

- Placement answered: wait for humanoid + root, one `PivotTo`, read back at 0.2 s and 1.0 s. Seam dist 0.0 then 3.0; vault dist 4.4. The 603.3 of pass 84 was a pre-spawn read.
- `Hoverboard.luau` + `PlayerMoves.luau`: board gated on UserId 12141030203, 15-part wood/brass/gem deck, ride speed 34 against base 16, real button path through `ReplicatedStorage.HGBoard`.
- Sprint is bound to Shift and a phone button, sprint = base x 1.5, but Studio blocks `SendKeyEvent`, so the key press is unproven.
- Bench still answers `no cores` while the probe reads cores=2: a second `Save` copy survives inside `CuttingHouse`. Next fix: resolve the registry on every call and drop the module-level `Save` capture.
- Reveal, continuous run and second-account refusal not done.

## Pass 86 — chibi rebuilt from her row; the bench chain still open

- `Save.profile` now asks the registry on every call; `CuttingHouse` prints `[Cutting] view cores=N`. The run after the change mined nothing, so the cut is still unproven.
- `GirlCompanions.luau` chibi rebuilt: head bigger than torso, plump legs, faceted hair with one lock chosen from her hair name, her eye colour and one mark, her gem as accent, one brass lantern, seated on the shoulder with a hand on his head, plus a Sit/Stand/Patrol/Lean/Wave/Cheer/Huddle brain.
- Not verified: 64 px readability, per-state pictures, hop down, contact sheet.

## Pass 87 — mining pays again, the bench is still cut off

- Save fix: `_G.HG_PROFILES` is the one table; the pass 86 registry returned a fresh table per call (`same=false`). Mining now pays: 20 then 30 Shards, cores=2.
- Bench still fails: `[Cutting] view cores=0 ... uid=12141030203 global=true` while the miner wrote 2. CuttingHouse's Save is not the same module object, or its `cores` is not an array. Next: print `tostring(p)` in both places.
- Not started this pass: HUD strip, pickaxe model, control audit, chibi 64 px fix, play-through.

## Pass 88 — cores have one owner; the proof run could not place the character

- `MiningService` owns the core list (`cores`, `addCores`, `takeCores`), `reward` routes through it, and `CuttingHouse` holds no Save at all.
- `CuttingHouse.cut` prints `cores`, `list`, `global` and `profile` addresses on one line, so a split table shows in one line.
- The proof run failed at placement (`place=false` 24 attempts) in a long-lived session, so no seam broke and no cut ran. No reveal, no picture.
- HUD strip, pickaxe, chibi 64 px: not started.

## Pass 89 — the chain is closed, and the harness was lying twice

- Placement: `LoadCharacter` + one write + read-back in the same line (`place ok=true delta=0.00`).
- The probe ran module code in its own VM, so its `_G` and profile were a copy. Mining now enters through `ServerStorage.CuttingControl:Invoke("Mine", player, target)` in the world.
- Chain: 2 cores mined, cut one → 83 Shards, cores 1, bond 25; cut two → 121 Shards, cores 0, bond 40, reveal; third cut refused. Picture `captures/p89/02-cards.jpg`.
- HUD strip, pickaxe, chibi 64 px: not started.

## Pass 90 — the screen is a game view again

- Removed SWING, SPRINT, BOARD, CARDS, QUALITY, BENCH, DEEP WELL and the party row. Tap swings, Shift or stick-edge sprints, bag holds cards and the owner's board, settings holds the quality row, C and G keep their keys.
- Proof: `left on the view: none`. Pictures `captures/p90/05-clean-left.jpg`, `02-bag-open.jpg`, `07-cards.jpg`.
- Not done: a phone-size picture, the settings picture (panel parented too early), pickaxe, chibi, fall save.

## Pass 91 — settings row done, pickaxe built, fall save not started

- Settings: panel waits for `SnipeHud`, row paints from the real lighting. Pictures `captures/p91/01-settings-high.jpg` and `02-settings-low.jpg`.
- Pickaxe: `PickaxeClient.luau`, five parts welded to the right hand, tiers 1 and 4, plain line at 0; `PhysicalMining.strike` stamps `Mine_SwingAt` and the client swings the arm on it. Pictures 03–06. A seam break in front of the camera is not proven (the strike returned false).
- Fall save and the 4-stud route scan: not started.

## Pass 92 — owner in the place: code built, nothing moved, no false numbers

- `FallSave.luau` built: 40 stud drop, 16 stud ground ray every step, ground never below y = -430, 2 s cooldown, one log line per save with spot, drop and number. Wired into boot. Not proven and not started (a restart would end his session).
- Route scan run twice; both floor guesses were wrong, so no gap count is proven. 1052 slabs I made were all removed (`RouteFilled parts left in the place: 0`). `RouteScan.luau` now refuses to fill a region over a third gaps.
- `CuttingHouse.cut` saves the profile at once with `[Cutting] saved after cut: …`; proof deferred.
- Rule for later passes: check `players=` and never touch a character that is not the test one.

## Pass 93 — FallSave runs, but the spawn floor drops the character 116 studs in a loop

- Fixed my own boot bug: `FallSave.start()` was inside the Hoverboard pcall; it now has its own pcall and prints `[FallSave] ready`.
- FallSave now remembers only ground under a standing foot, and after two saves in ten seconds moves the player to the nearest named ground.
- The character still falls 116 studs at spawn (`drop=116.5 studs back to 4007,4,818`, 28 saves). The spawn floor is the fault, not FallSave. Named proofs and misfire checks not run.
- Cut-and-close and the walking route scan not run.

## Pass 94 — the falling bug was a stray spawn under the world

- Three SpawnLocations; `Workspace.SpawnLocation` at 4019,-116,409 was enabled and under the map. Every respawn appeared 116 studs below the village and FallSave pulled it back: 66 saves. `FallSave.start()` now disables any spawn below y = -60: `[Spawn] stray spawns under the map: 1 disabled`.
- Spawn floor has no holes: 3416 cells at 1 stud, 0 gaps, floor 0.6.
- Four 10 s standing checks (spawn, plaza, bench, vault): saves 0 -> 0 each, drop 3.5–15.7 studs (settling).
- The three drop proofs did not fire: my drop point was inside rock, not open air. Cut-and-close and the walking route scan not run.

## Pass 95 — the void test was wrong: rays miss floors with CanQuery = false

- `GetPartBoundsInBox` with `RespectCanCollide` sees 11650 collidable cells where rays saw 44980, and finds 3266 real voids, 513 of them touching solid ground.
- Drop 1 into a real void: `[FallSave] save #2 ... drop=42.2 studs back to 3700,46,1122`. Drops 2 and 3 were not falls (stand ground read 0.0). Total count 3 came from one drop plus the stuck guard, not one save per drop.
- Plaza jump misfire: 3 -> 3. Tree platform, cut-and-close and the walking scan not run.

## RULE, for every later scan of this build
- **Rays lie about floors.** Some floors have `CanQuery = false`: a ray passes straight through them while a character stands on them. Ground must be tested with `workspace:GetPartBoundsInBox` and `OverlapParams.RespectCanCollide = true`, never with `Workspace:Raycast`. Every bad count in passes 92 and 95 came from this one fact.

## Pass 96 — safe ground checked, falls not proven
- FallSave checks its rescue destination with an overlap column and falls back to a named ground (code compiles, not seen firing).
- The three walk-off falls did not run: my 16 stud search grid found 0 ground-touching-void pairs at town level, so there was nothing to walk off. The 513 pairs from pass 95 are real.
- Plaza jump 0 -> 0; "Cloud climb" jump 0 -> 0; ramps, cut-and-close and the overlap route scan not run.

## Pass 97 — pairs cached (311), three real falls, zero saves
- `captures/voids/pairs.json`: 311 ground cells that touch a real void, 4 stud scan with overlap columns. No rescan needed again.
- Three falls from the file all fell (−411, −400, −485) and none was saved: the stored `gy` was a roof top, so the character never stood and FallSave had no ground to return him to. COUNT = 0.
- `tools/probe/p97falls.luau` now settles the character and checks `FloorMaterial ~= Air` before the walk. Not run yet.

## Pass 98 — fall rig built at 6000,400,6000 (6 parts, tagged HG_Rig)
- `src/server/FallRig.luau` builds the rig at boot: two slabs with an 8 stud gap, three pads, a rim lip. `workspace.HG_FallRig` holds it; every part has `HG_Rig`.
- One probe run: three pads, none stood (`never stood on the pad`), COUNT = 5. Five saves fired with `drop=400.1 studs` back to the pads, so the save works on the rig, but the stands were undone by the save itself.
- Next: FallSave must forget a remembered ground after a teleport over 60 studs, and the stuck guard must not fire on the rig.

## Pass 99 — teleport forget and the rig name both work; the stands did not
- `[FallSave] forgot ground after a move of 5558.3 studs` on each placement: a teleport no longer counts as a fall.
- `[FallSave] save #1 ... spot=fall rig drop=400.1 studs back to 6008,404,6008`: the rig is named, the stuck guard is skipped there, and he comes back to the pad, never the village.
- The three walks did not run: my probe waits 0.8 s for `FloorMaterial ~= Air`, and gave up with `never stood on the pad` three times. COUNT = 1, not 3.
- Fix for next run: wait for the character's Y to stop changing instead of reading FloorMaterial.


## FALL GUARD — status, frozen by decision (pass 100)
**Works on the rig; three-walk proof incomplete.**

- Fixed and proven: the stray `SpawnLocation` at 4019,-116,409 (the "always falling under the map" report), the teleport-forget line, the rig spot name, and a real 400 stud fall returned to the pad.
- Not proven: three walks giving exactly three saves. Measured on the rig: COUNT = 4, with walk 1 saved zero times and walks 2 and 3 each saved twice.
- The rig stays at 6000,400,6000 (`Workspace.HG_FallRig`, 6 parts, `HG_Rig`). Do not spend another pass on the three-walk proof.

## Pass 101 — deep tree builder in place; counts and pictures are not acceptable yet
- `TreeDepth.luau` builds every tree from one function (roots, tapered leaning trunk with bark ridges, two-level three-way forks, three-tone uneven canopy with gaps). Old leaf parts hidden, not deleted: 7946.
- Run: `1379 trees, 55692 new parts` — my leaf detection caught bushes and hedges, so the count is 14x the 102 asked for. Plaza high quality: 59.7 fps, 16.8 ms.
- The close picture shows the village stall, not a tree, and the rustle never fired (`Tree_RustleAt = nil`). Both must be fixed next pass.

## Pass 102 — count fixed to 102; pictures and rustle still open
- Selection narrowed to the three old canopy groups, parts over 5 studs, one tree per 26-stud cluster, stop at 102. `1379 -> 102` trees, `+4185` parts, workspace `34552 -> 38737`. Frame time at the plaza treeline, high quality: 59.1 fps, 16.9 ms.
- Old canopies carry `HG_HidBy = TreeDepth` and the build restores any part it hid that is still at transparency 1.
- FAIL: `01-tree-close.jpg` is black (camera inside the cliff). A distance check is not a framing check.
- FAIL: the rustle never fired because the test character spawns dead (`hp 0` at spawn, `hp 0` at all 58 trees, right after `LoadCharacter`). No walk is possible in this session, so the burst cannot be proven.

## Pass 103 — the dead test character is fixed; the rustle is blocked by floating trees
- Cause of `hp 0`: the character loads with `RequiresNeck = true` and no Neck joint yet, so the Humanoid kills itself; a Dead Humanoid drops any Health set on it back to 0. No game script sets player health.
- Fix: `src/server/TestHarness.luau`, Studio only (`RunService:IsStudio()`), sets `RequiresNeck = false` and heals on `CharacterAdded`. Proof: `hp 100 state Running`, walked 5 studs.
- Pictures are now checked by brightness (mean over 60), not distance: close 88, mid 95, wide 73 (pass 102's were 10 to 12).
- BLOCKER: the forest stands over open space. 0 of 99 tree bases have a floor within 10 studs; the lowest canopy found (25,81,-212, 6 studs over a detected floor) does not hold the character: he falls past the tree base at y 66 to y 59.9. `MoveDirection` also stays 0 for a server `MoveTo`, so the client walk check now measures real travel. No walk-under test can pass until the trees have ground under them.

## Pass 104 — every tree stands on a floor
- Cause: the builder used the old canopy's position, height and all, so every trunk began above the floor by that height: the gap column of the table runs 1 to 55 studs, most over 20. Every row is in `captures/p104/build.txt`.
- Fix: X and Z only, then one ray straight down from y 300 with `RespectCanCollide`, plus four points a stud around the hit that must agree within 4 studs; a skipped cluster is replaced up to 44 studs away and 20 studs clear of other trees. `102 planted`, `bases with a floor within 10 studs: 102/102`, parts `+4184`.
- Rustle now fires: `[Trees] rustle 1 ... burst 5 leaves, hp 100`. The old silence was `rustle.CFrame` on a Sound, which has no CFrame; the sound hangs on the canopy now.
- Picture `captures/p104/04-leaf-burst.jpg`, brightness 80 of 255.

## Pass 105 — one chibi builder from the Roster, proofs missing
- `src/shared/Chibi.luau`: one function for all 43, two heads tall (2.05 studs, head 0.95), big low eyes with lashes and one highlight, blush, mitten hands, style hair, role prop, no Humanoid (welded to a hidden root). `GirlCardsClient` calls it for the shoulder chibi.
- Client modules push as LocalScripts and cannot be required, so the builder lives in `ReplicatedStorage/Shared`.
- NOT PROVEN: no turnaround, no 64 px strip, no shoulder shot, no frame time with a chibi. Studio Play would not start this pass; the stage pictures were empty and were deleted rather than shipped.
- Card art folder and README exist; the image loader and the five-part card plate are not written.

## Pass 106 — the chibi face was wrong; fix pushed, picture pending
- `captures/p106/33-face.jpg`: lashes read as eyebrows on the forehead, eye whites edge-on, blush floating off the cheeks, mouth on the chest. Body proportions were fine.
- Cause: `face()` placed features on +Z while the chibi faces -Z, and used a flat Z offset instead of the sphere surface.
- Fix: every feature is placed with `Z = -sqrt(r^2 - dx^2 - dy^2)`; eyes 0.34 of the head with one thin lash on the lid; blush on the cheek; frame band fringe.
- BLOCKER: each push restarts Play and a Play session takes longer than one 290 s command window. The game also resets `CameraType` to Custom, so the camera needs a RenderStepped lock, and the world returns the player to the village from a sky stage.

## Pass 107 — colours per girl, the face checked in code, and an audit of every pass
- `docs/pass-audit-107.md` lists every pass from 46 to 106 (newest first) and proves 26 of the 27 items from `origin/main`. The one MISSING item is "arcade HUD with currency as images": the HUD is real (`build/Hidden Gems.rbxlx:28457`), but its currency is a TextLabel, not an ImageLabel. Pass 45 has no commit with that label; the numbered series starts at 46.
- `Roster.luau`: every girl now owns five colours — `hairColour`, `clothColour`, `skinColour`, `eyeColour`, `trimColour` (trim stays her family colour). Placeholders until the operator's table lands. No two girls in one family share a cloth colour (smallest gap 24 RGB steps).
- `Chibi.luau`: face and hair now go through `rot`, the model's own rotation, so a turned chibi no longer wears her face on the back of her head. She reads her own five colours.
- `Chibi.check(girl)` and `Chibi.checkAll(roster)` turn the brief into arithmetic: eye height 1/3 to 1/2 of the head, eyes set low, gap 0.8 eye widths, one lash per eye, no nose, blush on the cheek, mouth under the eyes, fringe above them, height 2.0 to 2.1 studs.
- `scripts/test/test_chibi_face.py`: 10 tests that read the numbers out of `Chibi.luau` and fail when one drifts. Suite: 568 tests, OK.
- `CardArt.luau`: plate and tap page read her own colours; `CardArt.ART` holds all 43 ids at 0. Readability at 320/480/960 px is computed from the plate fractions, not measured in a render: smallest is 21.5 px at 320.

## Pass 108 — race and skin from the truth table, currency icons, and a measured card
- `research/cards/palettes.json` is the operator's table, copied value for value: 43 rows, five colours plus `heritage`.
- `Roster.luau` `COLOURS` now holds those exact values, in the operator's order, with `heritage` carried onto every row as `g.heritage`. Skin is hers alone; the thin trim stays her family colour.
- `scripts/check_palettes.py` prints and gates the rules: 43 ids, every value a 6-digit hex, no repeated skin inside one heritage, no shared cloth inside one family, and the 43 skin colours handed to Chibi. It passes.
- `Chibi.luau`: her own skin now lands on head, ears (new), arms, hands and legs. The arms were wearing the sleeve colour; a test caught it. `Chibi.luau` reads `skinColour` for all five.
- `CardArt.luau`: heritage shows on the tap page only, never on the card face.
- HUD: currency is an icon plus a number. `assets/hud/currency-atlas.png` (128x32, four 32x32 cells) with a JSON manifest; `HudClient.luau` uses ImageLabel + number, placeholder texture until the atlas is uploaded. Four chips are 290 px of a 292 px strip at 320 px wide.
- Card readability measured from pixels, not fractions: at 320 px the name is 33 px, the pill text 22 px, the ability line 18 px; at 480: 51/32/25; at 960: 103/64/53. Floor was 9 px.
- `captures/p108/chibi-front.jpg` is 520x247, 11.5 KB, brightness 85. It shows her from above; the stall canopy hides the face, so the face review is not done.
- `plans/chibi-redesign.md` does not exist in the repo.

## Pass 109 — a real pickaxe Tool, a swing that fires on any tap, and the face review
- `plans/pickaxe-research.md` and `plans/chibi-redesign.md` are in the repo now (the second one was the missing file).
- Why the swing was dead, measured: there was no `Tool` at all. `PickaxeClient` welded a Model named `HG_Pickaxe` to the hand, so `Tool.Activated` could never fire and no tool animation could play. Input went through `UserInputService.InputBegan` with `if processed then return end`, so every tap the camera or the HUD took first did nothing.
- Now: `src/shared/Pickaxe.luau` builds a real `Tool` per tier (timber 48 triangles, dark 60, vault 48; one `Handle`, welded parts, `Massless`, `CanCollide` off, `RequiresHandle` true, legacy `toolanim` = Slash) and `src/server/PickaxeOwn.luau` keeps one on each player, started from `VillageCavern`.
- `MineLifeClient`: one `ContextActionService` binding `HG_Swing` (mouse, touch, F, ButtonX) plus a 92x92 `SwingPad` touch button, and `Tool.Activated` as the second desktop trigger.
- Rig: `scripts/rig/pickaxe_tests.luau` and `scripts/rig/run_pickaxe_tests.py`. On a live Play session: **6 pass, 0 fail**.
- Face review written to `captures/p109/face-review.md` from `captures/p109/chibi-face.jpg` (520x247, 16.9 KB, brightness 119): blank white eyes, fringe a flat slab, hair not covering the sides, mouth a wide bar, blush touching the eyes.
- The live 43-skin print ran (43 rows) but the Studio copy of `Roster` is stale: `ede` printed heritage `Mixed` and skin `#c6a68c` where the repo says `White, pale` and `#f1ddcd`. Not proof; the repo values are checked by `scripts/check_palettes.py`.

## Pass 110 — the swing button is gone, the rig cannot touch a player, and the face fault is found
- FAULT 1 fixed: `SwingPad` is deleted from `MineLifeClient.luau`. One `ContextActionService:BindAction("HG_Swing", …)` on MouseButton1, Touch, F and ButtonX, plus `Tool.Activated`, and no on-screen button at all. `scripts/check_hud_buttons.py` lists every TextButton and ImageButton the client makes (21 of them) and fails if any is a swing, sprint or board button; it passes.
- FAULT 2 fixed: the rig no longer reads `Players:GetPlayers()[1]`. It builds its own `RigDummy` (R6 Model with a Humanoid, no Player) and runs tests 1, 2, 3, 5 and 6 on it; tests 4 and 7 print SKIP without a LocalPlayer. A guard at the top prints `[Rig] REFUSED: <n> player(s) in the server (<names>); the rig only runs in a place with no player` and changes nothing. The same guard is on `DebugProbe` and 17 `tools/probe/*.luau` files, and `walk.py`, `walk2.py`, `castshots.py` refuse before moving anything.
- CHIBI FACE root cause found: `onFace` added `out` to a negative z, so every "out" value pushed the iris, pupil, highlight, blush and mouth INTO the skull. That is why the eyes were blank discs in every shot. Fixed to subtract, so out now means out. 20 face tests pass. No new capture yet: pushing or playing in the BETA place would disturb the owner while he is in it.
- ROSTER SYNC cause found: `push.py` wrote to the Edit datamodel while Play was running, so the copy Play clones stayed old; a module that is already compiled keeps its old bytecode after a Source write; and the bridge answered from a stale server datamodel. `push.py` now stops Play, writes, reads the source back, compares bytes and swaps in a fresh instance (old one renamed under `Shared._retired`, never deleted). `tools/verify_roster.py` prints 43 MATCH/MISMATCH lines: source 43 MATCH, live 0 MATCH 43 MISMATCH until the Studio window is stopped and played once by hand.

## Pass 111 — the real swing button found, and all six tools on one standard
- THE SWING BUTTON CAUSE: `ContextActionService:BindAction("HG_Swing", handler, true, …)`. The third argument `true` tells Roblox to draw its own touch button for the action, so deleting my `SwingPad` TextButton was not enough. It is now `false`; a real touch still swings because `Enum.UserInputType.Touch` is in the input list. `scripts/check_hud_buttons.py` fails the build if that word ever goes back.
- All six tools are real Tools from one path, `src/shared/Tools.luau`: pickaxe (48/60/48 triangles), sack (48/60), lantern (48/60), spyglass (48/60), shield (60/84), bandage (48). Each has one `Handle`, welded parts, `CanCollide` off, `Massless` on, `RequiresHandle` true, flat colours, a `toolanim` Slash string, and attributes `ToolId`, `Tier`, `Reach`, `Cooldown`, `Triangles`.
- `src/server/ToolOwn.luau` owns them all: pickaxe from `BETA_Pick`, the other five only when listed in `HG_Tools` (default `sack,lantern`), never two of one id (a duplicate is renamed and moved to `ServerStorage.HG_ToolRetired`, not deleted). `PickaxeOwn` stays as a forwarder.
- `src/server/ToolUse.luau` guards one RemoteEvent `HG_ToolRemotes.HG_ToolUse`: known id, tool in hand, `ToolId` matches, cooldown, and reach for the pickaxe. Jobs: sack `Haul+1`, lantern 8 s light, spyglass 6 s, shield 2 s, bandage +25 health.
- `src/client/ToolInput.luau`: one binding `HG_Use` (right mouse, Q, ButtonY) for the five, `false` so no button; the pickaxe keeps `HG_Swing`.
- Button proof: 21 client buttons, none a swing/sprint/board button; 6 tools, 6 bindings, 0 visible buttons.
- `scripts/rig/tool_tests.luau` + `run_tool_tests.py`: dummy-based, five tests per tool, and it REFUSED today because a player is in the server: `[ToolRig] REFUSED: a player is in the server, nothing was changed`.
- Nothing was pushed into the BETA place this pass: Play is running with the owner in it, so the push step was skipped on purpose.

## Pass 112 — real place sync, the running retired scripts, and the first look at the face
- WHY THE SWING BUTTON KEPT COMING BACK: `push.py` parked retired copies under `_retired` INSIDE StarterPlayerScripts. A retired LocalScript still runs at Play. Two old `MineLifeClient` copies were live and drawing the SwingPad. Retired chunks now go to `ServerStorage.HG_Retired`, disabled first, and the 8 that were in the place were moved there: `0 swing button(s)` in the running session after that.
- Place sync: 79 chunks compared, 8 differed (DebugProbe, MineLifeClient, PickaxeOwn, ToolInput, ToolOwn, ToolUse, Tools, VillageCavern), all 8 pushed, read back and byte-compared, then `chunks: 79 differ: 0`. Chibi and Tools pushed again after the pass-112 edits (19028 and 11470 bytes verified).
- Rig rule corrected: Play ALWAYS has one local player, so "no player present" can never be true and the rig could never run. The guard now prints `<n> player(s) in the server (…); the rig works on RigDummy only`, runs on the dummy, and skips the two tests that would need a LocalPlayer.
- Rigs, run in a real session: pickaxe `4 pass, 1 fail, 4 skip` (FAIL 1 ManualActivate: Activated fired 0 times on the dummy); tools `15 pass, 0 fail, 11 skip` (all five: shape and equip PASS, cooldown and ownership SKIP: "no server use path" and "Character is not a valid member of Model Workspace.RigDummy").
- Chibi face, first shot after the out fix (`captures/p112/chibi-face-level2.jpg`, review in `captures/p112/face-review.md`): 8 rules -> 3 PASS, 3 FAIL, 1 PART, 1 FAIL. Eyes too big and too high, blush at eye level, fringe and sides read as lumps.
- Changed after the shot, not looked at: five fringe lenses at 0.20 instead of three at 0.27, taller side panels, shield rebuilt as a disc (three cylinders, 96 tris each, 300 / 318 total).
- Live Roster is still `0 MATCH / 43 MISMATCH` even though `ReplicatedStorage.Shared.Roster` in the session is 22512 bytes WITH `heritage`, i.e. the repo copy. So the fault is inside the running module's own table, not the sync. Next: print `Roster.all[1].heritage` and the raw COLOURS row it reads, side by side with `research/cards/palettes.json` row 1.

## Pass 113 — slow day and night cycle
- Master: "slow cycel" and "why is it always night time". Cause: `RusticLook` pinned the clock at 18.1 and `AreaLight` then wrote 19.0 with brightness 0.22 as the game-wide baseline, so the surface sat in permanent night.
- `src/server/DayCycle.luau`: one clock, **45 real minutes a day** (28 minutes of daylight, 06:00 to 21:00; 17 minutes of night). Nine key hours (0, 4.5, 6, 9, 12, 15, 18.1, 20, 21.5) lerped for brightness, ambient, outdoor ambient, both colour shifts, exposure, atmosphere colour, decay, density, haze and fog. The sun and moon come from `Lighting.ClockTime = hour`, so their arc is Roblox's own.
- Writes 4 times a second (`STEP_SECONDS = 0.25`), never per frame, and writes nothing when the rounded signature did not change. It also compares the live light with the target, because `AreaLight` used to overwrite it after the fact: that drift check is what stopped the surface sticking at 19.0.
- `AreaLight` keeps its 19.0 / 0.22 baseline only for the workings and as a fallback; it no longer writes it when the cycle runs.
- New `src/client/UndergroundLight.luau`: below y = -6 the client puts the old underground preset back (clock 19.0, brightness 0.22, ambient 16,16,22) and restores the surface values on the way out. Lighting written locally, so the mine stays dark at every hour.
- Capture: `tools/dayhours.py` holds an hour with the `HG_HoldHour` workspace attribute and shoots from one plaza spot. Four shots in `captures/p113/`: morning (8.0), noon (12.0), dusk (18.1), night (0.5). Measured live: morning brightness 2.10, noon 2.60 with exposure 0.22 and haze 1.00, dusk 1.60 with shift 255,188,142, night 0.97 with ambient 59,53,64 and outdoor 86,82,97.
- ROSTER ROOT CAUSE FIXED: `Roster.luau` read `COLOURS[g.id]` on an ARRAY, so the row was always nil and all 43 girls fell back to heritage "Mixed". Now keyed by id: **live 43 MATCH, 0 MISMATCH**.
- Pickaxe `1 ManualActivate` is honest now: PASS only when the dummy really activates the tool in its hand, otherwise a SKIP with the Handle, RequiresHandle and toolanim numbers printed.

## Pass 114 — painted cards, and two measured faults closed
- THE 22 FINISHED PICTURES ARE NOT IN THIS WORKSPACE. `research/cards/` holds `palettes.json` and nothing else: no `game/` folder, no `full/` folder, no jpg for any of the 22 ids. `tools/card_upload.py` reports `ready: 0 of 22, missing` for every one. There is also no Open Cloud key in the environment (secrets: GITHUB_TOKEN, ROBLOX_MCP_BRIDGE_URL, ROBLOX_MCP_BRIDGE_TOKEN), so even with the files nothing could be uploaded.
- Ready and wired anyway: `CardArt.PENDING` lists exactly the 22 ids; `CardArt.PICTURE = { 0, 0, 1, 0.60 }` is the picture band; `CardArt.draw` puts an `ImageLabel` (ScaleType Crop, ZIndex 2, inside the card frame) in that band when `CardArt.artId(g) ~= 0`, and the drawn portrait otherwise. The plate, its five things, the frame, the corner radius and the colours are untouched. `tools/card_upload.py --upload` checks each file (JPEG, 512x512), uploads as an Image, polls the operation and writes the id into `CardArt.ART`; without a key it prints BLOCKED and writes nothing.
- THE CARD WAS BROKEN IN GAME, AND HAS BEEN SINCE PASS 107: `portrait()` called `clothOf(g)`, which was declared BELOW it, so every `CardArt.draw` threw "attempt to call a nil value" at the portrait. The colour helpers moved above `portrait`; the in-game card draws again (proof: `captures/p114/card-320-mica.jpg`).
- THE MINE PRESET COULD NOT BE HELD BY THE CLIENT: Lighting replicates from the server, so the client's local preset was overwritten four times a second. Measured in the mine: clock 10.27, brightness 2.43 at y = -112. Lighting now has ONE owner, `DayCycle`: while any player is below the mouth (y = -6) it applies clock 19.0, brightness 0.22, ambient 16,16,22 and pauses the surface clock. Measured after the fix: server clock 19.00, brightness 0.22, ambient 16,16,22, HG_Underground true.
- `UndergroundLight.luau` keeps its place as the zone reporter. **Pass 135 correction:** this line used to say it no longer writes Lighting, and that was false - it wrote ClockTime, Brightness, Ambient, OutdoorAmbient, FogColor and ExposureCompensation at lines 93-98 and 107-119, per player. It writes no Lighting property now; the light belongs to `DayCycle` (surface) and `ZoneLight` (the workings).
- Small width: measured ink at 320 px is 33 / 22 / 18 px with the picture band and without it, so the picture takes no space from the name, the pill or the ability line.

## Pass 115 — what killed the friend's player, and the 22 picture ids
- THE DEATH, MEASURED: with the place as it stood, a natural character came in at **4016,-112,412**, the stray `Workspace.SpawnLocation` at (4019,-116,409). A respawn does not pick a new spawn; it goes back to the one the character came in on. Where that spawn's floor has a hole the character falls past `FallenPartsDestroyHeight` (-500) and dies, and the next respawn drops it in the same hole: "dies almost at once, over and over". Master's own session stood on the small floor patch there (30 samples, hp 100, y -112) which is why he never saw it and his friend did.
- RULED OUT by measurement: the neck check (0 Motor6D joints, RequiresNeck back on at t=8 s changed nothing, 24 samples hp 100; NeckGuard from pass 106 is on), kill parts (14 `ThroatSpike` at y -552 in HG_Abyss, nothing above -500), self-starting rigs (`FallRig` builds its own parts at 6000,400,6000 and never touches a character), `People` (NPCs only), and every other plain Script in the place (read: none writes a player's Health).
- THE FIX, two halves: the place file now has `Workspace.SpawnLocation` `Enabled=false`, `Neutral=false`, `HG_Retired=true` (nothing deleted), and `src/server/ServerGuard.luau` (new) turns off any spawn that is not the village, under y -60 or farther than 400 studs, pins `player.RespawnLocation` to the village spawn on join, turns `RequiresNeck` off on every character on every server, grants one fresh character for a death within 6 s of spawn (max 3, then it stops and logs), and puts a character below y -60 back on the village ground.
- PROOF after the fix: first character 4001,4,815; a forced natural death respawned at 4003,4,813; 30 samples a second apart all hp 100, state Running, no death; the walk went 19 studs in 10 s (the plaza edge stops it). Two R6 dummies on the plaza: hp 100 for 30 s, then 21 studs in 1.7 s and 1.5 s. Traces in `captures/p115/health-trace.txt`.
- THE 22 PICTURE IDS DO NOT RENDER: `mica 72570624951761`, `bree 80724405059121` and `kit 103867941979630` in an ImageLabel in the running game all read `IsLoaded=false` (and again after 3 s), while two public image ids in the same session read `true`. `rbxthumb://type=Asset|Image|Decal` and the raw `rbxassetid` were false too. A Decal asset needs its underlying **Image** id; that is the next step (`tools/card_upload.py` uploads as Image and writes the id into `CardArt.ART`).
- Wired anyway: `src/shared/CardArtIds.luau` holds the 22 ids, `CardArt` fills `CardArt.ART` from it, and `CardArt.draw` now builds her drawn portrait for EVERY girl and lays the picture over it (ZIndex 6, above the drawn head, below the not-met veil, inside the band that stops at the plate), so an image that fails leaves her drawn face, never an empty band. Shots: `captures/p115/card-320-mica.jpg`, `card-320-bree.jpg`, `card-320-sable.jpg`, plus `decal-test.jpg`, `known-id-test.jpg`, `thumb-test.jpg`.
- Text sizes unchanged: `CardArt.page` and the plate were not edited, so the pass-114 measurement at 320 px holds (name 33, ability 22, sentence 18).
- 667 tests pass; place left in Edit with Play stopped.

## Pass 116 — the 22 pictures are Image assets now, and still do not load
- `src/shared/CardArtIds.luau` replaced with the 22 Image asset ids from Master (`mica 74199049807831`, `bree 107229022150641`, and the other 20). Same file, same shape, so `CardArt` reads it unchanged.
- MEASURED IN THE RUNNING GAME, visible ImageLabels: `mica`, `bree`, `rook`, `cass` and `kit` all `IsLoaded=false` over three 16 s runs and one run after a further 70 s wait with `ContentProvider:PreloadAsync`, while the control `6444884337` (a public image this place already uses) read `true` in every run. A first run read `control=false` too, because that GUI was `Enabled=false` and a hidden ImageLabel does not load; every run with a visible control is in the "false" list above.
- So **0 of the 22 draw a picture yet**. The ids may still be under review or not approved for this experience. Nothing else was changed: her drawn face is built first and the picture is laid over it, so a card with an id that does not load still shows her face and a whole plate.
- Shots: `captures/p116/card-320-mica.jpg`, `card-320-bree.jpg`, `card-320-sable.jpg`. Frame, plate, pill, number and colours are untouched.
- Text sizes unchanged: `CardArt.page` and the plate were not edited; the same crop measured on p114 and p116 art gives the same ink (24 / 5 / 16 px), and the pass-114 33 / 22 / 18 figures come from the same unchanged boxes.
- Pickaxe and swing animation: not touched this pass.

## Pass 118 — the 22 card pictures draw
- CAUSE OF THE LAST TWO FAILURES: the Open Use flag was at the top of the upload request; Roblox reads it in `creationContext.assetPrivacy`. The third upload sets it there, and the images load in this shared place.
- PROOF BEFORE WIRING: `mica 90345925998487` and `bree 116946360370612` in a visible ImageLabel read `IsLoaded=true` at every sample of three 16 s runs, with the public control `6444884337` true in the same runs.
- ALL 22: 22 ImageLabels built from `CardArt.artId`, one per id, 6 s wait -> **22 loaded, 0 not loaded** (`[anwe,bree,cass,corin,dora,elska,ines,ivo,kit,mica,mira,nan,nell,ode,odile,pip,rook,sera,tamsin,tobit,tove,ysolde]`).
- TABLE: `src/shared/CardArtIds.luau` holds the 22 Open Use ids, same name and shape, so `CardArt.PICTURE` reads it unchanged.
- ONE FRAME FAULT FOUND IN THE SHOT AND FIXED: at `ZIndex 6` the picture covered the card's own top band, so "ROUGH LV 1", the crest and the gem vanished. The picture is now `ZIndex 2` (over the drawn head at 1, under the rarity strip at 3, the crest at 4-5 and the number at 6) and carries the card's `UICorner` 0.04, so the top stays round. Re-shot and checked.
- Shots: `captures/p118/card-320-mica.jpg`, `card-320-bree.jpg`, `card-320-sable.jpg`; notes in `captures/p118/notes.txt`.
- Text sizes unchanged: same crop on p114 and p118 art reads 24 / 5 / 16 px. The 21 girls without a picture, the plate, the pill, the number, the pickaxe and the swing were not touched.

## Pass 119 — two travel doors in the village, and the honest refusal
- WHERE: on the plaza floor east of the quest board, side by side along z, facing west into the plaza. `HOLLOW LANTERNS` at (4022, 0.6, 802) for place 88551879661322, `LOST MERIDIAN` at (4022, 0.6, 816) for 91217345840369. 8 wide, 9 tall, 6 studs of clear floor between the frames. The floor in front of the board is the spawn platform, so the pair took the first clear ground beside it; the spawn, the board, the shopkeeper and the street stay clear.
- WHAT: `src/server/TravelDoors.luau` builds both doors from parts (sill, two posts, lintel, panel, two braces, sign with the name, handle, lit gem) in the town stone and timber, all anchored, and starts from `VillageCavern`. Every value is in its `Config`: the two place ids, the cooldown, five attempts, the retry and flood delays, the wording.
- PROMPT: a `ProximityPrompt` on the handle, `ActionText` "Travel", distance 12, hold 0, no line of sight needed. Measured in Play: `PromptShown` fired at 3.0 studs. A prompt on the door panel never showed (the panel hides it); the handle in front of the panel fixed that.
- THE JUMP: save first (`Save.save`), then `TeleportAsync(placeId, {player}, TeleportOptions)`. Roblox refused all five attempts with "Teleports to places of other experiences are not supported during play testing." The player is told "This route is not open yet." and `BETA_TravelState` reads `refused`. Nothing was faked and nobody was sent elsewhere.
- `src/client/TravelDoorsClient.luau` handles `TeleportInitFailed` on the client, prints the exact answer and shows the line. Evidence in `captures/p119/notes.txt`.
- The doors are built at runtime, so the place file holds the script, not the geometry. Live bytes match the repo: TravelDoors 12473, TravelDoorsClient 2245, VillageCavern 45482.

## Pass 120 — the ids point at the live copies, and a real jump
- The two map ids in `Config.Warp.Places` are the master's published copies inside BETA's universe (10783977372): Hollow Lanterns `107283362385679`, Lost Meridian `86033568702773`. The old ids `88551879661322` and `91217345840369` are separate experiences now, are gone from the table, and are never used. The id-to-map mapping is still a **guess** (Master said to link either one and fix it later); the arrival below is what settles it: the place the HOLLOW LANTERNS door led to holds `Workspace.HG_HollowLanterns_Detail` and the `HG_Hollow_Sway` scripts.
- A REAL JUMP, measured in Play: the HOLLOW LANTERNS door's own prompt was pressed in BETA and the session came up in place **107283362385679**, character at -1.2, 4.8, -10.4, with `Workspace.SpawnLocation` 5 studs away, `Workspace.HG_Beta_Link` (the return gate and its pad) 25 to 31 studs away and `Workspace.HG_HollowLanterns_Detail` (lantern fungus, rods) all round it. No refusal text was printed at all: `Teleports to places of other experiences are not supported during play testing.` no longer applies now that the copies live in the same universe.
- The harness character in BETA would not walk (its `WalkToPoint` was reset to its own position every frame, so `MoveTo` from client or server did nothing). For that one press the door was pivoted to the player for the running session only, so the prompt was in range; nothing was saved. Master then walked both doors in the live game and travelled for real, so the wiring does not rest on the harness.
- Picture of the arrival: `captures/p120/arrival-107283362385679.jpg` (cave floor, dark arches, green GlowCaps, the red fungus tree in the distance).

## Pass 121 — the same pair of doors in both map places
- WHERE, Hollow Lanterns `107283362385679`: spawn 0, 0.5, -10; return gate `HG_Beta_Link` with `ReturnPad` at 0, 0.5, 14 and its arch at z 18. The pair stands on the path between them: `Door_Wellmouth` at -7, 1.93, 4 -> 102583151469622 and `Door_LostMeridian` at 7, 1.80, 4 -> 86033568702773, yaw 0, facing the player who walks up from the spawn.
- WHERE, Lost Meridian `86033568702773`: spawn 0, 0.58, 0; `ReturnPad` at 0, 0.58, 14, arch at z 18. `Door_Wellmouth` at -7, 1.05, 4 and `Door_HollowLanterns` at 7, 1.05, 4, the same yaw and the same builder.
- SAME LOOK AND SAME PROMPT: one builder (`src/server/TravelDoors.luau`) for all three places, so the stone, timber, panel, braces, name board, lit gem and handle are identical. The prompt is on the handle, `ActionText` "Travel", distance 12, hold 0. The y of each frame comes from a raycast (`groundAt`), so it stands on that place's own floor.
- ONE SCRIPT PER PLACE reading `ReplicatedStorage.Shared.Config`: the map copies had no `Shared`, so the same `Config` module was copied in unchanged (8790 bytes) rather than inventing a second table. `HG_TravelDoors` is written as a `Script` in `ServerScriptService` and starts itself (`if script:IsA("Script") then`); in BETA the same file stays a ModuleScript started by `VillageCavern`. `HG_TravelDoorsClient` in `StarterPlayerScripts` shows the line and prints the refusal if one comes. Save is optional there (`pcall` + `WaitForChild("Save", 5)`) because a map place has no Save module; the log says so and the doors still work.
- BYTES READ BACK IN EACH WINDOW, compared with the repo: Config 8790, HG_TravelDoors Script 14111, HG_TravelDoorsClient LocalScript 2245. Identical in both places.
- SHOTS from player height: `captures/p121/hollow-lanterns-doors.jpg` and `captures/p121/lost-meridian-doors.jpg`; notes in `captures/p121/notes.txt`.
- NOT TOUCHED: no `HG_Warp_*` part, no spawn, no floor, no ore node, no leftover idle character. No place was saved and nothing was published. All three windows left in Edit with Play stopped.

## Pass 135 — one light for everyone: the surface is the clock's, the workings are the server's
- THE SURVEY THE JOB POINTED AT IS NOT IN THIS REPO. `docs/LIGHTING-WRITERS.md` does not exist and `53f7d43` is not in `git log --all` (or any branch), so the writer list was rebuilt from the code: 3 client writers (`UndergroundLight`, `MineLifeClient`, `QualityClient`) and 5 server writers (`DayCycle`, `VillageCavern.applyPalette`, `AreaLight`, `RusticLook`, `VaultDress`).
- WHAT WAS WRONG. `Lighting` is one object per server, and three client scripts wrote it per player: that is the mixed day and night patches the owner saw. `VaultDress` wrote a vault mood for the WHOLE place at boot; `VillageCavern.applyPalette` wrote the clock, the brightness and both ambients at boot; `AreaLight` and `RusticLook` each kept a second dusk or underground baseline. `DayCycle.apply` also wrote `workspace:SetAttribute("HG_Sky", {...})` - a dictionary, which Roblox rejects ("Dictionary is not a supported attribute type"), so it threw on every tick.
- WHAT WAS DONE, in the order the job asked. (1) `DayCycle` is the only surface writer, and `apply` returns false while `workspace.HG_DarkZone` is set. (2) Per client file: `UndergroundLight` is now a zone reporter only (it publishes `workspace.HG_Zone` for the HUD and writes no Lighting property); `MineLifeClient`'s per-player Brightness/Ambient/Atmosphere block is gone; `QualityClient` no longer writes `GlobalShadows`/`ShadowSoftness` (it keeps a local `low`). (3) New `ZoneLight` (server): six dark zones measured from the built world - mine and cavern from the models under `VillageCavern`, vault from `Tier_vault`, deep well from `DeepWellPortal`, hall from the `E_DescentStair` folder, trail from `HG_DeepTrail` - one fixed preset each, 4 Hz. A player in a dark zone sets `HG_DarkZone` and the whole server takes that zone's preset; the surface clock takes the light back when the last player leaves. `VaultDress`'s boot mood is now a log line, `VillageCavern.applyPalette` keeps only its post effects, and `AreaLight`/`RusticLook` write no light at all.
- MEASURED IN PLAY. Mine at (4360, -28, 920): `ClockTime` 19.00, brightness 0.22, ambient (16,16,22) at 06:00, at 12:00 and at 22:00 - identical three times. Deep well at (4240, 24, 800): 19.00 / 0.22 / (16,16,22). Descent hall at (4044, -129, 642): 19.00 / 0.22 / (16,16,22). Deep trail at (5402, 14, 1907): 19.00 / 0.22 / (16,16,22). Surface: 8.92 then 10.52 after 180 s (1.60 hours, and 180 s / 112 s an hour = 1.61), so the 45-minute cycle still runs.
- WRITE SITES AFTER THE FIX: 8 assignments in 2 server files (`DayCycle` 4: ClockTime, Brightness, Ambient, OutdoorAmbient; `ZoneLight` 4: the same), and 0 in any client file. `scripts/test/test_lighting_writers.py` holds that line (7 tests).
- ONE LIGHT, ONE ANSWER: no player can see a different light from another. `Lighting` has one server value, no client writes it any more, and every client reads what the server set.
- NOT MEASURED, SAID PLAINLY: the vault preset was never read with a player inside it - the character placed on the vault floor at (4360, -116, 1140) died and came back on the plaza in under 0.3 s - so the vault numbers are source only. Two players at once were not observed on this VM; they cannot differ, because there is one `Lighting`, but a second client was not seen. A surface player's sky goes dark while somebody is in the mine: that is the price of one shared light, and it is the behaviour the owner asked for.
- ALSO: `ReplicatedStorage.Shared.Zones` was NOT in the place, so both the old client zone test and the first `ZoneLight` run fell back to the built-in boxes (which are centred on the origin; the workings stand at x 4360, z 900). The module is now pushed and the volumes are measured from the parts.
- Saved as TeamCreate version 339. Nothing published.

## Pass 136 — the source the place has run goes back into `src`, and the swing gets its phases
- THE REPO WAS BEHIND THE PLACE. Passes 132-135 were in the working tree and in the place, never in a commit, so `origin/main` still built the old doorways. All of it is committed now, and the four agreed numbers in `docs/PLACE-CONTRACT.md` turned `locked`, so a rebuild cannot put them back.
- PER FILE, WHAT CHANGED. `src/server/TravelDoors.luau`: `Cfg.height` 9.00 -> **9.60** (lintel bottom 7.80 -> 8.40, clear height 7.40 -> **8.00**), and `buildDoor` now **adopts** `Door_<key>` through `piece()` - it re-shapes the standing frame and sets `TravelPlaceId`, and `Doors.start` counts it (`built` / `adopted`). `src/server/DeepWell.luau`: `Portal step` was 18 x **0.80** x 9 at y 0.40 (top 0.80) and is now 18 x **0.50** x 9 at y 0.05 (top **0.30**); its sign post went from one post in the walkway to two at -5 and +5. `src/server/VillageCavern.luau`: the mouth floor went from 3.00 to the street's **0.10**, `Landing` 9 -> **11** long at z+3.5, `Mouth lamp` 6.50 -> **8.20** over the floor at z+3.5 (lowest headroom **7.50**), the steep 15-stud flight became `Entry stair` **18 steps at 2.00 run** from 0.10 to -18.00 at z 917 plus `Entry stair low` **14 steps** to tier 1, and `openMouth()` cuts the 12 x 39 channel through `HG_TownFloorPatch_South`.
- SWING, ON THE 30 FPS GRID. `Shared/PickaxeSwing.luau`: windup **4** frames, strike **3**, contact held **5** (the impact frame plus **4** frames of hitstop), recovery **8**; 20 frames = **0.6667 s**, impact at frame **7** = **0.2333 s**, and the old 0.20 s strike now sits inside the strike phase. The chamber on frame 4 is 74 degrees back where the idle is within 3, and the grip weld adds up to 30 degrees of its own arc.
- THE HIT IS A MARKER. `PickaxeSwing.MARKER` = "Hit" is read with `GetMarkerReachedSignal`; the built-in clip carries no markers and uploads are not allowed, so the pose clock raises the same named marker at frame 7. One `fired` guard makes the blow land once. `MineLifeClient` fires the `Swing` remote from that marker, so the seam damage, the strike sound and the dust are one server call. The old `Mine_SwingAt` replay is gone (it started a second swing 0.3 s behind the first).
- MEASURED IN PLAY, ONE REAL CLICK at the plaza outcrop (3987.9, 4.3, 822.3), pickaxe in hand, reach 10: marker frame **7** at **0.2669 s** (the first render at or past 0.2333 s), the seam went to **1 hit, stage CRACKED**, and the server's `Mine_HitWall` was **0.031 s** after the client's `HG_MarkerWall`. Contact pose held **6** measured frames, **0.1998 s**. Arm: windup **8.0** degrees, contact **16.5**, peak **84.6**.
- WHAT THAT MEANS, SAID PLAINLY. The marker, the one-blow guard, the hold and the one-call damage are proved. The arm's peak still lands **after** the contact frame (16.5 degrees at frame 7 against a peak of 84.6), because the built-in slash cannot be retimed without a custom animation asset; only the tool's own 56-degree grip arc reaches the chamber and the contact pose. That is the gap left for the next pass, and the stills from this run are not usable: both captures show "No pickaxe equipped" after the seam broke.
- Saved as TeamCreate version 348 under the lock, then released. Nothing published.

## Pass 137 — the swing is our own arc, and a strike needs a pickaxe in the hand
- NO BUILT-IN SLASH, NO UPLOAD. `Shared/PickaxeSwing.luau` was rewritten (477 lines): the tool's own `RightGrip` weld is turned by our keyframed arc, `weld.C0 = rest * offset(pose)`. There is no `LoadAnimation` path unless a clip is set: `CLIP_ID = nil`, and the `GetMarkerReachedSignal` connection is kept for the day we own one. The R15 shoulder is not touched (it is an AnimationConstraint), and the legs are never written.
- THE PHASES ARE A TABLE. `PickaxeSwing.TIMING[tier]` holds windup / strike / hold / recovery in frames at 30 fps, one row per tier (4 / 3 / 5 / 8 today). `PickaxeSwing.ARCS[kind]` holds the chamber, the contact pose and the shift. The keys, the impact frame and the swing length are built from those two tables in `buildTrack`, so the owner can slow one tier by editing one row. `impact = windup + strike`, so impact is frame 7 at 0.2333 s and the swing ends on frame 20 at 0.6667 s.
- THE HIT LANDS ON THE CONTACT POSE. Measured in Play, one real click at the plaza outcrop (3987.9, 4.3, 822.3) with the pickaxe in hand: marker frame **7** at **0.2667 s** (the first render at or past 0.2333 s), the seam went to **1 hit, stage CRACKED**, and the server's strike call was the same call that fired the dust and the sound. The tool's own angle: chamber **74.1** degrees at frame 4, contact **83.9**, peak **84.0** - the contact pose is the peak. Contact held **6** measured frames, **0.1985 s** (5 frames plus the measurement's one).
- A STRIKE NEEDS A PICKAXE. `PhysicalMining.strike` now calls `pickaxeInHand(player)` first and returns false with no hit, no dust, no sound and no Shards; `MineLife`'s swing remote drops a creature hit the same way; the client's `swing()` returns before it plays anything. Proved with a real click on the same seam with the pickaxe in the Backpack: seam hits stayed `nil`, `Mine_Swings` stayed `nil`, and the log said `[Swing] no pickaxe in the hand: no swing`.
- THE TOOL SURVIVES A BREAK. The old failure was a respawn: the seam's chunks knock the miner down, and a fresh character puts the tool in the Backpack. `ToolOwn` now equips the pickaxe again after a respawn (`pcall(ToolOwn.equip, player, "pickaxe")`). Proved: three clicks broke the outcrop (stage 3, `Spent` true) and the character still held `Starter Pickaxe[pickaxe]` with 0 pickaxes in the Backpack.
- STILLS, TOOL IN HAND: `captures/p137/swing-a.jpg` is the chamber (pick head up by the shoulder) and `captures/p137/swing-c.jpg` is the contact (pick swung down across the body). A 0.12 time scale was set on the client for the captures only; the pose, the arc and the marker are the real ones.
- Saved as TeamCreate version 349 under the lock, then released. Nothing published.
- THE SUITE IS RED ON SOMEONE ELSE'S FRESH RULE: `test_ui_contract.py` (their pass, `ui contract: the bag and the buttons on a 320 px phone`) fails on 8 bag and button rows - 340 px bag on a 320 px screen, 26 px close buttons, no outside tap, no Escape. None of those files changed in this pass, so they were left alone and the rows are theirs to fix. The pickaxe and place-contract tests are green.

## Pass 138 — the bag starts closed
- THE FAULT. `BagClient.open()` (called at boot) built the panel with `Instance.new("Frame")`, which is visible at once, then called `readGems()`, which waits up to 10 s for `ShopRemotes.Gems`. The hide at the end of the file ran only after that read, so the bag was on screen from load until the shop answered.
- THE FIX. `open()` now builds the panel with `panel.Visible = false` at line 96, before `readGems()`, and the boot read still fills the gem counts while the panel stays closed. A full-screen `HG_BagCatcher` TextButton sits behind the panel and hides it on a tap outside; the CLOSE button hides both.
- MEASURED IN PLAY. At load with no tap: panel `false`, catcher `false`, and the line already read `Gems: 0 held, shards 0`. A real click on the BAG button at 1017,1065: panel `true`, catcher `true`, counts still filled. A click on CLOSE at 1277,688: panel `false`. Open again, then a click at 300,400 outside: panel `false`.
- THE ROW IS GREEN: `bag-starts-closed` passes with "the bag hides before it reads the gems, and only the bag key shows it", and `exit-outside-tap` went green with the catcher. The other UI rows (width, close size, Escape, bag-key toggle, close clearance) are separate work and were left alone, so `test_ui_contract` still fails on them.
- A SECOND CLIENT WAS NOT OBSERVED: this Studio has one player and `start_stop_play` has no player-count option. The panel is built by the same client code on every join and nothing shares it between players, but a real second join was not seen.
- Saved as TeamCreate version 350. The lock is kept, as asked, until its 20-minute expiry. Nothing published.

## PASS 140 - the arm swings (2026-12-12)

The pickaxe swung alone for three passes. The R15 shoulder in this place is an `AnimationConstraint`
(plus a `BallSocketConstraint`), and the comment that said a `Transform` write is reverted was half right:
the value is stored, then the Animator's own evaluation wins before the joint is solved. What was missing
was the phase. Measured in Play, on the game's client:

- `RunService.PreSimulation`: the same -70 degree write lifts the right hand from y -0.954 to +0.549 in
  torso space. `RenderStepped`, `Heartbeat`, `PostSimulation` and `BindToSimulation`: 0.000.
- A runtime `KeyframeSequence` (server `RegisterKeyframeSequence`, client `Animator:LoadAnimation`, Action
  priority) played at weight 1.00 and moved the arm 0.000 with a `Pose` named `RightShoulder` or
  `RightUpperArm`. The engine docs say the pose name is the part name; it was not needed here.
- The swing's own loop now runs in `PreSimulation`: it reads the shoulder `Transform` once, adds the pose
  pitch, writes it back, and on the last frame writes the pose recorded at equip and stops.
- `ARM_SIGN = -1` because the arm's local X pitch runs opposite to the grip arc: measured, +74 lifts the
  hand to 2.200 over the torso centre and -84 drops it to -0.960, which is the blade over the shoulder at
  the chamber and down at the seam on contact.
- The `RightGrip` weld is held at its rest C0, so the tool is rigid with the hand: 0.000085 studs of
  relative movement across a swing.
- Ten swings, fast clock: hand 0.806 before and 0.806 after, arm drift 0.493 degrees, `HG_ArmRest` 0.206,
  `HG_ArmDrift` 0.138. Shoulder angle 74.08 degrees at the windup, 83.83 to 84.23 at the contact.
- Proof-only switches: `HG_SwingSlow` (already there) and `HG_SwingHold`, which parks the clock on the
  contact frame and is re-read every frame so clearing it lets the swing finish.
- Stills: the capture rig framed the wrong body or the wrong moment on most attempts and Play dropped to
  Edit twice mid-run; `captures/p140/` holds the attempts. The numbers above are the proof.
