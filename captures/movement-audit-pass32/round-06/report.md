# Movement audit pass 32 round 06 (TEST ONLY)

Fix commit: a8c6af24

Round 06: SprintStamina.step - SprintStamina.step clamps a negative stored value to 0. Fault: A finite negative stored value never refilled past 0 and reported a negative bar. Fix: step clamps a negative stored state.value to 0 after the finite check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and rest; a negative bar probe refills from 0. Check sprint stride and reversal in clips 8865 to 8868.
