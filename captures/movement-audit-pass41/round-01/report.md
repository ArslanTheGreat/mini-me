# Movement audit pass 41 round 01 (TEST ONLY)

Fix commit: 938fa33b

Round 01: MoveClip.pose dir.hip. MoveClip.pose guards dir.hip type before tonumber. Fault: A table or boolean dir.hip errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose hip offset reads bad dir.hip as 0 and never errors. Check in clips 8865 to 8868.
