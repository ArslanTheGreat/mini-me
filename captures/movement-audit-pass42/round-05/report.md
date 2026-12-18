# Movement audit pass 42 round 05 (TEST ONLY)

Fix commit: 3f0e1140

Round 05: SprintStamina.step stored pause. SprintStamina.step guards stored state.pause type before tonumber. Fault: A table or boolean stored state.pause errored inside tonumber in SprintStamina.step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and boost; refill pause reads bad stored pause as 0 and never errors. Check in clips 8865 to 8868.
