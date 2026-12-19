# Movement audit pass 33 round 13 (TEST ONLY)

Fix commit: b23f7509

Round 13: SprintStamina.seconds clears a non-number or non-string state.value before tonumber. Fault: sprintStamina.seconds clears a non-number or non-string state.value before tonumber. Fix: sprintStamina.seconds clears a non-number or non-string state.value before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint, pause and read the stamina bar; remaining sprint seconds stay finite and the bar matches. Check in clips 8865 to 8868.
