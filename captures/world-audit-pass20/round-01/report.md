# World audit pass 20 round 01 (TEST ONLY)

Fix commit: 7eed7c328

Round 01: TreeRoute.byId compared any id against every row without a type guard and read s.id straight off each stop, so a bad row or id type could error the lookup. TreeRoute.byId returns nil unless id is a string and reads s.id only when the stop row is a table. Test `scripts/test/test_world_pass20_round01.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 20 check in Studio Play on TahaLaptop.
