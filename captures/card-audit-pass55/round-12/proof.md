# Card audit pass 55 round 12 proof (TEST ONLY)

- test: scripts/test/test_card_pass55_round12.py
- Pass 55 round 12: crest floor glow reaches 14 studs. Crest light horizontal floor radius was 6.58 studs. Fix: range sqrt(14^2+2.4^2)=14.204 gives 14.0 horizontal; test computes floor radius. TEST ONLY.
- fix/tests commit: d59e43b3f
