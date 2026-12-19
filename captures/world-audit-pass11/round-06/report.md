# World audit pass 11 round 06 (TEST ONLY)

Fix commit: 5999225e

Round 06: HoleGrid normalizes non-boolean walkOnly. Added if walkOnly ~= true then walkOnly = nil at the top of start, keeping the if walkOnly early return before started = true and the map-only HG_Beta_PlaceInfo branch. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 11 check in Studio Play on TahaLaptop.
