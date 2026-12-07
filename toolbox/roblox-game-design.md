# Roblox Game Design Distillation

Status: **seed stub.** Populate from source inspection before the first build; every claim
below must cite the repository or post it came from. Fields marked TODO are unrverified.

## Core loop targets

- Loop length: 15–45 seconds (TODO: cite observed loops from Knit/ReplicaService sample games).
- Reward cadence: a visible reward within the first 60 seconds, then every loop cycle.
- Progression ladder: 3–5 tiers with a cosmetic or utility unlock per tier.

## Retention hooks

- Daily return reason (streak, daily crate, rotating map).
- Social loop (co-op role, trade, leaderboard, party invite).
- Session-2 hook: a locked mechanic the player sees but cannot use on session 1.

## Monetization structure

- Cosmetic-first; no pay-to-win in the core loop.
- Price ladder anchored to a single "best value" bundle.
- Robux-only products, no external currency.

## Implementation patterns worth reusing

- Knit for service/controller wiring; keep remotes behind a single validated gateway.
- ProfileService-style session locking for player data; never raw DataStore calls.
- ReplicaService-style replication for read-only client state; server stays authoritative.

## Anti-patterns observed (TODO: attach evidence)

- Client-trusted currency updates.
- Unthrottled `Heartbeat` loops and per-frame `Instance.new` churn.
- Unbounded remote payloads without schema checks.
