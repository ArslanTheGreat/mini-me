# Movement audit pass 46 round 10 (TEST ONLY)

Fix commit: 24fb516fd

Round 10: StancePoseRunner.applyPose - StancePoseRunner.applyPose reads row fields from a non-table row; it now returns when type(row) is not table before joints. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
