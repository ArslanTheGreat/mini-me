# Movement audit pass 35 round 07 (TEST ONLY)

Fix commit: 1d270999

Round 07: MovePose.travelAxis guards along and lateral operand types before tonumber. Fault: A table or boolean along or lateral operand errored inside tonumber. Fix: travelAxis guards along and lateral operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, strafe and backpedal; swing axis stays forward and never errors. Check in clips 8865 to 8868.
