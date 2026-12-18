# Movement audit pass 31 round 17 (TEST ONLY)

Fix commit: e30e5f38

Round 17: FootDust.showCrater sanitizes foot point. Fault: A bad foot errored on foot.X or wrote non-finite offset attributes. Fix: showCrater reads fvx, fvy, fvz only from a userdata or table foot and resets non-finite components to 0, then builds the offset from that vector. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from height; a bad foot probe writes zero offset. Check planted feet and landing in clips 8865 to 8868.
