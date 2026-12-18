# Movement audit pass 32 round 04 (TEST ONLY)

Fix commit: 98c486c5

Round 04: MovePose.step - MovePose.step resets a corrupted state.direction to forward. Fault: A non-string or unknown stored direction was published as outDirection and looked up in ANGLES. Fix: step resets a non-string or unknown state.direction to forward before the angle row lookup. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe left and right; an unknown stored direction reads forward. Check stride and planted feet in clips 8865 to 8868.
