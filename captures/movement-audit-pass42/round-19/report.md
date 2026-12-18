# Movement audit pass 42 round 19 (TEST ONLY)

Fix commit: 44d0bb5d

Round 19: MovePoseRunner.tick HG_DoubleJumpAt. tick guards HG_DoubleJumpAt attribute type before tonumber. Fault: A table or boolean HG_DoubleJumpAt attribute errored inside tonumber in tick. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Double jump and air tuck; bad attribute reads as 0 and never errors. Check in clips 8865 to 8868.
