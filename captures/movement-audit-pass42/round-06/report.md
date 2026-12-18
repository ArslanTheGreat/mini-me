# Movement audit pass 42 round 06 (TEST ONLY)

Fix commit: 3f0e1140

Round 06: SprintStamina.spend dt. SprintStamina.spend guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber in SprintStamina.spend. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb, crouch and prone stamina spend; bad dt reads as 0 and never errors. Check in clips 8865 to 8868.
