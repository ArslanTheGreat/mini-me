# PARKOUR-VAULT - one vault move

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.
Spec only. No game code. Item 8. Read from `projects/hidden-gems-beta/src/shared/Parkour.luau`.

## 1. What exists now

- `Parkour.CFG.boost = { on = true, top = 36, drain = 0.4, refill = 0.2, minStart = 0.25 }`. Boost starts only while `input.boost` is held and `energy >= 0.25`, drains 0.4/s (2.5 s full), refills 0.2/s (5 s), and ends at zero below 0.25. It raises speed to 36 when active.
- `Parkour.CFG.vault = { on = true, rise = 4.0, forward = 6.0, reach = 5.0, clear = 4.5, speed = 24, time = 0.45, cooldown = 0.6, minSpeed = 16 }`. `canVault` checks only distance <= 5.0, height <= 4.0 and clear >= 4.5; it has no minimum height, flat-top check, landing-floor check or jump press.
- `Parkour.step` has no caller in `src`. `PlayerMoves` only sets walk 18 / sprint 26; no player moves today plant a hand or swing over a wall. A player can only stock-jump; nothing calls `Parkour.luau`.

## 2. The vault move

- **Input:** grounded, forward held, forward speed >= 16; run into the obstacle and press jump once. No new button.
- **Motion:** one hand plants on the top, the body swings over in 0.45 s, and forward speed carries across to the landing.
- **Vaultable:** top 2.0 to 4.0 studs above the feet (waist to chest); front face within 5.0 studs and within 35 degrees of travel; top flat to within 15 degrees, at least 2.5 studs deep along travel, and 4.5 studs clear above it.
- **Landing:** a floor within 1.5 studs below the top and at least 2.5 studs deep behind the wall.
- **Not vaultable:** walls with nothing behind them, ore seams or any `Cavern` / `BETA_Nodes` part, NPCs, doors, players and moving parts.

## 3. The numbers

- **Forward speed:** 24 studs/s; a sprint entry stays 26. No vault speed above 26. Walk 18 and sprint 26 stay untouched.
- **Height cleared:** walls 2.0 to 4.0 studs high; body lift 4.0 studs at the peak.
- **Time and cooldown:** 0.45 s vault; 0.6 s cooldown after it ends.
- **Blocked top:** if clear space above the top is under 4.5 studs or the landing floor is missing, vault does not start and jump stays a normal jump. If it becomes blocked mid-vault, stop at the edge, drop to the floor and start the 0.6 s cooldown.

## 4. The two failure modes to avoid
- **Stuck in the air on a bad surface read:** vault is time-limited to 0.45 s and checks the landing floor every frame. On a lost surface or timeout, end the move, let normal fall take over, and reset state.
- **Vault firing when the player meant to jump:** vault starts only on a fresh jump press with forward held, speed >= 16 and a fully valid obstacle (flat top, 4.5 studs clear, landing floor behind). It never starts from proximity alone; a blocked or open jump stays a normal jump.

## 5. How it reads on a phone

One thumb, same rule as climb: hold the left stick forward into the obstacle and tap jump once. The stick takes over the vault line; no second touch or hold. No new button.

## 6. Proof

- One frame mid-vault at about 0.20 s: hand on a 3.5-stud wall top, body over the edge.
- One frame after landing: feet on the floor behind the wall at walk 18.
- Print `height_cleared=3.5`, `mode=vault`, start and end feet Y, and clean Output.
- Keep both frames and the print in the repo.
