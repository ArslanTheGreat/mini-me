# World audit pass 20 round 02 (TEST ONLY)

Fix commit: 7eed7c328

Round 02: TreeSpots.spotsFor filtered markers by any owner value, so a non-string owner walked every marker for no result. TreeSpots.spotsFor returns an empty table unless owner is a string. Test `scripts/test/test_world_pass20_round02.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 20 check in Studio Play on TahaLaptop.
