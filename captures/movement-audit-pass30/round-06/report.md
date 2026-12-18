# Movement audit pass 30 round 06 (TEST ONLY)

Fix commit: 0595061c

Round 06: MovementClips.choose treats a non-Vector3 wishWorld or facing as zero instead of indexing a number. Fault: a numeric wishWorld or facing errored on wish.World.X. Fix: choose gates wishWorld and facing to userdata or table before reading X and Z. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, strafe and backpedal; bad vector probes read the walk forward clip at 0.6. Check stride and reversal in clips 8865 to 8868.
