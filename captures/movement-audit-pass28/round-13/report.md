# Movement audit pass 28 round 13 (TEST ONLY)

Fix commit: 413d4e4b

Round 13: playStep floors state.pitch after the pinned modulo step and before indexing pitches. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint step sounds: pitch cycles through the configured list; a fractional pitch probe still plays at a valid pitch. Check stride and foot contacts in MP4 clips 8865 to 8868.
