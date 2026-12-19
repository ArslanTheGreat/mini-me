# Movement audit pass 32 round 07 (TEST ONLY)

Fix commit: a8c6af24

Round 07: SprintStamina.step - SprintStamina.step clamps a negative stored pause to 0. Fault: A finite negative stored pause delayed the refill for the whole negative time. Fix: step clamps a negative stored state.pause to 0 before adding dt. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint, stop and refill; a negative pause probe refills after 0.6 s. Check stride in clips 8865 to 8868.
