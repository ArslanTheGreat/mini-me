# Movement audit pass 41 round 07 (TEST ONLY)

Fix commit: 938fa33b

Round 07: MovePose.step input.moveZ. MovePose.step guards input.moveZ type before tonumber. Fault: A table or boolean input.moveZ errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, strafe and backpedal; pose step reads bad input.moveZ as 0 and never errors. Check in clips 8865 to 8868.
