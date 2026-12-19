# Movement audit pass 31 round 19 (TEST ONLY)

Fix commit: e30e5f38

Round 19: MoveFeel.armFrame sanitizes dt. Fault: A string dt errored in the ease compare and an infinite or negative dt jumped the arm weight. Fix: armFrame normalizes dt to stepDt with tonumber and finite and negative guards, and passes stepDt to MovePose.ease. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arms fade in and out; a bad frame time probe holds the weight. Check stride and reversal in clips 8865 to 8868.
