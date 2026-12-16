# The contract for `Mining` and `Nodes`

Written 2026-12-12 from the call sites in `projects/hidden-gems-beta/src`, and from the copies of both
modules that came out of the place in `projects/hidden-gems-beta/extracted/village/scripts/`
(`34_ReplicatedStorage__Shared__Mining.luau`, `36_ServerScriptService__BetaServer__Nodes.luau`).

**Status: neither module is in `src`, and both are required at load time.** `luau-lsp` with the
sourcemap reports 27 `Unknown require` findings, and all of them are these two names. A require at the
top of a file runs when the module loads, so `MiningService` cannot load today, and every file that
requires `MiningService` fails with it.

Do not write these modules from scratch. The recovered copies are the real code; the job is to put
them back in `src` in the shape below.

## 1. What each call site needs

### `Mining` - required in four places

| Call site | Binds it as | Uses | Shape it needs |
| --- | --- | --- | --- |
| `server/MiningService.luau:5` | `Mining` | `makeCore` | one call, on the break path |
| `server/SeamRush.luau:221` | `Mining` (local, inside `pcall`) | `makeCore` | one call, when a heavy core is banked |
| `server/PhysicalMining.luau:209` | `SharedMining` (local, inside `pcall`) | `makeCore` | one call, with a fallback table if it fails |
| `client/VillageReveal.luau:11` | `Mining` | `oddsOneIn` | one call, every time the reveal card shows |

Quoted lines:

```lua
-- MiningService.luau:5 and :99
local Mining = require(Shared.Mining)
local core = Mining.makeCore(kind, coin(), coin())
```

```lua
-- SeamRush.luau:221-223 and :226
local Mining = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Mining"))
local kind = if tierId == "vault" then "tier2" elseif tierId == "dark" then "seam" else "tier1"
local core = Mining.makeCore(kind, math.random(), math.random())
...
Save.toast(player, "Banked a " .. core.label)
```

```lua
-- PhysicalMining.luau:209-213
local SharedMining = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Mining"))
row = SharedMining.makeCore(kind, math.random(), math.random())
...
row = { tier = if kind == "tier2" then 2 else 1, gradeName = "I", fromKind = kind, label = tier .. " core" }
```

```lua
-- VillageReveal.luau:180 and :186
local oneIn = Mining.oddsOneIn(tier)
odds.Text = string.format("1 in %.1f cores", oneIn)
```

The two call sites disagree on the argument, not the name: `MiningService` passes `coin()`, which is
`math.random()`, so all four agree. `kind` is one of `tutorial`, `tier1`, `tier2`, `seam` -
`MiningService` reads it from the node's own `Kind` attribute, `SeamRush` maps it from the tier id,
and `PhysicalMining` maps it through `TIER_KIND`.

### `Nodes` - required in one place

| Call site | Binds it as | Uses | Shape it needs |
| --- | --- | --- | --- |
| `server/MiningService.luau:7` | `Nodes` | `build` | a count, used only in a print |

```lua
-- MiningService.luau:7 and :161-163
local Nodes = require(script.Parent.Nodes)
...
function MiningService.start()
	local count = Nodes.build()
	holder = workspace:FindFirstChild('BETA_Nodes')
```

Only the first return value is read. `Nodes.build()` must finish before `workspace.BETA_Nodes` is
looked up on the next line, so it cannot yield.

## 2. The contract

### `Mining` - `ReplicatedStorage/Shared/Mining`, ModuleScript, `--!strict`, no Roblox globals

Pure Luau: no `Instance`, no `workspace`, no yielding, no Roblox API. It does load its Config with
`script.Parent.Config`, so the standalone `luau` binary cannot require it as it stands; the test for
it builds a harness with a stub Config and the same file with only that one require path rewritten
(`scripts/test/test_module_contract.py`).

| Export | Parameters | Returns |
| --- | --- | --- |
| `makeCore` | `kind: string, rTier: number, rGrade: number` | a Core table |
| `oddsOneIn` | `tier: number` | number, the "1 in N" figure; `math.huge` if the tier weight is 0 |
| `rollTier` | `roll: number` in `[0, 1)` | tier number, 1 to 5 |
| `rollGrade` | `roll: number` in `[0, 1)` | grade number, 1 to 5 |
| `gradeName` | `grade: number` | `'I'` to `'V'` |
| `coreRoll` | `roll: number` in `[0, 1)` | boolean, `roll < Config.coreChance` |
| `nodeKind` | `kind: string` | the `Config.nodes[kind]` table; asserts on an unknown kind |

**Later addition (2026-12-15, PASS 301):** `src/shared/Mining.luau` keeps the recovered module unchanged and adds
`Mining.FRAGMENTS` (`I = 1, II = 2, III = 2, IV = 2, V = 2`) and `Mining.fragments(gradeName)`. The byte-for-byte
test allows this one documented block and checks the rest matches the recovered file exactly.

`rollTier`, `rollGrade`, `gradeName`, `coreRoll` and `nodeKind` have **no caller in `src` today**.
They are part of the recovered module and are safe to keep, but a module that only restores
`makeCore` and `oddsOneIn` would satisfy every call site in the repo.

The Core table, as the recovered module returns it and as every consumer reads it:

```lua
{
	tier = 1,               -- number, 1 to 5, indexed into Config.economy.shardPerCut
	grade = 1,              -- number, 1 to 5
	gradeName = 'I',        -- string, one of Config.gradeNames
	label = 'Tier 1 core (I)',
	fromKind = 'tier1',     -- the kind string it was built from
}
```

Weights come from `Config.tierWeights = { 50, 27, 14, 7, 2 }`, `Config.gradeWeights = { 40, 30, 18, 9, 3 }`,
`Config.gradeNames = { 'I', 'II', 'III', 'IV', 'V' }` and `Config.coreChance = 1 / 3`. No number is
written inside the module.

`Mining` must not:

- create, move or destroy a part, or touch `workspace` at all;
- yield, or call `task.wait`, `Save`, a DataStore or a remote;
- read a node attribute - the grade comes from the node's own `Grade` attribute at the caller, and
  `kind` is passed in as an argument;
- pay anything. Shards and Glimmer are the wallet's job (`Wallet.add`), and the drop contract is
  `ORE-DROPS.md`: 3 hits land a break, a core in 1 seam in 3, CUT takes 2 s, the core is saved in the
  same moment it is cut. `Mining` only rolls the numbers those steps use.

### `Nodes` - `ServerScriptService/Server/Nodes`, ModuleScript

`Nodes.build()` returns `(#holder:GetChildren(), #candidates)`: the node count first, the number of
raycast candidate points second.

It builds the 12 nodes of `Config.nodeLayout` - 1 tutorial, 6 tier1, 2 tier2, 3 seam - from
`Config.nodeArea` (min 3935, -143, 296; max 4255, -77, 635) by a down-ray with a 26-stud spacing, on a
fixed seed (`Random.new(20261210)`), so every server gets the same layout.

Each node it makes carries a `ProximityPrompt` and these attributes, which `MiningService` reads:
`Kind`, `Hits`, `Regrow`, `Pick`, `Spent`, `Linked`. `MiningService` also writes `Spent`.

**Where the node list comes from at run time is the open problem.** Two builders want
`workspace.BETA_Nodes`:

- `Nodes.build()` destroys any existing `BETA_Nodes` folder and refills it with its 12 ledge nodes.
- `VillageCavern.luau:717` reads the folder and, if it exists, parents every tier seam into it:
  `local nodes = workspace:FindFirstChild("BETA_Nodes")` ... `seamModel.Parent = nodes`.

Those 52 seams under `BETA_Nodes`, each carrying `SeamTier` and `Hits`, are the nodes the place has
today (p128). Nothing in `src` creates the folder, so it exists only because an earlier build saved
it, and `VillageCavern` fills it. A restored `Nodes.build()` that keeps its `:Destroy()` line would
delete all 52 on the first server start and replace them with 12 ledge nodes that the current mine
does not use.

The contract for `Nodes` therefore has to say one of these, and it is a design decision, not a
detail: `Nodes.build()` adopts an existing folder and adds only what is missing, or it is retired for
BETA and `VillageCavern` owns the folder. It must not destroy `BETA_Nodes`.

## 3. Where the callers disagree - the useful part

1. **`core.grade` is a number, and two callers treat it as a name.** `Claim.luau:321` does
   `local grade = tostring(core.grade or "I")` and compares it to `"I"` to `"V"`; `Shop.luau:47` does
   `grade = tostring(core.grade or "I")`. With the real module `core.grade` is `1` to `5`, so the
   comparison never matches. `CuttingHouse.luau:43` and `:114` use `core.gradeName`, which is the
   string. So `Claim` and `Shop` are wrong today, and the module is right.
2. **The fallback table in `PhysicalMining` has no `grade`.** `row = { tier, gradeName, fromKind, label }`
   is enough for its own pay path, but anything that reads `core.grade` would get `nil` on that path.
3. **`MiningService` reads `Hits` as a count, `ORE-DROPS.md` names a different interface.** The
   contract file says "The interface: one attribute, `DamageStage`, 0 to 3, on a node." Nothing in
   `src` writes or reads `DamageStage`; the code uses `Hits` and a per-player `hits` table. One of the
   two has to change, and it is not `Mining`'s job to decide.
4. **Two owners for `BETA_Nodes`**, as above: `Nodes.build()` rebuilds it, `VillageCavern` fills the
   one it finds.
5. **`MiningService.makeCore` call passes `coin()` twice.** `MiningService` passes `coin(), coin()`
   (both `math.random()`), `SeamRush` and `PhysicalMining` pass `math.random(), math.random()`. Same
   thing today, but the two rolls are independent and nothing stops a caller from passing the same
   number twice, which would tie tier to grade.

## 4. Which requires are dead

| Require | Verdict |
| --- | --- |
| `MiningService` -> `Mining` | **Live.** `Mining.makeCore` runs in `reward`, on the break path that `VillageCavern` and `PhysicalMining` drive through `MiningService._hit`. |
| `MiningService` -> `Nodes` | **Dead in effect.** The only use is `Nodes.build()` inside `MiningService.start()`, and nothing in `src` calls `start()` - not `VillageCavern`, not a Boot script (there is no `Boot.luau` in `src/server`). The require still runs at load, so it still blocks the module; deleting it loses no behaviour. |
| `SeamRush` -> `Mining` | **Live but silent.** `CoreReward` calls `makeCore` when a heavy core is banked (`:277`), inside a `pcall`, so today it fails and pays nothing, with no error. |
| `PhysicalMining` -> `Mining` | **Live and tolerated.** `makeCore` inside a `pcall` with a fallback row, so it already works without the module - but with the fallback shape, not the real one. |
| `VillageReveal` -> `Mining` | **Live and load-blocking.** `oddsOneIn` runs on every reveal card; a missing module breaks the whole client reveal script. |

Nothing else in `src` implements `makeCore` or `oddsOneIn`. `Claim`, `CuttingHouse` and `Shop` do not
need `Mining` at all: they read core tables through `MiningService.cores`, `takeCores` and `addCores`,
so the only thing they depend on is the Core shape above.
