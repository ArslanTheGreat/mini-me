# Movement audit pass 30 round 19 (TEST ONLY)

Fix commit: 3aee71c4

Round 19: FootIK.step returns false for a non-table state instead of indexing state.root. Fault: a non-table state errored on state.root instead of skipping the foot. Fix: step checks type(state) ~= table and returns false first. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on stairs and flat ground; a bad state probe skips the foot. Check planted feet in clips 8865 to 8868.
