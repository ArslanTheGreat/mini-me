# Movement audit pass 41 round 03 (TEST ONLY)

Fix commit: 938fa33b

Round 03: MoveClip.pose dir.swing. MoveClip.pose guards dir.swing type before tonumber. Fault: A table or boolean dir.swing errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose swing share reads bad dir.swing as 1 and never errors. Check in clips 8865 to 8868.
