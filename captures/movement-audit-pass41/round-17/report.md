# Movement audit pass 41 round 17 (TEST ONLY)

Fix commit: 8ce7b55a

Round 17: PlayerMoves vault start dir.x. stepSprint guards vault start dir.x type and finiteness before store. Fault: A table or boolean dir.x errored in vault movement arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault; vault start dir.x reads bad value as 0 and never errors. Check in clips 8865 to 8868.
