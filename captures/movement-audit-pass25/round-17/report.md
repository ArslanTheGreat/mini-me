# Movement audit pass 25 round 17 (TEST ONLY)

Fix commit: f3c774bd

Round 17: MoveStride.publish now rejects or clears stale stride proof attributes when inactive. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and stop, jump, die, crouch or teleport: after the stop HG_StrideActive is false and separation, cadence and speed read 0.
