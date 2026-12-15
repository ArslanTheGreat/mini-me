# LANDING-RULES - wire the landing tiers without moving v635

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

## 1. What exists
`projects/hidden-gems-beta/src/shared/Landing.luau` (pass 164) holds the rules in `Landing.CFG` (lines 34-45):
- `small = 50` (line 36), `medium = 87` (line 37); `TIERS = none, small, medium, heavy` (line 47). `classify` (50-61): small under 50, medium 50-86.9, heavy 87+; `effect` (64-75); `damage` (78-88); `flash` (92-106); `heightFor` (109-111, `v^2 / (2 * 196.2)`).
- `CFG` numbers: settle 0.12 / 0.28 / 0.55 s; crouch 0 / 1.2 / 3.0; puffs 0 / 1 / 2; cameraDip 0 / 0 / 0.9; damage 5 at 87 plus 0.5 per stud/s, cap 60; flash 0.45 s, lowest 0.35, colour 255,60,54; death respawn 4.0 s, key `deaths`.
- `Landing.landed(player, character, speedDown)` is lines 174-190: it applies damage, sets `HG_Damage`, and calls `Landing.died` / `countDeath`. `Landing.start(player)` lines 194-236 watches server `Heartbeat` plus `StateChanged` `Landed`, then calls `Landing.landed` at line 226. `Landing.client(player)` lines 251-272 watches health and sets `HG_HealthFlash*` at lines 244-246.
- **Never called:** no file calls `Landing.start`, `Landing.client` or `Landing.landed`; the only call to `Landing.landed` is inside `Landing.start` itself.

## 2. What is missing and who consumes it
- Damage and death: server `Landing.landed` should consume the tier into `Humanoid.Health`, `HG_Damage` and `profile.deaths`. Today falls deal 0 damage and never count a fall death.
- Slowdown, crouch, settle and puffs: `Landing.effect` returns numbers only; the landing pose/feel layer should consume them later, not this wiring. Do not add a walk-speed cut or a camera dip: v635 movement is locked and camera roll/pitch writes are banned. FootDust already makes dust and the v651 crater owns the impact.
- Red vignette and flash: `Landing.client` publishes `HG_HealthFlash`, `HG_HealthFlashAt` and `HG_HealthFlashTime`; the HUD/vignette layer should consume them. `MineLifeClient`'s health bar does not read them and there is no full-screen red vignette. The HUD is not touched by this wiring.
- Landing mark: v666 owns it through FootDust's `Landed` handler, 8-stud threshold, 5.34-stud ring plus 16 pooled Slate chunks, 8 per landing, all non-colliding; Landing must not call or duplicate it. Today only FootDust dust and that mark run; Landing's tiers, damage, deaths and flash do nothing.

## 3. Exact wiring (no locked movement)
- The landing event is the humanoid's `StateChanged` -> `Landed`. It already exists client-side in `client/FootDust.luau` (v633, build-chat only, absent in this repo) and server-side in `Landing.start` (lines 218-228). Do not call `Landing.landed` from FootDust: FootDust is a client script, while `Landing.landed` writes server health and calls `Save.save` for `profile.deaths`.
- Smallest server change: in `Boot` (the place script that already calls `Save.load`), add `local Landing = require(game:GetService("ReplicatedStorage").Shared.Landing)` and call `Landing.start(player)` after `Save.load(player)` in `PlayerAdded` and in the existing-player loop. `Landing.start` already calls `Landing.landed(player, char, v)` on the same Landed event at line 226.
- Smallest client change: at startup in `FootDust.luau`, require `ReplicatedStorage.Shared.Landing` and call `Landing.client(player)` once. It listens to `HealthChanged` and publishes the flash attributes; no second Landed listener and no input or movement edit.

## 4. Tiers as numbers (g = 196.2)
| tier | speed down | fall height starts | effect: settle / crouch / puffs / cameraDip | damage |
| --- | --- | --- | --- | --- |
| small | under 50 | 0 studs | 0.12 s / 0 / 0 / 0 | 0 |
| medium | 50 to 86.9 | 6.37 studs | 0.28 s / 1.2 / 1 / 0 | 0 |
| heavy | 87 and up | 19.28 studs | 0.55 s / 3.0 / 2 / 0.9 | 5 at 87 + 0.5/stud/s, cap 60 |

- A normal stock hop is 6.4 studs at about 50 studs/s. `classify(50)` returns `medium` at the exact boundary, but `damage = 0`, `flash = nil`, crater needs 8 studs, and `effect` is not consumed. **It must do nothing:** no health change, no HUD or vignette change, no crater, no movement change. If a later pass consumes `effect`, move the medium line above the stock hop first.

## 5. What not to touch
v635 movement (`MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id, walk 18 / sprint 26); the crater's non-colliding pool (`crater-no-hole`, `crater-pool`, `crater-chase-visible`); the HUD and health bar; the cards; the mine.

## 6. Proof
- Small hop, stock jump: `speedDown = 49.9-50`, `height = 6.37`, `damage = 0`, `health 100 -> 100`, `HG_Damage = 0` or absent, `flash = nil`, crater 0; print `tier` whatever it reads and confirm nothing changed on screen.
- Mid drop, 12 studs: `height = 12`, `speedDown = 68.6`, `tier = medium`, `damage = 0`, `health = 100`, `flash = nil`; log returned effect 0.28 / 1.2 / 1 / 0.
- Big drop, 20 studs: `height = 20`, `speedDown = 88.6`, `tier = heavy`, `damage = 5.8`, `health 100 -> 94.2`, `HG_Damage = 5.8`, `flash strength = 0.35` (5.8/40 clamped), `time = 0.45`, `colour = 255,60,54`; crater 2 with 4 parts. One frame on the big drop shows the heavy landing (crouched pose or crater 2 under the feet) with `tier=heavy` printed.
