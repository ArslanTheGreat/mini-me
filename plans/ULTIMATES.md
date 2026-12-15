# ULTIMATES - all six families wired

## 0. Wired status (one line per family)

- **Ember - Cinder Break:** wired - three seams are left one swing from breaking.
- **Tide - Salt Sweep:** wired - the nearest core pays one grade higher.
- **Umbra - Nightglass:** wired - seams stay shown through rock for 20 s.
- **Verdant - Root Answer:** wired - 5.0 s green roots hold up to 3 critters for 3.0 s, 15 x 3 damage, then 60% speed for 2.0 s.
- **Gale - Long Wind:** wired - 6.0 s full sprint wind without sprinting, one extra air jump, walk 18 and sprint 26 unchanged.
- **Radiant - Dawn Hold:** wired - 8.0 s warm ground ring, next core cut pays one grade higher, next fall caught once with no damage.

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

## 1. What exists now

- `shared/Ultimate.luau`: charge `cut = 12`, `fight = 8`, `cap = 100` (lines 19-23), `COOLDOWN = 45` s (line 24), `CINEMATIC = 3.5` s (line 25). Six family rows in `FAMILIES`; `WIRED_FAMILIES = 6`, `TOTAL_FAMILIES = 6`.
- Wired today: all six - Ember - Cinder Break, Tide - Salt Sweep, Umbra - Nightglass, Verdant - Root Answer, Gale - Long Wind and Radiant - Dawn Hold.
- The old unwired row path (`wired = false`, `kind = "none"`, `seams = 0`, `radius = 0`) is still handled by `Ultimate.canFire`, `Ultimate.label` and `GirlUltimate.apply` for any future unwired row. No effect, no cooldown, no charge spent while unwired.
- Files: `shared/Ultimate.luau` (contract and numbers), `client/UltimateBar.luau` (bar 296 x 44 at 12,110; press/V sends `HG_UltimateFire`), `server/GirlUltimate.luau` (charge, fire, apply), `client/UltimateCinema.luau` (3.5 s orbit), `server/UltimateBoot.luau` (starts it).

## 2. Verdant - Root Answer (build this first)

- **Cost and gate:** full bar **100 -> 0**; cooldown **45 s** starts at fire; fires from the existing bar tap or V key through `HG_UltimateFire` -> `GirlUltimate.fire`. Nothing appears until `HG_UltCharge = 100` and `readyAt <= now`.
- **Targets and reach:** up to **3** nearest live `MineLife` critters (`HP > 0`, `Kind` beetle/moth/crab/bat; worm excluded) within **18 studs** flat of the caster and **±6 studs** vertically.
- **Hold and damage:** each locked target is held in place **3.0 s** and cannot bite; it takes **15 damage at 0 s, 1.0 s and 2.0 s = 45 total** through `MineLife.playerHit`.
- **Slow and duration:** after release each target moves at **60% speed (40% slow) for 2.0 s**; the whole effect lasts **5.0 s** (3.0 hold + 2.0 slow), then all state and roots end.
- **Phone view (720 x 1280):** at fire, 8 green root spokes (0.4 x 0.4 x 3 studs) rise from the caster's floor and reach each target over 0.25 s; each target gets 3 green bands and one `PointLight` (range 12, brightness 1.0, RGB 96, 124, 78). For 3.0 s targets stand held and the roots pulse on each damage tick; from 3.0 s to 5.0 s roots fade over 0.4 s while targets move slowed. No overlay, tint, letterbox or shake.

## 3. How it is built

- **Contract:** in `shared/Ultimate.luau` set `Verdant` to `wired = true`, `kind = "roots"`, `radius = 18`, `targets = 3`, `hold = 3.0`, `damage = 15`, `ticks = 3`, `slow = 0.4`, `slowSeconds = 2.0`, `duration = 5.0`; raise `WIRED_FAMILIES` to 4. Update `scripts/test/test_ultimate.py` to expect 4 wired and Verdant `canFire` true.
- **One new client effect:** `client/VerdantRoots.luau` (ModuleScript in `StarterPlayerScripts/BetaClient`, sibling of `UltimateCinema.luau`), required by `UltimateBar.luau` and called beside `Cinema.play` when `payload.family == "Verdant"`. Copy lifecycle and cleanup from `UltimateCinema.luau`, part/tween/folder style from `PickaxeJuiceClient.luau`: one `workspace/HG_VerdantRoots` folder, max **20** anchored non-collidable parts, no GUI, no camera write, destroyed on death, respawn or 5.0 s.
- **One server check:** `server/GirlUltimate.luau` `GirlUltimate.apply` gains `kind == "roots"` beside the seam branches: filter and sort targets like `seamsNear`, set `HG_RootUntil = now + 3.0` and `HG_RootSlowUntil = now + 5.0`, schedule the three `MineLife.playerHit(player, model, 15)` ticks, and put their positions in the existing `HG_Ultimate` payload as `roots`. `MineLife.loopCritter` reads those two attributes once per tick to skip movement while held and use 60% speed while slowed; `startBatBites` skips rooted targets. `Ultimate.canFire` already owns the full-bar and cooldown gate.

## 4. What it must not do

No camera shake or extra camera write (the existing 3.5 s `UltimateCinema` orbit stays, tap still skips). No full-screen block, blur, tint, letterbox or new GUI. No new button or key: use the existing ultimate bar and V key. No root, light or sound until the bar is full and the server fires. No change to cards, economy, walk 18 / sprint 26, the locked walk, the 3-hit pickaxe or the mine.

## 5. The other two (one line each)

- **Gale - Long Wind:** 6.0 s of sprint wind plus one extra air jump; no speed change (walk 18, sprint 26 stay); full bar 100 -> 0, 45 s cooldown; reuse existing wind emitters and double-jump path.
- **Radiant - Dawn Hold:** 8.0 s warm ground ring; next core cut pays one grade higher and the next fall is caught once with no damage; full bar 100 -> 0, 45 s cooldown; reuse landing ring and lamp colours.

## 6. Proof

- Frame A, roots firing: phone 720 x 1280 at t = 0.25 s after fire; caster and 3 held targets in the 9-13 stud orbit, green spokes from caster to each target.
- Frame B, target held: same camera at t = 1.0 s; one target wrapped in 3 green bands with its HP and `HG_RootUntil` shown in the print.
- Print `HG_UltCharge 100 -> 0`, `HG_UltReadyAt +45 s`, `targets 3`, `reach 18`, `hold 3.0`, `damage 15x3 = 45`, `slow 40% for 2.0 s`, `duration 5.0`, `parts <= 20`, `rooted 3`, and clean Output.
