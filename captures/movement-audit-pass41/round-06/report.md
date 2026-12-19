# Movement audit pass 41 round 06 (TEST ONLY)

Fix commit: 938fa33b

Round 06: MovePose.step input.moveX. MovePose.step guards input.moveX type before tonumber. Fault: A table or boolean input.moveX errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, strafe and backpedal; pose step reads bad input.moveX as 0 and never errors. Check in clips 8865 to 8868.
