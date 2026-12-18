# World audit pass 8 round 15 (TEST ONLY)

Fix commit: a6dcbf65

Round 15: UltimateCinema read root.Position and camera state with a non-BasePart HumanoidRootPart and accepted NaN Health because NaN <= 0 is false. Added a BasePart root check and a typed finite positive Health guard before play. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fire an ultimate with a full charge; the camera move starts and returns, and it refuses to start while the character is dead or missing a root.
