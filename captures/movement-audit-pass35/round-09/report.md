# Movement audit pass 35 round 09 (TEST ONLY)

Fix commit: 1d270999

Round 09: MovePose.lockDistance guards along and magnitude operand types before tonumber. Fault: A table or boolean along or magnitude operand errored inside tonumber. Fix: lockDistance guards along and magnitude operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and backpedal; ground distance stays zero on a bad operand and never errors. Check in clips 8865 to 8868.
