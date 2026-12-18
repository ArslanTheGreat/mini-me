# Movement audit pass 48 round 04 (TEST ONLY)

Fix commit: a5b791c12

Round 04: MoveStride.legAnchor - MoveStride.legAnchor multiplied joint.C0 and joint.C1:Inverse() without checking both were CFrames; a mocked or corrupt Motor6D errored before returning zero. MoveStride.legAnchor now returns Vector3.zero unless joint.C0 and joint.C1 are both CFrames. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
