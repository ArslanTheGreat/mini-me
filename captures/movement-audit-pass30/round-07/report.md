# Movement audit pass 30 round 07 (TEST ONLY)

Fix commit: 0595061c

Round 07: SprintStamina.step sanitizes a corrupted stored state.value and state.pause before use. Fault: a string value errored and a NaN pause or value stayed non-finite. Fix: step normalizes state.value and state.pause with tonumber and finite checks before the sprint branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint to empty and refill; a corrupt stored bar value recovers to zero. Check sprint lean and stride in clips 8865 to 8868.
