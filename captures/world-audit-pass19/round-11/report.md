# World audit pass 19 round 11 (TEST ONLY)

Fix commit: 2117eba6b

Round 11: Clutter.cyl passed any radius and height into Vector3.new and assigned p.Shape raw on the bx result, so bad numbers or a nil part errored. Clutter.cyl rejects non-finite radius or height and returns nil when bx returns nil before setting Shape. Test `scripts/test/test_world_pass19_round11.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
