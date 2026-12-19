# Movement audit pass 46 round 11 (TEST ONLY)

Fix commit: 24fb516fd

Round 11: StancePoseRunner.restorePose - StancePoseRunner.restorePose iterates entry.wrote on a non-table entry; it now returns when type(entry) is not table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
