# Movement audit pass 33 round 02 (TEST ONLY)

Fix commit: b23f7509

Round 02: Parkour.step replaces a non-table, corrupt or zero state.dir with the forward fallback. Fault: parkour.step replaces a non-table, corrupt or zero state.dir with the forward fallback. Fix: parkour.step replaces a non-table, corrupt or zero state.dir with the forward fallback. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, slide and wall run after a bad stick vector; movement keeps a forward direction and never stalls. Check in clips 8865 to 8868.
