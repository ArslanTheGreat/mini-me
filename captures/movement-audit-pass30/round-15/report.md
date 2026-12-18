# Movement audit pass 30 round 15 (TEST ONLY)

Fix commit: 3aee71c4

Round 15: FootDust.canStep clears a NaN or infinite speed to 0 so a corrupt velocity cannot fire a step. Fault: an infinite speed met the step threshold and fired a phantom footstep and dust puff. Fix: canStep normalizes speed with tonumber and finite checks before the minStepSpeed compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and stop; an infinite velocity probe fires no footstep. Check planted feet in clips 8865 to 8868.
