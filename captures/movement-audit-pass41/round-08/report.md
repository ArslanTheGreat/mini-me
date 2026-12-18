# Movement audit pass 41 round 08 (TEST ONLY)

Fix commit: 938fa33b

Round 08: MovePose.axisStep dt. MovePose.axisStep guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe and backpedal; axis ease reads bad dt as 0 and never errors. Check in clips 8865 to 8868.
