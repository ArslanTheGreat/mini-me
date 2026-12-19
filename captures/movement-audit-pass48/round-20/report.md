# Movement audit pass 48 round 20 (TEST ONLY)

Fix commit: 13b7bef12

Round 20: GaleWind.play - GaleWind.play read player.Character and called FindFirstChild and FindFirstChildOfClass without checking character was an Instance; a non-Instance truthy value errored. GaleWind.play now clears a non-Instance player.Character to nil before FindFirstChild and FindFirstChildOfClass so a bad body returns false. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
