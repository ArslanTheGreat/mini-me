# Movement audit pass 38 round 11 (TEST ONLY)

Fix commit: b8813f54

Round 11: PlayerMoves JumpRequest galeUntil. JumpRequest guards HG_GaleUntil attribute type before tonumber. Fault: A table or boolean HG_GaleUntil attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump and Gale boost; jump request reads a bad gale timer as expired and never errors. Check in clips 8865 to 8868.
