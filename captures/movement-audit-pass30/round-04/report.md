# Movement audit pass 30 round 04 (TEST ONLY)

Fix commit: 0595061c

Round 04: MoveClip.upgradePose treats a non-table dir as nil before reading dir.settleScale. Fault: a numeric dir errored when upgradePose indexed dir.settleScale. Fix: upgradePose sets a non-table dir to nil before the settleScale read. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stop settle; a numeric dir probe keeps a valid pose. Check knee lift and stride in clips 8865 to 8868.
