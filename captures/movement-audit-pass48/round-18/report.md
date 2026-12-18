# Movement audit pass 48 round 18 (TEST ONLY)

Fix commit: 952cd6962

Round 18: MoveFeel.armFrame - MoveFeel.armFrame read player.Character and character.Parent without checking character was an Instance; a non-Instance truthy value errored before the health checks. MoveFeel.armFrame now clears a non-Instance player.Character to nil before the Parent and FindFirstChild checks. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
