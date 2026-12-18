# Movement audit pass 30 round 05 (TEST ONLY)

Fix commit: 0595061c

Round 05: MoveClip.pose treats a non-table dir as nil before reading dir.hip and dir.shoulder. Fault: a numeric dir errored when pose indexed dir.hip. Fix: pose sets a non-table dir to nil before the direction phase reads. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint pose; a numeric dir probe keeps the forward phase. Check stride and reversal in clips 8865 to 8868.
