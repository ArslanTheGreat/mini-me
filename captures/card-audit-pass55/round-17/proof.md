# Card audit pass 55 round 17 proof (TEST ONLY)

- test: scripts/test/test_card_pass55_round17.py
- Pass 55 round 17: Truth light matches unlock radius. FindTruth crest PointLight range was 7. Fix: FIND_LIGHT_RANGE from FIND_RADIUS 14 and FIND_CREST_LIFT 2.4; test asserts range and floor radius. TEST ONLY.
- fix/tests commit: d59e43b3f
