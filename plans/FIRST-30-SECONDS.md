# FIRST 30 SECONDS - starter rock at spawn

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.
Numbers source: `docs/ECONOMY-FINDING.md`.
**Verdict: step 1 pays 250 Shards + 20 Glimmer, and the rock pays 5 Shards.** That matches the repo code and the v646 save note; the starter rock keeps 1 guaranteed grade-I core because `guaranteedCore = true` is honoured by the core fix (normal seams drop 1 core in 3 at `coreChance = 1/3`). Cutting the tier-rolled core adds 12 to 220 Shards (32.82 average). See `plans/FIRST-30S.md` for the current pass.

Spec for job 1 of `plans/NEXT-THREE.md`. No game code here; the build chat edits `src` and the place.

## 1. What the player does

- Spawns at `(4000, 3.5, 812)` (`Guidance.SPAWN` is `(4000, 0, 812)`), sees `StarterRock` 6 studs away at `(4006, 2, 812)`, glowing, with step 1's ring, column and board on it.
- Swings the pickaxe 3 times (0.4 s hit interval, `Hits = 3`); it breaks on hit 3.
- Gets **1 core** (grade I, `GradeName = "I"`), **255 Shards** (5 from the rock plus 250 from step 1, `W_Shards 0 -> 255`) and **20 Glimmer**; step 1 ticks to 1 of 1 and moves to step 2, all in under 10 s.
- Step 1 words (short, phone-sized; replace `Guidance.luau:19-20`): Title `BREAK THE GLOWING ROCK`; Line `It glows by the spawn. Swing 3 times.`; Progress `0 of 1`; Reward `+250 Shards`; Where `THE GLOWING ROCK`. (Title is 22 chars, one longer than the old 21; line is 37 chars, shorter than the old 50.)

## 2. What already exists

Step list in `projects/hidden-gems-beta/src/server/Guidance.luau:16-67`:

| # | Lines | Key | Title | Goal | Reward | Beam / spot |
|---|---|---|---|---|---|---|
| 1 | 17-26 | `first_seam` | `BREAK YOUR FIRST SEAM` | 1 | 10 | `mine` / `seam` |
| 2 | 27-36 | `five_seams` | `BREAK FIVE SEAMS` | 5 | 15 | `mine` / `seam` |
| 3 | 37-46 | `dark_tier` | `GO DOWN TO DARK BASALT` | 1 | 20 | `mine` / `dark` |
| 4 | 47-56 | `fifty_Shards` | `EARN 50 SHARDS` | 50 | 25 | `well` / `well` |
| 5 | 57-66 | `first_girl` | `PULL YOUR FIRST GIRL` | 1 | 30 | `well` / `well` |

After step 5: daily timers at `Guidance.luau:70-74` (15 / 20 / 30 min). The chain starts auto-accepted at step 1 (`Guidance.luau:112-120`), ticks every 0.5 s (`515-542`), pays in `award` (`269-281`) via `DeepWell.addDust` (`DeepWell.luau:122-149`). `GuidanceHud.luau:333-379` already reads `Q_Title`, `Q_Line`, `Q_Prog`, `Q_Reward`, `Q_Where`, `Q_Beam`, `Q_Target`; no edit needed.

**Where step 1 sends the player today.** `spot = "seam"` (`Guidance.luau:25`) -> `spotFor` (`161-168`) -> `seamSpot` (`138-159`): nearest model in `workspace.BETA_Nodes` with `Cavern` true, not `Spent` or `Pocket`, `SeamTier ~= "vault"`; fallback `SPAWN + (0, 0, 4)` (`158`). It points into the parked mine's nearest seam with beam `mine` (`221`), not at the spawn deck.

**Tutorial and mining code today.**
- `Config.luau:22`: `tutorial = { hits = 3, regrow = 5, guaranteedCore = true, pick = 1 }`. `Config.luau:149`: mine `nodeArea` `(3935, -143, 296)` to `(4255, -77, 635)`; `150-155` `nodeLayout`; `157-162` `nodeColors.tutorial = Color3.fromRGB(150, 240, 200)`; `175` `shardsPerTier.tutorial = 5`.
- `PhysicalMining.luau:609-615`: `isSeam` accepts a model that is not `Spent` and has `Cavern == true` or string `Grade`. `619-657`: nearest aimed seam within reach. `666-833`: swing, `Hits` from attribute; break block `780-815` pays `DUST_BY_TIER[SeamTier]` then calls `Guidance.seamBroke(player, tier)`. `554-579` `popCore` reads `Grade` and forces the core grade. `316-326` chips parts `Shard1..Shard6`.
- `Nodes.luau:19-33` only adopts `workspace.BETA_Nodes`, never builds a node. `MiningService.luau:161-175` wires a `ProximityPrompt` on every child; do not put one on the starter rock.

**Changes in repo code (build chat edits `src`).**
- `Config.luau:22`: set `regrow = 300` (was 5; stops a fast core farm); keep `hits = 3`, `guaranteedCore = true`, `pick = 1`. `:160`: `nodeColors.tutorial = Color3.fromRGB(160, 170, 185)` (`#A0AAB9`, grade I). `:175`: `shardsPerTier.tutorial = 5` (5 Shards for the rock; step 1 pays 250 + 20).
- `PhysicalMining.luau:780-815`: in the break block, call `DeepWell.addDust` only when `amount > 0`, and always call `Guidance.seamBroke(player, tier)`. `shardsPerTier.tutorial = 5` pays the rock 5 Shards; step 1 adds 250 Shards and 20 Glimmer.
- `Guidance.luau:17-26`: set the words above, `beam = ""`, `where = "THE GLOWING ROCK"`, `spot = "starter"`; keep `key = "first_seam"`, `goal = 1`, `reward = 250`, `glimmer = 20`; `haveOf` (`171-182`) stays unchanged and `award` (`269-281`) pays the 250 Shards and 20 Glimmer from FIRST-REWARD.
- `Guidance.luau`: add `starterSpot()` near `SPAWN` line 76 (pivot of `workspace.BETA_Nodes.StarterRock`, fallback `Vector3.new(4006, 2, 812)`); add `if step.spot == "starter" then return starterSpot() end` in `spotFor` (`161-168`). `publish` (`208-236`) stays; `seamSpot` (`138-159`) is not changed.

**World placement (build chat, in the place, not repo).**
- Model `StarterRock` under `workspace.BETA_Nodes`, pivot `(4006, 2, 812)`: bottom on the deck at y 0, front facing spawn at `(4000, 3.5, 812)`. Six studs away, inside swing reach (13), in the first camera view; keep 3 studs clear of the street.
- Attributes: `Kind = "tutorial"`, `SeamTier = "tutorial"`, `Hits = 3`, `Pick = 1`, `Regrow = 300`, `Spent = false`, `Grade = "I"` (string), `GradeName = "I"`, `FaceTint` and `BreakTint` = `#A0AAB9`. No `Cavern`, no `Pocket`, no `Rush`, no `ProximityPrompt`: string `Grade` lets `PhysicalMining.isSeam` (`614`) cut it while `Guidance.seamSpot` (`146`) ignores it.

## 3. The starter rock

- Body: 4.2 x 4.0 x 3.8 studs, `Enum.Material.Slate`, `RGB(104, 108, 112)` (`#686C70`, Stone family `#1A2030` to `#CEC6B0` in `docs/MATERIALS.md`); four small `Shard1..Shard4` Slate wedges behind it (1.2-2.0 studs).
- Crystal: 1.2 x 2.0 x 1.2 studs, `Enum.Material.Neon`, `RGB(160, 170, 185)` (`#A0AAB9`, grade I), 0.15 stud proud on the spawn-facing face; the only Neon part and the only glow.
- Glow costs no light: no `PointLight`, `SurfaceLight`, `SpotLight` or other light instance; no new Lighting writer.
- Colours: no gold family (`#F0C060`, seam `#FFBE5A`, grade V `#F5AF6E`), no purple/violet family (`#BE96EB`, `#A0AFF0`, tier2 `RGB(176, 132, 242)` at `VillageCavern.luau:106`).
- Seam grade: `I` (number 1), `Grade = "I"`, `GradeName = "I"`; drops one grade I core. `GradeTag` BillboardGui on the crystal: 54 x 54, text `I`, `MaxDistance = 45`, tint `#A0AAB9` toward white 0.55, same as `VillageCavern.luau:325-344`.
- Position: pivot `(4006, 2, 812)`, 6 studs `+X` from spawn `(4000, 0, 812)`; 2.1-stud radius; deck y 0; outside the mine `nodeArea` box.

## 4. What it must not touch

- Locked movement: no edit to `MovePose`, `MovePoseRunner` or `Locomotion`; leave `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled`, the walk clip id, speeds 18/26 and the camera as they are.
- Cards and chibis: no edit to `GirlCards`, `DeepWell` pulls, card art (`CardArt.luau`, `CardArtIds`) or chibis.
- HUD: no edit to `GuidanceHud.luau`, `WalletHud.luau`, `HudButtons.luau`, `HudLayout.luau`, `HudClient.luau` or `BagClient.luau`; the existing `Q_*` attributes carry the new words and marker.
- Mine: parked. No seam geometry, riser, rock skirt, cave light, `LightZone_*` or deep-hall edits; `Config.nodeArea` stays.
- Seam finder: `Guidance.seamSpot` (`138-159`), `PhysicalMining.seamFolders` (`595-607`) and `isSeam` (`609-615`) keep their rules. The starter rock has no `Cavern` attribute, so `seamSpot` never picks it; steps 2-5 keep their targets.
- No new colours, materials or lighting outside the look bible; no gold, no purple.

## 5. Proof

One portrait phone frame at about 15 s after join (under 30 s), brand-new account: camera sees the glowing `StarterRock`, step 1 panel shows `BREAK THE GLOWING ROCK`, `It glows by the spawn. Swing 3 times.`, `0 of 1`, `+250 Shards`, with the marker on the rock. Print and check: `hits=3` (three `[Mining] ... swing 1/3, 2/3, 3/3 ... tier=tutorial` lines), `core=1 GradeName=I`, `W_Shards 0 -> 255`, `W_Glimmer 0 -> 20`, `join_to_break_s < 10`, `Q_Step=2` after the break. No second core, no second Shard payment.
