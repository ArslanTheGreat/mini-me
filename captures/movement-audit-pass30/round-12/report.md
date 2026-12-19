# Movement audit pass 30 round 12 (TEST ONLY)

Fix commit: c25cd89b

Round 12: PlayerMoves.stepSprint sanitizes a non-number, NaN, infinite or negative dt at entry before burst and Parkour maths. Fault: an infinite or string dt corrupted burstLeft, climb height and vault positions. Fix: stepSprint normalizes dt with tonumber and finite checks before humanoid read. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with burst and climb; a bad frame dt is a safe no-op. Check sprint lean and stride in clips 8865 to 8868.
