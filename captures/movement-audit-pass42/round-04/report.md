# Movement audit pass 42 round 04 (TEST ONLY)

Fix commit: 3f0e1140

Round 04: SprintStamina.step stored value. SprintStamina.step guards stored state.value type before tonumber. Fault: A table or boolean stored state.value errored inside tonumber in SprintStamina.step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and boost; stamina bar reads bad stored value as 0 and never errors. Check in clips 8865 to 8868.
