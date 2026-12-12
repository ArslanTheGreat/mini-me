# RESUME — where the work stands

## PARKED: the boats (passes 16–24)

* `VehicleBay` now owns pads properly: every `GaragePad_<vehicle>` part carries its own
  `ProximityPrompt` and spawns onto itself, and `quick_summon` scans the workspace at call time.
  That part is proven live.
* `launch_point(pad)` steps seaward 2 studs at a time to 60 and launches a hull only where the
  downward ray finds sea, else the pad refuses. That is proven: with no water in reach the summon
  returns false and nothing spawns.
* **The open defect:** `GaragePad_skiff` sits at **(−120, 0, 98)**, which is **more than 60 studs
  from water**. The pads must move to the harbour water edge. That is the next boat commit.
* After the pad move: launch proof (water under the hull, three consecutive seconds at 30+ studs/s),
  then the crossing, the landing on `BeachPier`, the reboard, the return leg, and the **owed frame**
  of the player standing on the Ember Isle pier with the volcano behind.
* Still owed after that: respawn-after-destruction, sub oxygen numbers, dual 3D cards and live
  miners, the pier sea mark, the clear-line lens helper, hut and market trim.

## ACTIVE: the BETA merge (pass 24 onward)

The place on the bridge is `hiddengems_m0` (103313615111046): the full Hidden Gems script tree plus a
hand-placed mine hub. The capture lives in `projects/hidden-gems-beta/extracted/`, the plan in
`projects/hidden-gems-beta/REPORT.md`. Next step is world data first: turn the capture into a
versioned builder.

## Pass 25 update

* **Done and proven:** `HubMap.luau` rebuilds the BETA hub exactly (69 parts, sample distance 0.0000)
  and `Boot` places it at **(0, 0.5, 240)** on the coast.
* **Open:** `quick_summon` returns false at the harbour pads too, so no hull spawns and the launch
  proof is still owed. Probe the seaward ray at steps 4/20/40/60 from `GaragePad_skiff` at
  (22, −1, 314) first.
* **Not started:** cavern tiers 1–3, hub material pass, mining-loop wiring.

## Pass 26 update — cavern

* **Built:** `Cavern.luau` — shaft, three tiers, one pocket per tier, 900 s reset. Proven live:
  floors −33/−75/−117, seams 13/16/20, one pocket wall each, rock families and light levels per row.
* **Working:** `open_pocket` opens a pocket wall, lights 5 seams to brightness 6 / range 40;
  `reset` restored 51 states.
* **Broken:** walking into it. The descent beam does not meet the tier floors, so a humanoid stays on
  the hub floor. Fix: real stairs or a flush ramp, and the shaft must sit inside the hub floor slab.
* **Not done:** material pass, mining-loop wiring, 30-second proof, boat water probe.

## STOP — the bridge is on the WRONG PLACE (fingerprint, no guesses)

Probe of the place the Studio bridge is attached to, printed in Edit mode:

```
PlaceId=103313615111046 Name=hiddengems_m0
WorkspaceBaseParts=70  WorkspaceDescendants=105  WorkspaceChildren=5
  01 StaticMap        [Folder]        children=39 desc=84
  02 Terrain          [Terrain]       children=0  desc=0
  03 FallbackFloor    [Part]          children=16 desc=16
  04 FallbackSpawn    [SpawnLocation] children=0  desc=0
  05 Camera           [Camera]        children=0  desc=0
distinctive=none
```

No name anywhere in Workspace contains water, house, wheel, bridge, roof, tree or cliff.

**70 parts is not a village.** So the bridge is not attached to the "HidDen Gems [BETA]" village
window the owner has open. Every extraction and every build in passes 24 to 26 was done against this
70-part place, not the village.

Nothing was built, extracted or injected in this pass.

**What has to happen before any more work:**
1. The owner brings the village window to the front in Studio and confirms the bridge is attached to
   that window (Roblox Studio only attaches the studio MCP bridge to the focused window).
2. Re-run this fingerprint. A village world must show hundreds of BaseParts, and distinctive names
   with water, house, wheel, bridge, roof, tree or cliff.
3. Only then resume: extract to `projects/hidden-gems-beta/extracted/village/`, then the merge plan.

**State of the repo work that used the 70-part place:** `HubMap.luau` (69 parts) recreates that
place's mine hub exactly, and `Cavern.luau` builds under it. Both are correct code for the wrong
world, so they are kept but must be re-pointed at the village once it is extracted.

## THE GUARD CHANGED — universe id, not place id

```
GameId=10783977372   → continue
```

First action every pass: print `game.GameId`, `game.PlaceId`, `game.Name`, Workspace BasePart
count. Any other GameId means the bridge is attached to a different world: say which one, change
nothing, stop.

## The village is real and captured (2026-12-10)

`projects/hidden-gems-beta/extracted/village/village-datamodel.json` — 5,028,358 bytes, parses,
101/101 checksum windows byte-exact. 18,509 BaseParts, 42 scripts, 1 SurfaceAppearance, 0
MaterialVariants, 8 decals, zero terrain voxels. Report: `REPORT-village.md`. Script sources:
`scripts/`.

Key positions: spawn (4019, −115.76, 409); `Ore winding tower 1` (3937.9, 40.5, 715.6); tower 2
(4135.8, 48.9, 696.2); tower 3 (4188.5, −95.8, 386.3); Springveil falls x 3926–4350, y −1307 to
174. Palette: Grass, Slate, Wood, Limestone, red roof (164,76,51) and teal roof (86,132,118).

**The place already ships `ServerScriptService/BetaServer` with `Save`, `Inventory` and
`MiningService`.** Our loop must extend those, not add a second save.

Next, in order: `VillageMap.luau` proven exact → cavern re-pointed at (3941, 44, 722) under tower 1
with a walkable stair shaft → material pass in the village palette → mining loop with the
30-second first find.

## Pass 29 — the village blocks the walk-in (measured, with pictures)

**Guard:** GameId 10783977372, PlaceId 102583151469622, 19,247 parts. Passed.

Built: stairs instead of a ramp (every step top sits exactly on the walking line), a steeper first
flight, and the mouth anchored to the street (ledgeY 0). Cavern live: 52 seams, tiers −34 / −76 /
−118, 90 shaft pieces.

**Why the player still cannot walk in — two proven blockers:**

1. `Workspace/HG_Town_G0/A_Backbone/Parapet` (59 × 4 × 5 at z 732) and
   `HG_Town_G0/HG_Town_G8_Ground/RimGuard` (59 × 18 × 3 at z 732) form a solid wall across the
   ledge from x 3906 to 3965.
2. **`StreetFloor_Bedrock` sits at y = −2 across the whole street** (probed at z 704, 716, 728, …,
   860 — every ray hits it at −2.0). Everything we dig below y −2 is inside solid rock. The stairs
   render, but the slab stays.

Also measured: the chosen spot (3941, 722) is a *planter bed* (`PlanterWall`, `Handle`, and the
planter's coloured spheres). The player stops at z 716, y 3.0 on Grass, 6 studs short of the mouth —
seen in `captures/pass29/mine_mouth-1.jpg`.

**Next, needs one decision:** either
- cut a 12 × 14 hole through `StreetFloor` and `StreetFloor_Bedrock` at the entrance (edits village
  content, one part each, reversible), or
- move the mouth to the open rim beyond the parapet, where the ground falls away and there is air
  below y −2 (probe x 3980–4100, z 740–860 for open air first).

No mining proof, no HUD, no material pass, no animation, and no tier pictures this pass.

## Pass 30 — mouth moved to the open rim (no village part touched)

**Guard:** GameId 10783977372, 19,281 parts. Passed.

Rim probe (x 3980–4100, z 740–860, air below −30, within 130 of tower 1) found four spots:
(4040,750) 112 studs from the tower, (4050,740) 119, (4050,750) 121, (4060,740) 128. All on
`StreetFloor` at y 0 with nothing below y −34.

**Built at (4040, 0, 750):** mouth with stone courses, chipped lintel, timber posts, and our own
timber walkway (deck 10 × 0.6 × 25 at (4040, −0.3, 736), rails, posts, beams) from the street edge
to the mouth. Cavern live: 52 seams, 437 pieces.

**Pathfinding (PathfindingService, agent radius 2, height 5, jump on, slope 60):**
```
tower>mouth  Success   34 waypoints  ends (4040,1,744)  reachable=true
tower>timber Success   61 waypoints  ends (4040,1,894)  reachable=false   (walks the surface, y 1)
mouth>dark   NoPath    0 waypoints
dark>vault   NoPath    0 waypoints
```
So the street-to-mouth route is real. The interior is not in the nav mesh: the path to the timber
chamber ends on the surface above it. Next fix: widen the stair headroom, remove the roof slab over
the first flight, and re-run the same four path queries.

**Not done this pass:** the real W/A/S/D walk with per-second positions, the six pictures, the mine
loop proof, the Snip-For-Animals HUD, the palette pass and the world animation.

## Pass 31 — headroom raised; the nav mesh is stopped by village slabs above the tunnel

Changes: stair walls 14 tall, roof bottom at 11.9 above the walking line (was 8.4), all flights
12 wide (were 9–10), doorways 12 wide and 12 tall, ceiling split into two slabs with an 8-stud
skylight. Syntax clean.

Path queries after the change:

```
tower>mouth    Success  33 wp  end (4040, 1, 744)     reachable true
tower>timber   Success  62 wp  end (4040, 1, 894)     ends on the SURFACE
mouth>timber   Success  36 wp  end (4040, 1, 886)     ends on the SURFACE
timber>dark    NoPath    0 wp
mouth>dark     NoPath    0 wp
dark>vault     Success  52 wp  end (4040, -118, 1296) reachable true
```

**Why:** the village puts a roof over the whole tunnel line, measured at x 4040:

- `StreetFloor` y 0 from z 750 to about z 950,
- `Tread` y 0.4 at z 960,
- `BoulevardDash` / `Promenade` / `PromenadeOuter` y 12 from z 980 to 1120,
- `TownWall` y 43 at z 1140 and beyond.

The trench is therefore capped: the nav mesh runs on the slab above and cannot enter the cave.
Tier 3 is the only chamber the mesh reaches (Success, ends at −118), because it sits beyond that
line.

**Next:** the descent must be built outside the town's footprint — either through the town wall at
z ≥ 1140 (past the wall face) or off the rim at x > 4120 where the ray finds air. That is a survey
job plus a rebuilt entrance, not a headroom fix.

## Pass 31 — headroom raised; the nav mesh is stopped by village slabs above the tunnel

Changes: stair walls 14 tall, roof bottom 11.9 above the walking line (was 8.4), all flights
12 wide (were 9-10), doorways 12 wide and 12 tall, ceiling split into two slabs with an 8-stud
skylight. Syntax clean.

Path queries after the change:

```
tower>mouth    Success  33 wp  end (4040, 1, 744)     reachable true
tower>timber   Success  62 wp  end (4040, 1, 894)     ends on the SURFACE
mouth>timber   Success  36 wp  end (4040, 1, 886)     ends on the SURFACE
timber>dark    NoPath    0 wp
mouth>dark     NoPath    0 wp
dark>vault     Success  52 wp  end (4040, -118, 1296) reachable true
```

Why: the village puts a roof over the whole tunnel line, measured at x 4040:

- StreetFloor y 0 from z 750 to about z 950,
- Tread y 0.4 at z 960,
- BoulevardDash / Promenade / PromenadeOuter y 12 from z 980 to 1120,
- TownWall y 43 at z 1140 and beyond.

The trench is capped: the nav mesh runs on the slab above and cannot enter the cave. Tier 3 is the
only chamber the mesh reaches, because it sits past that line.

Next: build the descent outside the town footprint - past the wall face at z 1140, or off the rim at
x > 4120 where the ray finds air. That needs a survey and a rebuilt entrance.

## Pass 32 - the chosen rim is itself a street slab

Guard: GameId 10783977372, 19,316 parts. Probed x 4120-4220, z 720-900.

Every column there has a walkable surface at **y 0** and the valley floor is only at **y -7**
(`Wellmouth cliff`). Example rows:

```
(4120,720) rim 0 StreetFloor   valley AIR          dist 183
(4120,750) rim 0 StreetFloor   valley -7 cliff     dist 187
(4160,840) rim 0 StreetFloor   valley -7 cliff     dist 255
(4180,810) rim 24 Forge_RoofStepped  valley 0 StreetFloor   dist 257
(4200,810) rim 28 Forge_RoofStepped2 valley 22 Forge_Mass    dist 276
```

So the "rim" at these x is still the town's `StreetFloor` plateau, and a buttress from valley floor
to rim would be 7 studs tall. A mine cut into it would be capped by their slab exactly as before.
At (4180,810) and (4200,810) the surface is a forge roof 24-28 studs up, not open rim.

Nothing was built. The brief assumes open rim at x 4120-4200; the measurement says the slab runs on
past that. Next step is a survey east of x 4220 to find where `StreetFloor` actually ends, then put
the buttress past that edge.

## Pass 34 - rock spur built at the real edge (4360, 872); 5 of 6 paths green

Survey (x 4300-4400, z 760-880, two rays): the terrace is y 0 to z about 860 at x 4330-4333, then
`Wellmouth cliff` y -7 with AIR under it from (4340, 860) eastward. So the open valley edge is
z 862+ at x 4340-4400, not far to the east.

Built now: mouth at (4360, 0, 872) facing the terrace, timber bridge 11 studs (z 861-871), rock spur
walls at x 4324 and 4396 from y 6 down to -160, back wall at z 1194, 8 boulders and 6 moss patches at
the base. Tiers compacted inside the spur: timber z 900-960, dark z 1000-1060, vault z 1100-1180.
Live: 52 seams, 324 pieces.

Six path queries:

```
terrace>mouth   Success  13 wp  end (4360, -6, 874)
mouth>tier1     Success  31 wp  end (4360, 13, 928)   <- ends ABOVE the terrace
tier1>tier2     Success  54 wp  end (4367, -69, 1070)
tier2>tier3     Success  24 wp  end (4360, -118, 1140)
tier3>vault     Success   9 wp  end (4360, -118, 1172)
tier3>mouth     NoPath    0 wp
```

Five read Success, one NoPath, but two of the Success paths end at the wrong height (y 13 and y -6),
so the mesh is not trustworthy yet: it is partly routing over the spur top instead of into the
tunnel. The next fix is to stop the shaft trench intersecting the spur walls and give the entry
stair an open, flat landing at the mouth, then re-run all six until every end is within 6 studs of
the target.

Not done: the real-input walk, the seven pictures, the mine-loop proof, the HUD, the palette pass,
the world animation.

## Pass 35 - geometry numbered, mining proven through BetaServer

Geometry fixes in (12x9 landing inside the mouth at y 0, entry stair starts 6 studs behind it,
spur face split into two 30-wide segments with a 16-stud gap, spur top capped 2.4 thick). Three
`PathfindingModifier`s, all `Label = "Wall"`, `PassThrough = false`: two on the face segments, one on
the top cap. Every CreatePath passes `Costs = { Wall = math.huge }`.

Six queries (dist to target, height error vs the floor it should land on):

```
terrace>mouth   Success 11 wp  end (4360, -6.0, 872)  dist 0.0  heightErr  -6.0
mouth>tier1     Success 59 wp  end (4360, 13.0, 930)  dist 0.0  heightErr +47.0
tier1>tier2     NoPath   0 wp
tier2>tier3     Success 24 wp  end (4360,-118.0,1140) dist 0.0  heightErr   0.0
tier3>vault     Success  9 wp  end (4360,-118.0,1172) dist 0.0  heightErr   0.0
tier3>mouth     NoPath   0 wp
```

Two good, and the mouth leg still lands 47 studs high: `mouth>tier1` is still walking over the spur
top even with the wall cost at math.huge. Not rebuilding the spur again - the numbers are above.

Mining, by teleport-to-feature (allowed for content tests), real `MiningService._hit` on real
cavern seams, no injected rewards:

```
seam Seam_timber_2  4 hits in 0.78 s  cores 0 -> 1  toast "Found a Tier 3 core (III)"
3 seams in 1.07 s    cores 1 -> 3
```

Picture: captures/pass35/card-1.jpg.

## Pass 36 - lighting pass only

Source changes in `VillageCavern.luau`:
- lanterns every 12 studs on both walls of every lantern tier (was 18);
- one faint `Fill` PointLight per tier (0.7 warm / 0.12 seam colour) so no tier is pure black;
- warm `Mouth lamp` PointLight at the mouth, range 34, brightness 2.4;
- vault: 24x24 marked `Arena floor` (Neon, violet) with a 46-range violet PointLight, plus two
  braziers with Fire and a 30-range orange light each.

Live counts: 365 pieces, **27 PointLights**, 24 Neon parts. Lighting: Ambient 0,0,0, Brightness 2,
ClockTime 14, ExposureCompensation 0.

Mine loop re-checked after the change: `Seam_timber_4` at 8.5 studs, 4 hits, cores 0 -> 1,
toast "Found a Tier 2 core (I)". Loop still works.

Pictures (captures/pass36): mouth-1, tier1-1, tier2-1, tier3-1, tier3-arena-1. The first four are no
longer black - warm stone, cobble floor, the character lit - but all four frame the same entry
chamber and stair walls, so they do NOT show tier 2 or tier 3. Camera script set a Scriptable
camera per shot and the frames differ only slightly, so the tier views are unproven.

Not done: tier-specific pictures that actually show each tier, the Snipe HUD, palette pass,
animation, walk test.

## Pass 37 - camera method (player view + debug label), lighting tuned down

Picture method now: CameraMode Classic, zoom 6-12, PivotTo the character on the feature, wait 1.2 s,
capture with no Scriptable camera. A `DebugPos` ScreenGui draws `[tier] pos=(x, y, z) cam=(x, y, z)`
top-left in every frame (test frames only).

Pivot results (server returns the root position after 1.2 s):

```
mouth outside   (4360.0,   3.0,  848)   stayed on the terrace
mouth inside    (4360.0,  -4.0,  884)   sank 7 studs from y 3
tier 1 ask y -30 -> ended (4374.4, -71.0, 977)   fell 41 studs to another floor
tier 2 ask y -72 -> ended (4365.5, -72.0, 1062.3)
tier 3 ask y -114 -> ended (4360.0, -114.4, 1150)  held
seam close      (4358.3, -30.9, 933)   slid 20 in z
```

So the tier floors are not where the tier table says they are: a character placed at the tier 1
centre falls 41 studs. That is the real reason the earlier tier pictures all looked alike.

Lighting tuned after the first frames blew out: tier 2 seam glow 40/6.0 -> 20/1.5, vault stage
2.6 -> 0.9, brazier 3.0 -> 1.2, mouth lamp 2.4 -> 1.5, tier fill 0.7 -> 0.4.

Mine loop re-checked after the tuning: `Seam_timber_4` 8.5 studs, 4 hits, cores 0 -> 1,
toast "Found a Tier 2 core (IV)".

Frames: captures/pass37 (mouth-outside, mouth-inside, tier1, tier2, tier3, seam, tier2-dim,
tier3-dim). Not done: Snipe HUD, palette pass, animation.

## Pass 38 - floor audit (5x5 rays per tier) and honest tier frames

```
timber  floor -34              dark  floor -76                vault  floor -118
z= 905.0 #####                 z=1005.0 #####                 z=1105.0 #####
z= 917.5 #####                 z=1017.5 X####                 z=1122.5 #####
z= 930.0 #####                 z=1030.0 #####                 z=1140.0 #####
z= 942.5 #####                 z=1042.5 #####                 z=1157.5 #####
z= 955.0 #####                 z=1055.0 #####                 z=1175.0 #####
```

The single X at (4352.0, 1017.5) is not a hole: the first hit there is `Shard4` at y -72.3,
`CanCollide = false`, a decorative seam shard 3.7 studs over the floor. Tier 1 and tier 3 are solid
at every sample. So the tier 1 fall in pass 37 was NOT a missing slab: the character drifted to
x 4374.4, past the 18-wide floor (x 4351-4369), and dropped into the open tier 1 to tier 2 stair
shaft at z 960-1000, which has no railing.

Pivot results this pass: t1-wide (4356.6,-31.0,934.6) holds; t1-seam (4367.6,-29.7,957.3) slid to the
chamber end; t2-wide (4365.5,-73.0,1062.1) is 2 studs past z1=1060; t2-seam (4365.4,-70.8,1061.5)
stands 2 studs high on a seam shard.

Frames: captures/pass38/t1-wide, t1-seam, t2-wide, t2-seam.
Not done: the Snipe-For-Animals HUD, palette pass, animation.

## Pass 39 - shaft railings, and why the tier 1 and 2 frames still fail

Railings: every tier that hands off to the next now has two rails (y +1.8 and +3.4) and a post every
4 studs at z = tier.z1 + 2.4, with a gap only at the 12-wide stair doorway. 17 `Shaft` parts live.

Rail test (server, real Humanoid MoveTo, 6 s):
`start=(4368.1, -30.7, 959.1) end=(4368.1, -30.8, 959.1)` - walked toward z 1010 and did not move at
all, so the railing stops the walk into the shaft.

Frames with the "longest clear ray" camera (head + 5 up + dir * (clear - 1)):

```
t1-wide   pos=(4368.2,-30.9, 959.1) dir +x clear=0.5   <- camera 0.5 studs to a wall
t1-seam   pos=(4357.3,-30.9, 933.0) dir +x clear=2.6
t2-wide   pos=(4359.1,-73.1,1042.7) dir +x clear=0.5
t3-wide   pos=(4360.0,-114.4,1146.0) dir -z clear=17.0  <- good
t3-arena  pos=(4360.0,-114.4,1156.0) dir -z clear=17.0  <- good
```

Root cause of the bad frames: after `PivotTo(4360, ...)` the character keeps ending up at x 4368-4369,
the very edge of the 18-wide tier 1 floor (x 4351-4369), so all four horizontal rays hit inside 0.5
studs and the camera has nowhere to stand. Tier 3 is 36 wide and takes the pictures cleanly.

Mine loop re-checked: `Seam_timber_4` 8.5 studs, 4 hits, cores 0 -> 1, toast "Found a Tier 2 core
(IV)".

Not done: the Snipe-For-Animals HUD, palette pass, animation. Tier 1 and 2 frames still unusable.

## Pass 40 - Snipe-For-Animals HUD written, pictures blocked by the bridge

`src/client/VillageSnipeHud.luau` (250 lines) builds, in one ScreenGui named `SnipeHud`:

1. top bar `NEXT: <ZONE> 0/N` (zone from the player's y: > -55 timber, > -97 dark, else vault) with
   a `PICK I` chip on the right, 3 px black strokes;
2. bottom row of six buttons BAG / GEMS / PARTY / MAP / SHOP / SET, UIScale tween 1.06 on hover,
   0.94 on press, 0.12 s Quad tween, and a click sound on Activated;
3. spot mode: `BREAK THE SEAM!` when the nearest real seam is within 12 studs, a rarity tag over each
   real seam within 26 studs (`COMMON` timber, `RARE` dark, `LEGENDARY` vault) projected with
   `WorldToViewportPoint`, and `TOO FAR` when the nearest seam is over 12 but under 26;
4. a thumb-sized tab strip (six 50x44 tabs) that replaces the row when the viewport is under 640 wide.

It loaded in Play and returned `SnipeHud built`. Then the MCP bridge went offline:
`HTTP 530 ... error code: 1033` on three retries, so no frame was captured and the seam retest could
not run. No pictures this pass.

## Pass 123 — Blender pipeline upgrade (cookbook, material library, rebuilt assets)

Everything below runs headless through `bash scripts/blender/run_blender.sh` with the lavapipe
Vulkan ICD exported (see AGENTS.md). Nothing here has been uploaded or published.

### 1. Cookbook — `scripts/blender/cookbook/`

22 importable pages, `01_bmesh_loops` … `22_roblox_export`, each with `fast()`, `slow()`, `demo()`
and a docstring that says what it is for, the fast route, the slow route to avoid, and a timing
measured on a 10,804-triangle mesh. `run_all.py` runs every page, stamps the seconds back into the
docstrings and writes `docs/blender-cookbook.md` + `.json`. Full run: **11 s**, no failures.
Honest exceptions, written into the pages: `20_vertex_colours` and `22_roblox_export` are *faster*
on the shortcut route (POINT-domain colour, whole-scene export) — those shortcuts break Roblox
vertex colours and the normal map, so the fast route is the correct one, not the quickest one.

### 2. Material library — `scripts/blender/materials.py`

Eight looks (forged iron, dark oak, leather, gilt brass, salted rope, cave rock, gem crystal,
cloth) built from noise, voronoi, wave and a gradient, with pointiness edge wear and AO grime.
Base colour bakes through an **Emission** shader (a metallic Principled bakes black under DIFFUSE
COLOR); roughness and normal bake with Cycles at 1024, 2048 for the hero pickaxe. Output:
`assets/original/materials/<look>/{base,rough,normal,swatch}.png` (14 MB total) and the same maps
packed into each GLB. Library bake: **278 s** for all eight.

### 3. Rebuilt assets (v2), with the old models kept under `v1/`

| asset | tris | budget | LOD50 / LOD25 | build now | build before (v1) | GLB |
|---|---|---|---|---|---|---|
| starter pickaxe | 5,192 | 8,000 | 2,596 / 1,298 | 0.10 s | 69 s (all five) | 3.58 MB |
| steel pickaxe | 8,000 | 8,000 | 4,000 / 2,000 | 0.20 s | — | 3.81 MB |
| titanium pickaxe | 8,000 | 8,000 | 4,000 / 2,000 | 0.19 s | — | 3.84 MB |
| obsidian pickaxe | 7,998 | 8,000 | 3,999 / 1,999 | 0.18 s | — | 3.97 MB |
| void pickaxe (hero, 2048 maps) | 8,000 | 8,000 | 4,000 / 2,000 | 0.21 s | — | 3.98 MB |
| tideferry-v2 | 4,136 | 20,000 | 2,068 / 1,033 | 42 s | 23 s | 1.31 MB |
| volcanic forge-v2 | 3,452 | 30,000 | 1,726 / 863 | 49 s | 90 s | 0.96 MB |

The pickaxes are rebuilt in place (the old ones are in `pickaxes/v1/`). The tideferry and the
forge are written as **`tideferry-v2`** and **`structure_volcanicforge-v2`** next to the uploaded
`tideferry.glb` / `structure_volcanicforge.glb`: those two byte streams are the ones already in
Roblox, and the v57/v59 contract tests (13 primitives, 892 tris, 83-asset manifest hash) pin them.
Replacing them in place would have broken the shipped asset contract. Nothing is published; the
v2 files wait for an upload pass.

The three heaviest tiers came in at 14,000 tris on the first build; the budget gate printed
"OVER by 6,032" and the builder decimates to the stated budget before export, so every pickaxe now
lands at or under 8,000. The tideferry and the forge were under budget first time.
Forge footprint is **33.8 × 31.3 × 41.5 m** against the 46 × 34 × 40 m target: the caldera is
narrower than planned.

### 4. What the close-ups prove — and what they do not

Proven: the pickaxe reads as a pickaxe at 10 m (curved pick arm, short adze, 1.15 m tall, origin on
the ground); the leather wrap and its raised bands survive at arm's length; the forged-iron maps
show hammered wear and edge brightening instead of the flat grey the first bake produced; the
dark oak grain and the tideferry planking read under the same light as every other asset.

**Still wrong, and the next three fixes in order:**
1. The pickaxe cheek plates and the spine ridge render as detached black slabs instead of forgings
   sunk into the head — they need to sit on the arm's surface, not near it.
2. The tideferry sail is a clipped plane and one rope leaves the mast in mid-air; both need a
   second pass with the yard and the shroud attachments.
3. The forge is still too dark to read, and the caldera rim is a smooth dome rather than a built
   stone lip.

### 5. Gates

`scripts/test/test_blender_pipeline.py` (9 tests, stdlib only, no bpy) checks that every technique
in the brief has a page, that each page carries the four docstring sections and a measured timing,
that the generated doc lists every page, that the library has the eight looks with all their
channels, that edge wear, grime and the gradient are in the graph, that the bake writes three maps,
and that `docs/blender-standard.md` still states budget, blockout, edge loops, UV, bake, LOD and
origin rules. `finish_asset(..., budget=N)` prints `OVER by N` in the build log, and the standard
is `docs/blender-standard.md`.
