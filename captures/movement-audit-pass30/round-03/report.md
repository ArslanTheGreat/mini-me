# Movement audit pass 30 round 03 (TEST ONLY)

Fix commit: 0595061c

Round 03: SprintStamina.reset returns a non-table state unchanged instead of indexing a number. Fault: a number or string state errored on state.value. Fix: reset checks type(state) ~= table and returns the state unchanged. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn and sprint bar reset; a bad state probe does not error. Check sprint in clips 8865 to 8868.
