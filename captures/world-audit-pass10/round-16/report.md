# World audit pass 10 round 16 (TEST ONLY)

Fix commit: 8708d994

Round 16: FloorPatch hasGround excludes its own patch folder from the ray. `hasGround` sets `rayParams.FilterDescendantsInstances = { ignore }` before the ground ray, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
