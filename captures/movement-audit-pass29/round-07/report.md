# Movement audit pass 29 round 07 (TEST ONLY)

Fix commit: 9cf327e7

Round 07: choose normalizes speed with tonumber, clears non-finite and negative values to 0, then runs the existing prefix and playback logic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and backpedal: the right clip id and playback rate play; a bad speed probe reads the walk forward clip at 0.6. Check stride and reversal in clips 8865 to 8868.
