# Movement audit pass 28 round 10 (TEST ONLY)

Fix commit: 0c6f8369

Round 10: canVault rejects flat or floorBehind that is not nil and not true. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run at a low obstacle and vault: a real probe with true flags vaults; a bad flag probe falls back to a normal jump. Check knee lift and reversal in MP4 clips 8865 to 8868.
