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

## v53 patterns verified in this repo

- **One validated gateway beats many remotes.** Hidden Gems uses a single RemoteEvent for deck,
  upgrade, fuse and active actions; the server re-derives cost, ownership, cooldown and deck
  validity from its own state, and caps every tool activation server-side.
- **Author the replacement contract.** A seven-point, three-view sheet can be checked against
  both a primitive and a future mesh; it is more useful than an unanchored mood board.
- **Keep progression ladders independent.** Pickaxe tiers gate utility tools; cards gate deck
  bonuses; vehicles gate traversal. None mints currency.
- **Use local presentation layers.** Depth fog, hit shake, IK and cutscene cameras are client
  concerns; putting them on the server would make players fight over global Lighting and camera.
- **Constrain the body, not the camera.** IK targets are clamped to a floor ray and a 25-stud
  cone; a look target behind the player does not spin the torso.
- **Prove the walk before dressing it.** A pure trail graph makes "the next place" a testable
  contract: every branch joins, no rock blocks the lane, and the final segment is a known Z.
- **Treat water, depth and cruise height as authored contracts.** Dock decks, vehicle hulls
  and Terrain surfaces all carry real dimensions; put them in the spec sheet so a later pass
  cannot silently submerge the boardwalk or spawn a sub inside it.
- **Give each region one loop, not one global track.** Positional biome beds preserve local
  identity and keep a 960-stud map from sounding like a single room.

## Anti-patterns observed (TODO: attach evidence)

- Client-trusted currency updates.
- Unthrottled `Heartbeat` loops and per-frame `Instance.new` churn.
- Unbounded remote payloads without schema checks.
