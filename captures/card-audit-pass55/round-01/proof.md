# Card audit pass 55 round 01 proof (TEST ONLY)

- test: scripts/test/test_card_pass55_round01.py
- Pass 55 round 01: ground slab top flush. GirlCards Find ground top was 0.1 above the new floor base (slab center -0.6, height 1.4). Fix: FIND_GROUND_LIFT 0.7 so the 1.4-high slab top is flush at pos.y; test parse and assert top offset 0. TEST ONLY.
- fix/tests commit: d59e43b3f
