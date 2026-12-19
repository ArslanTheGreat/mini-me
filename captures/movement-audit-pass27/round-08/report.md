# Movement audit pass 27 round 08 (TEST ONLY)

Fix commit: 162bc0ee

Round 08: MoveStride.frame rejects an infinite flat look magnitude. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint forward and strafe: the leg stride still locks to the ground; pass an infinite flat look and the stride restores instead of dividing a bad vector.
