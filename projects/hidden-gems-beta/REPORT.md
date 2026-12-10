# Hidden Gems BETA — what is there, what is missing, and the merge plan

## Step 1 — which place the bridge is on

```
game.PlaceId = 103313615111046
game.Name    = hiddengems_m0
Workspace: StaticMap (39 children, 84 descendants), Terrain (0), FallbackFloor,
           FallbackSpawn, Camera
```

**This is a Hidden Gems place, not the original Crown Isle-only place.** Its script tree is the
whole Hidden Gems codebase: 97 Lua containers — 27 in `ServerScriptService` (`Boot` 107 461 chars,
`Archipelago` 67 555, `CrownIsle` 43 303, `VolcanoIsle` 29 289, `WorldMap` 33 791, `VehicleBay`,
`Pickaxe`, `MuseSummon`, `Showcase`…), 43 in `ReplicatedStorage/Shared`, 27 in `StarterPlayer`.
So the merge is not "two different games": the BETA place already runs our repository's code, and
what it adds is a hand-placed hub map.

**Caveat, stated plainly:** the name `hiddengems_m0` and the tiny static map mean I cannot prove
from inside the session that this file is the one Master's friend called "HidDen Gems [BETA]". The
content says Hidden Gems. If it is the wrong file, stop me before step 2 work continues, because
everything captured here is from this session only.

## Step 2 — what was captured

`projects/hidden-gems-beta/extracted/datamodel.json` (1 632 934 chars, valid JSON) and a readable
`extracted/REPORT-world.md`.

* 82 BaseParts with name, path, position, rotation matrix, size, colour, material, transparency,
  anchored, canCollide, shape.
* 97 Lua containers with path, class, `Source` and `Enabled`.
* 1 SpawnLocation (`Workspace/FallbackSpawn`, 18×1×18), 0 ProximityPrompts, 0 Seats.
* Lighting: ClockTime 13.2, Brightness 2.4, FogEnd 1800, FogStart 0, FogColor 191 grey,
  GlobalShadows **false**, EnvironmentDiffuseScale 0, EnvironmentSpecularScale 0.
* **No Atmosphere**, Terrain with **0 children and no water**.
* 7 of the 82 parts are Roblox's own `CoreGui/ViewSelectorScreenGui` meshes, not world content.

One accuracy note: the bridge drops a few characters when a read boundary lands on them, so 6
characters of the 1 632 940-character payload did not survive the transfer. Every part and every
script is present and the JSON parses; a handful of sources may be missing a newline at a seam.

## What the BETA world already has

A single-room **mine hub**, all anchored, all static:

* a mine mouth: `MineOpening` 12×10, two `MinePillar`s 6×12×6 and a 20×3×6 `MineLintel`;
* **six crystal seams**, each a `Slate` base 5.2×1.1×5.2 with a 2.6×4.6×2.6 `Glass` core and two
  shards — a clean, readable seam shape we can reuse one for one;
* twelve `RimRock` blocks around the room, a 54-stud double rail with nine ties, three `Path`
  tiles, two neon `SpawnPylon`s;
* a `PickaxePad` (9×0.7 metal pad, neon ring, 3.2 neon marker);
* a 9-part `MicaPreview` figure holding a pickaxe — a muse statue, not a player rig;
* a 1×1 `TitleAnchor` for a floating title;
* a 260×2×260 `FallbackFloor` and one spawn.

## What it lacks against the master spec and the core loop

| Area | State in BETA | Gap |
| --- | --- | --- |
| World | 82 parts in one room; the archipelago is built at runtime by `Boot`, so at rest there is no world | the world is not in the file; it must be rebuilt from extracted data, then merge the runtime archipelago into it |
| Terrain | empty, no water | ocean, beach, abyss and sky need terrain or the archipelago's water plane carried over |
| Lighting | no Atmosphere, shadows off | dusk/night reads, fog banding, the reveal drama all depend on it |
| Interaction | 0 prompts, 0 seats | seams cannot be mined, nothing can be boarded, without prompts |
| First find | none wired: seams are decoration | 8–10 s walk to a starter seam, 4 hits, guaranteed NORMAL, card inside 30 s |
| Reveal | not in this map | gem-pop slow motion, five-rung ladder, portrait card, server-wide rare banner |
| Flex | `MicaPreview` only | showcase hall with pedestals, best gem on the backpack |
| Mutations | none | Molten / Frozen / Petrified / Sunbaked / Deepwater on the existing roll |
| Progression | pickaxe tiers in code | index with printed odds, rebirth "Deep Descent", bag size, auto-sell |
| Timers | none | vein surge every 5 minutes, lucky hour clock |
| Offline | `Persistence` exists | offline crew payout, capped at 8 hours |
| Mobile | HUD in `StarterPlayer` | auto-aim, one-thumb mining, 720p legibility |

## Merge plan, in order

1. **World data first.** Turn `extracted/datamodel.json` into a versioned builder (`MapKit`), so the
   BETA hub is source, not a file: seams, mine mouth, rails, pickaxe pad, pylons, Mica, floor.
   Build it under `HiddenGemsHub` and leave the runtime archipelago untouched beside it.
2. **Rails into the world.** Put the hub at the harbour so the pier, the skiff pad and the mine mouth
   are one walk, which also gives the boats a reason to exist (see `RESUME.md`).
3. **Mining loop.** Wire the six seams to the server roll with the 4-hit starter seam, biome mutation
   and a starter payout; keep rolls server-authoritative.
4. **Reveal and HUD.** Gem-pop camera at Legendary+, ladder timing, portrait card, the
   server-wide banner; all readable at 720p.
5. **Social and progression.** Showcase hall with three pedestals and a nameplate, best gem on the
   backpack, index with printed odds, rebirth, vein surge, lucky hour, offline crew, auto-aim.

Nothing in this pass was built, published or uploaded. Only the capture and this report.
