# Movement audit pass 37 round 11 (TEST ONLY)

Fix commit: 043d17fe

Round 11: MoveClip.pose guards p type before tonumber. Fault: A table or boolean phase p errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, crouch and prone; pose phase falls back to zero on bad p and never errors. Check in clips 8865 to 8868.
