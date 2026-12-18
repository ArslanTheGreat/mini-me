# Movement audit pass 28 round 04 (TEST ONLY)

Fix commit: 31b303f5

Round 04: frame builds a staleRig check for the live Humanoid and both hip joints, restores the old capture and captures the new rig. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn or rebuild the R6 rig while moving: the leg stride returns on the new hips instead of freezing. Check stride and knee lift in MP4 clips 8865 to 8868.
