# Movement audit pass 44 round 14 (TEST ONLY)

Fix commit: e0c6338a5

Round 14: MoveStride.legAnchor - MoveStride.legAnchor returns zero for a non-Instance or non-Motor6D joint. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
