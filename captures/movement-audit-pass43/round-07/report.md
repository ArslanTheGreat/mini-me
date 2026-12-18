# Movement audit pass 43 round 07 (TEST ONLY)

Fix commit: 44971f97

Round 07: FootDust.puff position. FootDust.puff refuses non-finite position components before CFrame.new. Fault: A table or boolean position or a NaN component could reach CFrame.new in puff; puff now checks the position type and normalizes finite X, Y, Z before the frame write. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and landing dust; a bad puff position exits before the frame write. Check in clips 8865 to 8868.
