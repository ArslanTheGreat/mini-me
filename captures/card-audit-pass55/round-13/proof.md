# Card audit pass 55 round 13 proof (TEST ONLY)

- test: scripts/test/test_card_pass55_round13.py
- Pass 55 round 13: crest offset named and right. Crest at pos.y+2.4 and label +3.4 were magic numbers. Fix: FIND_CREST_LIFT and FIND_LABEL_LIFT constants; test parses both offsets. TEST ONLY.
- fix/tests commit: d59e43b3f
