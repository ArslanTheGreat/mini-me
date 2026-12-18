# Movement audit pass 46 round 08 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 08: MoveStride.restore - MoveStride.restore reads entry fields after a non-table entry; it now returns when type(entry) is not table before writeBase checks. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
