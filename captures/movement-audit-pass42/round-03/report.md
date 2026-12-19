# Movement audit pass 42 round 03 (TEST ONLY)

Fix commit: 3f0e1140

Round 03: SprintStamina.step dt. SprintStamina.step guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber in SprintStamina.step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and boost; stamina drain reads bad dt as 0 and never errors. Check in clips 8865 to 8868.
