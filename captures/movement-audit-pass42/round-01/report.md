# Movement audit pass 42 round 01 (TEST ONLY)

Fix commit: 3f0e1140

Round 01: MoveClip.upgradePose dir.speed. MoveClip.upgradePose guards dir.speed type before tonumber. Fault: A table or boolean dir.speed errored inside tonumber in upgradePose. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; pose direction speed reads bad dir.speed as 0 and never errors. Check in clips 8865 to 8868.
