# Movement audit pass 48 round 07 (TEST ONLY)

Fix commit: 3e7fd284b

Round 07: FootDust.landed - FootDust.landed read player.Character and called FindFirstChild without checking the character was an Instance; a non-Instance truthy value errored on landing. FootDust.landed now clears a non-Instance player.Character to nil before FindFirstChild so a bad character returns safely. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
