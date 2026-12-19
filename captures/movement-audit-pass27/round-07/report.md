# Movement audit pass 27 round 07 (TEST ONLY)

Fix commit: c76fb5cd

Round 07: MovePoseRunner.trackFor rejects non-string and unknown clip states. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Idle, walk, run, jump and fall still play one track each; call trackFor with nil, a number, a table or an unknown name and it returns nil without building an Animation.
