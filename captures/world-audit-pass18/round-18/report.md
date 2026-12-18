# World audit pass 18 round 18 (TEST ONLY)

Fix commit: 111e91e44

Round 18: CreatureLife.step read entry.model and entry.kind straight off any entry, so a malformed entry errored the tick. CreatureLife.step returns unless entry is a table with an Instance model and a table kind before the tick work. Test `scripts/test/test_world_pass18_round18.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
