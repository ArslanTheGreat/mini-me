# Movement audit pass 42 round 07 (TEST ONLY)

Fix commit: 3f0e1140

Round 07: SprintStamina.spend multiplier. SprintStamina.spend guards multiplier type before tonumber. Fault: A table or boolean multiplier errored inside tonumber in SprintStamina.spend. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb, crouch and prone stamina spend; bad multiplier reads as 0 and never errors. Check in clips 8865 to 8868.
