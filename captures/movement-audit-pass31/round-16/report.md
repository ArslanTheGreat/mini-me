# Movement audit pass 31 round 16 (TEST ONLY)

Fix commit: 8f3e235f

Round 16: FootDust.landed sanitizes fallHeight. Fault: A string height errored in math.min and a NaN height poisoned every puff and attribute. Fix: landed normalizes fallHeight at entry before the capped and k values. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from height; a bad fall height probe gives a zero-drop landing. Check planted feet and landing in clips 8865 to 8868.
