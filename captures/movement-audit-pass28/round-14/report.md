# Movement audit pass 28 round 14 (TEST ONLY)

Fix commit: a5da9903

Round 14: choose sanitizes both vectors, divides by the max axis, keeps the 0.05 threshold and normalizes the scaled vector. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe and reverse while walking and sprinting: left and right clips still select correctly; a huge vector probe still picks the right direction. Check stride and reversal in MP4 clips 8865 to 8868.
