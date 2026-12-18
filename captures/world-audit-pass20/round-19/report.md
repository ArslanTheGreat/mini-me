# World audit pass 20 round 19 (TEST ONLY)

Fix commit: 7eed7c328

Round 19: GreatTreeRoute.part checked the field types and folder but not finiteness, so a NaN or infinite CFrame position or size reached the part properties. GreatTreeRoute.part also rejects non-finite cf position and size coordinates before creating the part. Test `scripts/test/test_world_pass20_round19.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 20 check in Studio Play on TahaLaptop.
