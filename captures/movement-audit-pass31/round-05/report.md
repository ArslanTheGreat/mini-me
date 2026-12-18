# Movement audit pass 31 round 05 (TEST ONLY)

Fix commit: bb9dd9da

Round 05: SprintStamina.step rejects non-table state. Fault: A number or string state errored on state.value before any sprint decision. Fix: step checks type(state) ~= table and returns false first. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint to empty and refill; a bad state probe refuses sprint safely. Check sprint lean and stride in clips 8865 to 8868.
