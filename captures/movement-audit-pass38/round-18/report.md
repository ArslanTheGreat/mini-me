# Movement audit pass 38 round 18 (TEST ONLY)

Fix commit: b8813f54

Round 18: PlayerMoves vault start fields. stepSprint guards vault start plan and obstacle field types before tonumber. Fault: A table or boolean plan.vaultHeight, obs.height or plan.speed errored inside tonumber at vault start. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault; vault start reads bad plan and obstacle fields safely and never errors. Check in clips 8865 to 8868.
