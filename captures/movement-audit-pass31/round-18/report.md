# Movement audit pass 31 round 18 (TEST ONLY)

Fix commit: e30e5f38

Round 18: FootIK.targetFor guards non-vector foot. Fault: A nil, number or string foot errored on foot.X instead of returning a target. Fix: targetFor sets a non-userdata and non-table foot to Vector3.zero before reading X, Y and Z; the pinned coordinate line stays. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on stairs and flat ground; a bad foot probe targets the origin. Check planted feet in clips 8865 to 8868.
