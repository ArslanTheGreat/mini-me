# Pass audit 107 — what is on `origin/main`

Read from `origin/main` only (`git log --oneline origin/main`, `git show origin/main:<path>`).
Two projects live in this repo: `projects/hidden-gems/` (the main game, built into
`build/Hidden Gems.rbxlx`) and `projects/hidden-gems-beta/` (the BETA place, source in `src/`).
Proof lines name the project they come from.

## 1. The 27 items

| # | Item | Pass | Commit | Proof (path:line — text) |
|---|---|---|---|---|
| 1 | Reveal ladder | 84 | ab1965f | `projects/hidden-gems-beta/src/shared/Roster.luau:20` — `Roster.tierMax = {` (Prism 120 … Rough 40, the bond ladder a reveal is earned on) |
| 2 | Arcade HUD | 66 | 8d02030 | `projects/hidden-gems/build/Hidden Gems.rbxlx:28457` — `<string name="Name">ArcadeHUD</string>` |
| 2b | …currency as images | — | — | **MISSING**: no `ImageLabel` anywhere on `origin/main`; the arcade rail draws every number as a `TextLabel` (`rbxlx:28457` block, `value: TextLabel`) |
| 3 | Shard veins | 46 | 8f9c0bb | `projects/hidden-gems-beta/src/server/PhysicalMining.luau:14` — `local STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }` |
| 4 | Pickaxe tiers | 46 | 8f9c0bb | `projects/hidden-gems-beta/src/server/PhysicalMining.luau:28` — `[1] = { gap = GAP[1], power = 0, trail = … }` (tiers 1–5 follow) |
| 5 | Ember Isle | 46 | 8f9c0bb | `projects/hidden-gems/build/Hidden Gems.rbxlx:1865` — `name = "Ember Isle",` |
| 6 | Harbour | 46 | 8f9c0bb | `projects/hidden-gems/build/Hidden Gems.rbxlx:7773` — `name = "Harbour Skiff",` |
| 7 | Cavern at 4360,0,872 | 34 | (pre-46 series) | `RESUME.md:253` — `Built now: mouth at (4360, 0, 872) facing the terrace, timber bridge 11 studs` |
| 8 | 52 seams | 34 | (pre-46 series) | `RESUME.md:112` — `Cavern live: 52 seams, tiers −34 / −76 /` |
| 9 | Full repaint sweep | 46 | 9c6e4df | `projects/hidden-gems-beta/src/server/BibleSweep.luau:20` — `BibleSweep.RANK = {` (rank table the sweep paints by) |
| 10 | Nine NPCs | 48 | efab779 | `projects/hidden-gems-beta/src/server/People.luau:3` — `One builder for every person in the build: the nine Wellmouth folk and the Deep Well girls.` |
| 11 | Quest chain | 50 | 416f200 | `projects/hidden-gems-beta/src/server/Guidance.luau:16` — `The opening chain: five steps, in this order, and no way to skip one.` |
| 12 | Seven creatures | 68 | 49d782f | `projects/hidden-gems-beta/src/client/CreatureIdle.luau:3` — `Pass 68: the seven real creatures breathe, turn a head or crest, and sway a tail, a wing or a leg.` |
| 13 | 43 girls placed | 61 | 051decc | `projects/hidden-gems-beta/src/shared/Roster.luau:71-158` — 43 rows counted in `ROWS`; `GirlCards.luau:3` — `Pass 61: forty three girls from one table.` |
| 14 | 102 trees on real floors | 104 | 201a11a | `projects/hidden-gems-beta/src/server/TreeDepth.luau:3` — `Pass 104: every tree is planted on real ground.` (line 8: `count stays 102`) |
| 15 | Great Tree climb | 62 | d0cae98 | `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau:187` — `[Route] great tree climb: %d parts, %d stops, hand rail at 3.6 studs` |
| 16 | Photo mode | 66 | 8d02030 | `projects/hidden-gems-beta/src/client/PhotoModeClient.luau:3` — `Pass 66: photo mode. P hides every billboard, find label, card UI, prompt and name tag` |
| 17 | NPC rigs | 68 | 49d782f | `projects/hidden-gems-beta/src/server/CastRigs.luau:3` — `Pass 68: real rigs for the nine townsfolk. Each gets a tool welded to a hand` |
| 18 | Light rigs | 63 | ae82952 | `projects/hidden-gems-beta/src/server/AreaLight.luau:3` — `Pass 63, part B: light and mood, area by area.` |
| 19 | HoleGrid | 82 | f2664ad | `projects/hidden-gems-beta/src/server/HoleGrid.luau:3` — `Pass 82: cast straight down on a 4 stud grid over every tier and fill the holes with slate.` |
| 20 | HUD proven at 1920/480/320 | 83 | 0a8f2b0 | `projects/hidden-gems-beta/RESUME.md:764` — `HUD numbers at 1920/480/320: row bottom 208, panel top 214, clear at all three.` |
| 21 | Hoverboard for Mundane_Lion | 85 | fab9417 | `projects/hidden-gems-beta/src/server/Hoverboard.luau:3` — `Pass 85: the owner's board. Gated on the real UserId, never a display name` |
| 22 | Mining save registry | 87 | 2245ba1 | `projects/hidden-gems-beta/src/server/Save.luau:10` — `the table now lives in a registry instance in` |
| 23 | Settings rows | 90 | 05fbd45 | `projects/hidden-gems-beta/src/client/QualityClient.luau:83` — `panel.Name = "HG_Settings"` |
| 24 | Pickaxe in hand | 91 | 258a77d | `projects/hidden-gems-beta/src/client/PickaxeClient.luau:3` — `Pass 91: a real pickaxe in the hand, in third person, at two tiers.` |
| 25 | FallSave | 92 | c6027b6 | `projects/hidden-gems-beta/src/server/FallSave.luau:3` — `Pass 92: a player who drops more than 40 studs below the ground he last stood on comes back` |
| 26 | Stray SpawnLocation disabled | 94 | 849b4cc | `projects/hidden-gems-beta/src/server/FallSave.luau:177` — `if d:IsA("SpawnLocation") and d.Position.Y < -60 and d.Enabled then` |
| 27 | `Chibi.luau` for all 43 | 105 | 4918b46 | `projects/hidden-gems-beta/src/shared/Chibi.luau:3` — `Pass 105: every chibi is built from her own row in Roster.` |

**Proven: 26 of 27. MISSING: 1 — "arcade HUD with currency as images".** The arcade HUD exists; the
currency is text, not images. Searched: `ImageLabel`, `rbxassetid` (only two hits, both animation ids),
`currency`, `icon` across all text files on `origin/main`.

## 2. Every pass from 45 to 106, newest first

Pass 45 has no commit with that label. The numbered series starts at 46; the work before it is the
`feat(beta):` series (`027cbf7`, `0dd8fd0`, `25748e8`, `6a06f6f`, `64d496a`, `c4be0ae`, `82a9a63`, `9c6e4df`).

| Pass | Hash | What it changed |
|---|---|---|
| 106 | ec1d623 | put the chibi face on the skull |
| 105 | 4918b46 | one chibi builder from the Roster |
| 104 | 201a11a | plant every tree on a real floor |
| 104 | cdca907 | plant every tree on a real floor (superseded by 201a11a) |
| 103 | 84601bd | fix the dead test character, prove the pictures by brightness |
| 103 | c18a99e | fix the dead test character (superseded by 84601bd) |
| 102 | 8dac60a | narrow the forest back to 102 trees |
| 101 | ab22351 | one deep tree path, roots to three-tone canopy |
| 100 | 5c51170 | three walks on the rig gave COUNT = 4, so the proof stops here |
| 99 | 4531800 | a teleport is not a fall, and the rig is its own place |
| 98 | 74c483b | build a fall rig in clean air and run the save on it |
| 97 | 492aa3b | cache 311 ground-to-void pairs, and find why the saves did not fire |
| 96 | b29b79a | safe ground is checked with an overlap column |
| 96 | e634089 | safe ground is checked with an overlap column (superseded by b29b79a) |
| 95 | a6327a9 | test voids with a collidable column, not a ray |
| — | cda4630 | add bot/: research verdict, backtests and two supervised paper loops |
| 94 | 849b4cc | the falling bug was a stray spawn under the world |
| 93 | 7f1c219 | FallSave runs and finds a 116 stud hole at the spawn point |
| 92 | c6027b6 | fall save, cut save at once, and a scan that admits it is wrong |
| 91 | 258a77d | settings row in the panel, pickaxe in the hand |
| 90 | 05fbd45 | take every button off the game view |
| 89 | 7ad287e | mine two cores, cut, pay and reveal Mica's card |
| 88 | bade048 | give the core list one owner, the miner |
| 87 | 2245ba1 | the save registry copied its table, so mining stopped paying |
| 86 | 2027e16 | rebuild the shoulder chibi from each girl's own row |
| 85 | fab9417 | placement waits for the character, and the owner gets a board |
| 84 | ab1965f | one save owner, a fight door, bond by rarity, floors at boot |
| 83 | 0a8f2b0 | bond pays enough to reveal, and the HUD stops overlapping |
| 82 | f2664ad | the character falls, and the grid gives every tier a floor |
| 81 | 584cebf | record pass 81 in the progress feed |
| 81 | aab7872 | the character was never anchored, and the loop pays |
| 80 | 1f08d86 | the seam had no floor, and a broken seam paid nothing |
| 79 | 6ca6272 | write the samples to a file, and make the find plinths standable |
| 78 | 7f48ee1 | compare every find spot with its plinth |
| 77 | 100d417 | measure both blockers |
| 76 | 537538d | stop the vault stand test pulling players, and put ground under the finds |
| 75 | bfcd26d | play the loop and record where it stops |
| 74 | a89c1c3 | seven pictures for the record |
| 73 | 8ee7816 | find the bright parts by ray and recolour them |
| 72 | a535039 | sweep the vault fill and name what stays bright |
| 71 | 3dc2b0e | measure the vault surfaces, then darken them |
| 70 | 2cb4c60 | bracket the vault exposure, and fix the creature lookup |
| 69 | 74be71c | one photo helper, vault mood values, and neck pivots |
| 68 | 49d782f | town rigs, creature idle, and the vault dressed |
| 67 | 39ce4e3 | the real mine is roofed, and the rig moves onto it |
| 66 | 8d02030 | photo mode, HUD bar, button pops, and the deep tier truth |
| 65 | ded2f51 | the mine map, the rig on the real seams, motion and quality |
| 64 | 5d4f375 | clutter at the edges, and the frame numbers |
| 63 | 31f9a61 | let the area rig own the light baseline |
| 63 | ae82952 | last stragglers, built joins, and light per area |
| 62 | d0cae98 | the last balls go, and the Great Tree climb opens |
| 61 | 051decc | 43 girls from one roster table |
| 60 | da0baf4 | chibi on the shoulder, her card following, and the shapes |
| 59 | 580ca44 | the gem girls are drawn cards, not models |
| 58 | ac50d0c | paint the whole map in four batches |
| 57 | d78dd1e | hide the zero chip, seat the bench, prove the Lumen pull, dress the whole cast |
| 56 | d4af949 | three look fixes, then wallets, the cutting bench and wallet tests |
| 55 | e88d255 | the look, a rustic Wellmouth lit by fire |
| — | f31258a | show an unlabelled bridge as one session, not a broken row |
| — | e39a481 | serve several Studio windows at once, routed by place |
| 54 | 647db0d | canon names, the economy table in Config, save on cut, plots behind a flag |
| 53 | 83b93b0 | girl equipment, three sockets with real parts on the body, plus the rush spot control |
| 52 | b6b13b2 | the claim, its shelf, the trickle, the hoist and the offline crew, plus a rush vein of its own shape |
| 51 | 14af896 | Seam Rush (rich vein, triple dust, heavy core) and the quest board prompt fix |
| — | 7eacd2e | add money-ops: two finished cuts, captions and research notes |
| 50 | 416f200 | guidance and quests — five-step chain, world marker, givers, timed field work, idle pulse |
| 49 | 89fe728 | walkers finish their loops (unstick nudges) and boards sit above the hat |
| 49 | b114e8d | town and girls on the standard R15 character with real Humanoids and stock animations |
| 48 | efab779 | nine town people with names, lines, idle, look-at and two walking loops; trail and water sound fixes |
| 47 | c1653fa | build the water wash surfaces, retake the pool and smoke frames |
| 47 | 1aedf02 | one heartbeat world motion — waterfall, water wash, plant sway, fire and light, gem shimmer, violet beams |
| 46 | 8f9c0bb | physical mining with four seam stages, debris, core pop and tool tiers, mine mood atmosphere, wayfinding beams |
