# Movement audit pass 42 round 17 (TEST ONLY)

Fix commit: a14aec22

Round 17: MoveFeel.armFrame dt. armFrame guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber in armFrame. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arms; arm fade reads bad dt as default 1/60 and never errors. Check in clips 8865 to 8868.
