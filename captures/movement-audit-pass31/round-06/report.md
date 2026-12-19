# Movement audit pass 31 round 06 (TEST ONLY)

Fix commit: bb9dd9da

Round 06: SprintStamina.spend rejects non-table state. Fault: A number or string state errored on state.value before the climb and stance drain. Fix: spend checks type(state) ~= table and returns false first. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb, crouch and prone drain the bar; a bad state probe drains nothing. Check stance and climb in clips 8865 to 8868.
