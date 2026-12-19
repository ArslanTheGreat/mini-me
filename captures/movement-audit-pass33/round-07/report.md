# Movement audit pass 33 round 07 (TEST ONLY)

Fix commit: 897647f6

Round 07: MoveStride.frame treats an infinite Humanoid Health as dead and restores the stock hips. Fault: moveStride.frame treats an infinite Humanoid Health as dead and restores the stock hips. Fix: moveStride.frame treats an infinite Humanoid Health as dead and restores the stock hips. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Kill and respawn the character; the stride returns to the stock R6 pose and the hips restore. Check in clips 8865 to 8868.
