# World audit pass 20 round 16 (TEST ONLY)

Fix commit: 7eed7c328

Round 16: Clutter.carvedSign multiplied cf with no guard, so a non-CFrame errored the sign build. Clutter.carvedSign returns unless cf is a CFrame. Test `scripts/test/test_world_pass20_round16.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 20 check in Studio Play on TahaLaptop.
