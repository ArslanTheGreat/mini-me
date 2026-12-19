# Movement audit pass 31 round 13 (TEST ONLY)

Fix commit: 8f3e235f

Round 13: MovePoseRunner.stepLiftTarget sanitizes speed. Fault: A string speed errored on the compare and an infinite speed passed the quiet gate into the step-lift rays. Fix: stepLiftTarget normalizes speed with tonumber and finite checks before the quiet compare, keeping 735 lines. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk up a low step; a bad speed probe gives no lift. Check knee lift and planted feet in clips 8865 to 8868.
