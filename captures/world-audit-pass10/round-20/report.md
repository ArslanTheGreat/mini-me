# World audit pass 10 round 20 (TEST ONLY)

Fix commit: 2d0fb380

Round 20: WorldMotion restores muted anchor, spray and smoke colours. Restored `Color3.fromRGB(70, 78, 86)` on the three anchor parts and `150, 166, 176` / `170, 170, 176` on the Spray and Smoke emitters, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
