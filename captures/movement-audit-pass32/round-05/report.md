# Movement audit pass 32 round 05 (TEST ONLY)

Fix commit: a8c6af24

Round 05: MoveClip.phaseStep - MoveClip.phaseStep clamps a negative speed to 0. Fault: A finite negative speed moved the clip phase backwards while MovementClips carries the backward sign separately. Fix: phaseStep clamps v below 0 to 0 before the phase step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk backward and forward; the clip phase only advances on a negative speed probe. Check reversal in clips 8865 to 8868.
