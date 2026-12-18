# Movement audit pass 31 round 07 (TEST ONLY)

Fix commit: eaffcced

Round 07: SprintStamina.step sanitizes exhausted flag. Fault: A string or number exhausted value stayed truthy and blocked sprint until a full refill. Fix: step checks type(state.exhausted) ~= boolean and sets it to false before the sprint gate. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint after a corrupt bar flag; the flag recovers to false. Check sprint lean and stride in clips 8865 to 8868.
