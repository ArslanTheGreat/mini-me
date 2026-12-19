# Movement audit pass 26 round 09 (TEST ONLY)

Fix commit: c65849e5

Round 09: SprintWind.movementDirection rejects non-finite velocity and look. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst and Long Wind: the wind host still follows travel and the facing fallback; probe NaN or inf velocity and look and the host CFrame stays finite facing forward.
