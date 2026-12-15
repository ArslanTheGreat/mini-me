# PARKOUR-WIRING - one caller for Parkour.step

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

## 1. What exists

`shared/Parkour.luau` is rules only. `Parkour.CFG` (26-44) holds slide (30), slide jump (34), roll (36), vault (38), dash (42), boost (44), wall run (46). `Parkour.new` (52) makes one state; `Parkour.clear` (79) wipes it. `Parkour.step` (129) takes `state`, `input`, `dt` and returns `mode, speed, dir, lift, height, jump, allowedJump, ended`. Input fields are `sprint, jump, dive, boost, dash, grounded, speed, fallSpeed, move, obstacle, wall` (126-128). It builds no part and writes no attribute.

`Parkour.step` has no caller. A player sees the normal walk, sprint, jump and double jump; no slide, vault, dash, roll, boost or wall run. No pose and no picture.

## 2. What to wire

`PlayerMoves.luau` owns sprint input and speed: `apply` (35-41), `press` (43-48), Shift (53-67), phone stick (81-100). `MovePoseRunner.luau` owns the per-frame loop (`Heartbeat`, 533) and already reads `MoveDirection`, speed and sprint before `MovePose.step` (503). The one call goes in `MovePoseRunner.tick`, immediately before line 503. It builds `input` from `HG_Sprint` (the same flag the stamina gate will feed), `humanoid.MoveDirection`, `humanoid:GetState()`, `humanoid.WalkSpeed`, `root.AssemblyLinearVelocity.Y`, `humanoid.Jump`, and one forward ray for `obstacle`. It writes `humanoid.WalkSpeed = plan.speed` and `plan.lift` only. `Parkour.clear` on `Died` and `CharacterRemoving`.

The call is the same for the four approved moves: slide, slide jump, dash and vault. The first pass turns on vault only; the other three keep their flags off until vault is proven.

## 3. The rules

Walk 18, sprint 26, the 29/0.53 burst, the locked turn, the double-jump 6-frame 65° tuck, the stamina bar and the wind stay as they are. Parkour never raises the base walk or sprint: only a move's own plan may go above 26, and it returns to 18/26 when the move ends. It reads `HG_Sprint`, the same flag `PlayerMoves` sets and the stamina gate will feed; it never reads or writes stamina.

## 4. The cost

| move | parts | effects |
|---|---|---|
| vault | 0 | reuse the landing ring and 8 Slate chunks at the wall top, 3 foot-dust puffs at the plant |
| slide | 0 | reuse foot dust, 10 puffs at entry |
| slide jump | 0 | reuse foot dust, 4 puffs at launch |
| dash | 0 | reuse the v666 wind burst, 32 streaks |

No new textures, uploads, GUI or camera work. The ring, chunks and dust are the existing pools.

## 5. The proof

Vault. Stand 4.0 studs from a 3.5-stud wall, sprint forward. Print `input = sprint true, forward, obstacle 3.5 high, 4.0 away, 5.0 clear`; `ran = true`, `mode = vault`; `start feet Y 0.0`, `end feet Y 3.5`, `plan height 4.0`, `ended = vault` after 0.45 s. One frame at 0.20 s: feet 2.0 studs up, ring and chunks at the wall top, dust at the plant.

## 6. What is risky

Wall run is the phone risk: it needs a wall normal and a camera tilt, and one thumb cannot hold the stick to the wall and steer. It stays off. Roll also stays off until it has a pose. First pass leaves out wall run, roll and boost; it ships vault only.
