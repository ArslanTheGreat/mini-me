# Movement audit pass 48 round 06 (TEST ONLY)

Fix commit: a5b791c12

Round 06: MoveStride.writeLeg - MoveStride.writeLeg indexed entry.joints[key], entry.baseC0[key] and entry.anchors[key] after guarding only entry and key; a partial table errored. MoveStride.writeLeg now returns unless joints and baseC0 are tables and anchors is nil or a table before indexing any of them. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
