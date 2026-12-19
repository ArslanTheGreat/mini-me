# Movement audit pass 46 round 14 (TEST ONLY)

Fix commit: 24fb516fd

Round 14: PlayerMoves.paramsFor - PlayerMoves.paramsFor stores a non-Instance character in RaycastParams.FilterDescendantsInstances; it now normalizes a non-Instance character to nil and uses an empty filter when character is nil. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
