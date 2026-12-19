# Movement audit pass 41 round 04 (TEST ONLY)

Fix commit: 938fa33b

Round 04: MoveClip.pose dir.lean. MoveClip.pose guards dir.lean type before tonumber. Fault: A table or boolean dir.lean errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose lean offset reads bad dir.lean as nil and never errors. Check in clips 8865 to 8868.
