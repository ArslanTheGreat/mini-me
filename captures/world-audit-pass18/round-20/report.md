# World audit pass 18 round 20 (TEST ONLY)

Fix commit: 111e91e44

Round 20: CuttingHouse.build used solidGroundY or 4 straight in CFrame.new, so a non-number or NaN value errored or poisoned the house base. CuttingHouse.build uses safeNumber(solidGroundY, 4) for the house base height. Test `scripts/test/test_world_pass18_round20.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
