# Movement audit pass 37 round 03 (TEST ONLY)

Fix commit: 043d17fe

Round 03: MovementClips.choose guards speed type before tonumber. Fault: A table or boolean speed errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; clip playback stays the walk row on a bad speed and never errors. Check in clips 8865 to 8868.
