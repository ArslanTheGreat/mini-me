# Movement audit pass 47 round 18 (TEST ONLY)

Fix commit: 2684b3dd0

Round 18: MoveStride.writeLeg - MoveStride.writeLeg guards offset, lifted and the axes, then indexes entry.joints[key]; a non-table entry or table key errors before the guard returns. MoveStride.writeLeg now returns when entry is not a table or key is not a string before indexing entry.joints[key]. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
