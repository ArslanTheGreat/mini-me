# Movement audit pass 29 round 17 (TEST ONLY)

Fix commit: 9b80911e

Round 17: frame adds math.abs(humanoid.Health) == math.huge to the dead or seated guard before restoring and publishing stand. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch or prone and take damage or a corrupt infinite Health value: the stance restores to stand. Check stance in clips 8865 to 8868.
