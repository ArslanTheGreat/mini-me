# Movement audit pass 42 round 16 (TEST ONLY)

Fix commit: a14aec22

Round 16: FootDust.step stored airTime. step guards stored state.airTime type before air branch add. Fault: A table or boolean stored state.airTime errored on the air branch add. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump and fall; foot dust air time reads bad stored value as 0 and never errors. Check in clips 8865 to 8868.
