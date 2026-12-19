# Movement audit pass 42 round 02 (TEST ONLY)

Fix commit: 3f0e1140

Round 02: MoveClip.upgradePose dir.lat. MoveClip.upgradePose guards dir.lat type before tonumber. Fault: A table or boolean dir.lat errored inside tonumber in upgradePose. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose lateral lean reads bad dir.lat as 0 and never errors. Check in clips 8865 to 8868.
