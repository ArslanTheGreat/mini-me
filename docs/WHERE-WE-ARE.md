# WHERE WE ARE - 2026-12-15

Day page with the detail: `docs/day/2026-12-15.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: 1254 tests in this repo is the real one.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.

## Live in the place

- Walk.
- Sprint.
- Walk backward with the walk clip played in reverse.
- Sidestep left and right.
- Foot dust on steps and landings.
- Swing the pickaxe at real seams.
- maybe: break seams bare-handed for 5 Shards each.
- maybe: ores pay fragments.
- maybe: the shop sells pickaxe tiers.

## Built, waiting for the place

- The lean (5 walk, 12 run, 26 sprint). waits on a save.
- Sprint burst from 26 to 29 for 0.25 s. waits on a save.
- Stair step lift of 0.18 studs. waits on a save.
- Double jump with a 0.2 s debounce. waits on a save.
- Landing crater: 4 pooled parts that do not collide, no hole. waits on a save.
- Shop price fix: Stone Pickaxe 250 Shards + 20 Glimmer, cap 8. waits on a save.

## Known reds (expected)

- **Backward-walk red** (`test_backward_walk.BackwardWalk.test_the_real_code_handles_a_backward_vector`): needs the v635 code in the place.
- **Core-chance red** (`test_core_chance.CoreChanceGuard.test_the_real_tree_reads_core_chance_and_guaranteed_core`): needs the build chat's fix (Fix A in `docs/ECONOMY-FINDING.md`).

## Decided

- Master said "do what u think" on the economy: core chance switches to 1/3 (Fix A); step 1 pays 50 Shards + 20 Glimmer; daily base is 70 Shards plus a +10/day streak bonus capped +40.

## Waiting on Master

- Unpark chibis, card art or the mine, or send the new card images.
- Send the draw-call and triangle numbers from one minute with the phone performance overlay.
- Say publish, publish a test place, then say go for the rejoin save proof.
