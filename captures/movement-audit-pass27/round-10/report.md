# Movement audit pass 27 round 10 (TEST ONLY)

Fix commit: 5d83305d

Round 10: MoveFeel.r6Shoulders scopes shoulder lookup to the Torso. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Idle and sprint on the stock R6 body: the real Torso shoulders still receive the arm lean; a decoy Left Shoulder under a hat is ignored.
