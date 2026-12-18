# World audit pass 12 round 05 (TEST ONLY)

Fix commit: cd45ec1b

Round 05: FindGround plinth check excludes the plinth itself. solidGroundAt for each find plinth excluded only the new folder, so the plinth part counted as ground and every plinth reported grounded over open air. The fix is: probe below the plinth at Y - 0.4 for 1.0 and exclude both folder and plinth, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
