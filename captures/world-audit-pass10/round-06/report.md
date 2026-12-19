# World audit pass 10 round 06 (TEST ONLY)

Fix commit: 54f09ee2

Round 06: AreaLight Light.check covers persisted street pool hosts. Added a `hosts` list filled in `spot()` and `point()`, reset at `start()`, and `Light.check` now walks `hosts` instead of the folder children, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
