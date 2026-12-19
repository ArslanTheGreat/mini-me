# Movement audit pass 30 round 08 (TEST ONLY)

Fix commit: 0595061c

Round 08: SprintStamina.spend sanitizes a corrupted stored state.value before draining. Fault: a string or NaN stored value errored or corrupted the climb and stance drain. Fix: spend normalizes state.value with tonumber and finite checks and clears negatives to 0. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb, crouch and prone drain the bar; a corrupt stored value is a safe empty bar. Check stance and climb in clips 8865 to 8868.
