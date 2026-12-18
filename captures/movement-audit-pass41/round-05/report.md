# Movement audit pass 41 round 05 (TEST ONLY)

Fix commit: 938fa33b

Round 05: MovePose.step input.speed. MovePose.step guards input.speed type before tonumber. Fault: A table or boolean input.speed errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; pose step reads bad input.speed as 0 and never errors. Check in clips 8865 to 8868.
