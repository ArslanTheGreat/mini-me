# World audit pass 9 round 11 (TEST ONLY)

Fix commit: dc17407d

Round 11: canopyOver now accepts HG_TreeBase only when it is a Vector3 with finite X, Y and Z, otherwise falls back to p.Position, in BETA and the map copy. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 9 check in Studio Play on TahaLaptop.
