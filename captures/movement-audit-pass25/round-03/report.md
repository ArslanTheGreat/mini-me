# Movement audit pass 25 round 03 (TEST ONLY)

Fix commit: 529fdddc

Round 03: MoveClip.directionFor now rejects or clears non-finite stick angle. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe and backpedal headings still pick the 8 rows; a probe NaN or inf angle reads forward.
