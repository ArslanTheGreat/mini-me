# Movement audit pass 25 round 16 (TEST ONLY)

Fix commit: 529fdddc

Round 16: Locomotion.pick now rejects or clears climb and swim read idle. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb a wall and swim: HG_MoveState stays idle; ground walk, run, jump and fall states are unchanged.
