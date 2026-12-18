# Movement audit pass 35 round 08 (TEST ONLY)

Fix commit: 1d270999

Round 08: MovePose.axisStep guards right, forward and target operand types before tonumber. Fault: A table or boolean axis operand errored inside tonumber. Fix: axisStep guards right, forward and target operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn and change direction; swing axis stays finite and never errors. Check in clips 8865 to 8868.
