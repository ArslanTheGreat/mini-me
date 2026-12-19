# Movement audit pass 43 round 01 (TEST ONLY)

Fix commit: 44971f97

Round 01: Locomotion.finite value type. Locomotion.finite guards value type before tonumber in report. Fault: A table or boolean value passed to the local finite helper could reach tonumber; finite now normalizes non-number and non-string values to 0 before report reads WalkSpeed and jump values. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and jump; report reads bad WalkSpeed or jump values as 0 and never errors. Check in clips 8865 to 8868.
