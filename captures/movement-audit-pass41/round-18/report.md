# Movement audit pass 41 round 18 (TEST ONLY)

Fix commit: 8ce7b55a

Round 18: PlayerMoves vault start dir.z. stepSprint guards vault start dir.z type and finiteness before store. Fault: A table or boolean dir.z errored in vault movement arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault; vault start dir.z reads bad value as -1 and never errors. Check in clips 8865 to 8868.
