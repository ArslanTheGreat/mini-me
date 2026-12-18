# World audit pass 21 round 20 (TEST ONLY)

Fix commit: cca737b10

Round 20: RusticLook.clearPlace indexed size.Y and made a CFrame from any x, z, top and size, so a non-Vector3 size or bad number errored. RusticLook.clearPlace returns nil unless x and z are numbers, top is nil or a number, size is nil or a Vector3, and every value is finite. Test `scripts/test/test_world_pass21_round20.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 21 check in Studio Play on TahaLaptop.
