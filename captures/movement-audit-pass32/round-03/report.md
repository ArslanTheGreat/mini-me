# Movement audit pass 32 round 03 (TEST ONLY)

Fix commit: 98c486c5

Round 03: MovePose.step - MovePose.step returns a non-table state unchanged. Fault: A non-table state errored on state.yaw at step entry. Fix: step returns a non-table state unchanged before reading or writing any field. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn and move; a bad state probe returns without erroring. Check reversal in clips 8865 to 8868.
