# Movement audit pass 41 round 02 (TEST ONLY)

Fix commit: 938fa33b

Round 02: MoveClip.pose dir.shoulder. MoveClip.pose guards dir.shoulder type before tonumber. Fault: A table or boolean dir.shoulder errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose shoulder offset reads bad dir.shoulder as 0 and never errors. Check in clips 8865 to 8868.
