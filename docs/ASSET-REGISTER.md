# ASSET-REGISTER - look in Roblox before we build it

The owner's rule, 12 Dec 2026 (`asset-first` in `docs/STANDING-RULES.md`): look in Roblox for a
thing before we make it ourselves.

Every row was checked against Roblox's own toolbox API on **2026-12-12** (`toolbox-service/v1/items/details`),
not from memory: the id, the free/paid state, the triangle count, the script count and the votes in
the table below are what the API returned that day. Two candidates per row, and a paid one is named
and rejected rather than dropped quietly.

**What "free" means here.** A Creator Store asset is free to use in a Roblox experience, but it is
not an open licence like MIT: it stays Roblox's or the creator's, and it comes with no source
rights. The store's terms cover use in a game. No account is needed to take a free asset into
Studio; a paid asset needs Robux, so every paid one is rejected.

## The register

| what we need | a usable Roblox asset exists? | id or link | licence / free or paid | good enough? |
|---|---|---|---|---|
| **Pickaxe model that reads as a pickaxe at 15 studs** | yes | `1041794747` Azure Mines Pickaxe, 676 tris, 81% of 90<br>`168349609` pickaxe mesh, 676 tris, 76% of 30 | both free | Take `1041794747`: 676 tris and a clear head at 15 studs. It ships 3 scripts and a Tool, so import the mesh only. Paid and rejected: `118003513749243` Low Poly Ore and Pickaxe Mining Pack |
| **R15 walk, run and idle** | yes | `15289775655` [R15] ANIMATION PACK, 92% of 90, made 2023-11-07<br>`84390426544267` [BEST] Idle, run, walk, 95% of 300, updated 2026-07-31 | both free | Both good. `84390426544267` is the newer and better voted, but it holds idle, run and walk only. `15289775655` is the whole set, so take it as the base and `84390426544267`'s idle if it reads better in Play |
| **R15 jump and fall** | yes | Roblox's own default set: `507766666` R15IdleLookAround and its siblings (walk, run, jump, fall, climb, swim) | free, Roblox-owned, built into every R15 rig | Yes, and no download at all. These are the ids the default `Animate` script already runs. Do not buy or build a jump |
| **The swing (pickaxe)** | yes | `110065380612766` Pickaxe SwingAnim, 9 animations, 1 script, 1,742 tris<br>`14052273882` Pickaxe Animation, 27 animations, 3 scripts, 4,950 tris | both free | `110065380612766` first: 9 clips and one script is a swing we can match to our contact frame. `14052273882` is a full mining system and heavier than we need |
| **NPC idles** | yes | `84390426544267` idle v3<br>`15289775655` pack idle | both free | Yes. We already run the stock R15 idle (`507766666`); an NPC that needs a second idle takes the one from `84390426544267` |
| **Beetle body** | **no** | none found free on 12 Dec 2026 | - | Nothing free that reads as a beetle. The ore and pickaxe packs that hold insects are paid. Keep our 11-part shell for now, or look again next pass |
| **Moth body** | yes, with work | `8507400440` Deathmoth, 5,872 tris, 10 scripts, 100% of 10 | free | Usable body, but strip the 10 scripts and 11 animations, and 5,872 tris is heavy for a small creature. Take the mesh only |
| **Crab body** | yes | `433089859` Crab, a single MeshPart<br>`2538136132` Crab Morph, 2,428 tris, 1 script | both free | `433089859` is the one: a mesh with no scripts. `2538136132` is a morph game, not a creature |
| **Bat body** | yes, old | `25226106` Bat, free, made 2010 | free | One free model and it is 16 years old, so it will read at 15 studs or not at all. Try it in Play before we model a bat |
| **Lantern** | yes | `10121519149` Lantern, 4,682 tris, 3 mesh parts, 100%<br>`99363142942040` Lunar New Year Props Pack, 121,974 tris, 168 mesh parts | both free | `10121519149` is good: a lantern with a glass part. Its description credits Verdun, so keep the credit in the asset ledger. The pack is far too heavy for one lantern |
| **Crate** | yes | `182451181` Wooden Crate, 228 tris, 84% of 5,000<br>`2817807545` Crate, 168 tris | both free | Yes. `182451181` aligns to a 1-stud grid and is the better shape; `2817807545` is the cheaper fallback |
| **Barrel** | yes | `204351788` Wooden Barrel, 2,444 tris, 90% of 200<br>`72859121630110` Barrels, 1,152 tris, 100% | both free | Yes. `72859121630110` is half the triangles and reads fine at 15 studs; `204351788` is the detailed one |
| **Cart** | yes, mesh only | `115345175711738` Minecart pack, 11,485 tris, 26 scripts, free | free | The cart inside is usable; 26 scripts are not. Import the model, delete every script, and check the tri count of the cart alone before it goes in |
| **Fence** | yes | `10417366007` Fence Model, 480 tris<br>`16528184461` Wooden Fence, 7,552 tris, 95% of 20 | both free | `10417366007` for a run of fence, `16528184461` for one hero piece. Do not use the 7.5k one ten times |
| **Rope** | **no** | `9871449241` ropebridge, 36 tris | free | 36 triangles is a stick, not a rope. Nothing else free turned up. Build our own rope, or take the bridge and reshape it |
| **Tools: shovel, axe, sword** | yes | `11452200308` Tools Pack, 714 tris, 100%, sword + axe + pickaxe + shovel<br>`168349609` pickaxe mesh | both free | Yes. Four tools in 714 triangles is the cheapest win on this page |
| **Ground and rock materials** | yes, and free with no asset at all | Roblox's built-in materials `Slate`, `Rock`, `Limestone`, `Ground`, `Cobblestone`<br>`2128776869` Low Poly Rock Pack, 750 tris, 96% of 20 | built-in, free; pack free | Use the built-in material first: it costs nothing, no id, no download. The rock pack is for shapes, not textures |
| **Stone and ore textures** | yes | `9387765475` Stone floor, 12 tris, 89% of 400<br>`51219828` Stone decal, free | both free | Both usable; the built-in `Slate`/`Rock` material already gives us the look, so these are for a face that needs a picture |

**Rows with a usable free asset: 15 of 17.** The two without are the beetle body and a rope.

## Taken from outside Roblox: the pickaxe file

The owner sent this one on **2026-12-13**, with the licence and the numbers, so it is recorded here
before anyone places it. It is not a Roblox store asset and it does not change the 17 rows above:
the rule is still Roblox first, and this file is taken because the owner named it and because the
store pickaxe ships as a `Tool` with three scripts instead of a mesh with a clean clip.

| asset | source | licence | the numbers | placed |
|---|---|---|---|---|
| Pickaxe, stylised: curved steel head, honey wood handle, leather grip, gold ring | [grab3d.com/models/tools/pickaxe](https://grab3d.com/models/tools/pickaxe), part of the Cozy Adventure Kit | **CC0 1.0**, public domain, no attribution, no account; stated on the model page and on [grab3d.com/license](https://grab3d.com/license) | **5,640 triangles**, 2K textures, **526,068 bytes GLB**, sha256 `4d4934af2674233f166d2ebbbdd43626e9677f2da9ba426a3e551fd51282b3ff`; other formats FBX 987 KB, BLEND 464 KB, USDZ 895 KB, OBJ 531 KB; direct file [pickaxe.glb](https://grab3d.com/dl/pickaxe/pickaxe.glb) | **BUFFY**, build pass 142, `b5cb28b` |

**Its asset id.** Model **90558398660798** (Approved, upload record in
`projects/hidden-gems/assets/cc0/grab3d/pickaxe/upload.json`), and the MeshPart inside it
**135832411190704**, which is `ReplicatedStorage.ToolMeshes.starter` in the place. The file is
`projects/hidden-gems/assets/cc0/grab3d/pickaxe/pickaxe.glb`, with the full sha256 in that folder's
`README.md`.

**Recorded first, then placed.** It went into this page at `b7dc2eb` and into the place at
`b5cb28b`, in that order, which is the owner's rule: no asset is placed that is not in the register
first.

**What Play proved.** The MeshPart measured 0.857 x 0.074 x 0.578 m loaded and was scaled x3.85 to
**3.300 x 0.285 x 2.225 studs**, so the head spans 2.225 studs. The grip is a `Motor6D` with C1
**-1.265, 0, 0**, the handle upright in the fist (handle X dot world up 0.999), and hand-to-head is
**2.915 studs at rest and 2.915 at contact**, so the joint holds the tool through the swing. Its
save answered `NotNeeded`, so it adds no place version of its own. 5,640 triangles is under the
8,000 budget in `docs/ASSET-COOKBOOK.md`.

**What to keep.** The licence line, the sha256, the asset id and the triangle count stay with every
copy. A copy without them is an asset nobody can clear later.

## Two candidates for two rows that need a second look

- **Beetle.** No free beetle was found with a real search, so the row stays open. Next pass searches
  `beetle`, `stag beetle` and `insect` in the toolbox and records what it finds, paid or not.
- **Rope.** `9871449241` is 36 triangles. A rope coil or a rope railing may exist under other words;
  the row says no for now and the build side keeps its own rope.

## What we already own that is better than the store

The pickaxe tiers in `projects/hidden-gems/assets/` are ours, measured down to the triangle, and
already in `ASSET-IDS.md`. The store pickaxes are for the mine props and for a quick look test, not
for the player's own five tiers. The same goes for the four creature shells and the eleven props we
placed in W02 and W03: the register is there to stop us building a crate, a barrel or a walk cycle
that already exists.

## How to use this file

1. Before you model or animate anything, find its row here. A file from outside Roblox is taken only
   with its licence, its triangle count and its source in this page, and only when the owner names it
   or the register has no free Roblox asset.
2. If a free candidate exists, take it, note the id, and add a "taken" line with the date and who
   took it. Do not tidy the row away.
3. If the row says no, say what you searched and on what date, then build.
4. A paid asset is never taken. Say it was paid and move on.
