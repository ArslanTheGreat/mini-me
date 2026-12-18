# Movement audit pass 41 round 09 (TEST ONLY)

Fix commit: f8bde01f

Round 09: FootDust.playStep pitch. playStep guards stored state.pitch type before tonumber. Fault: A table or boolean stored state.pitch errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; step sound pitch reads bad stored pitch as 1 and never errors. Check in clips 8865 to 8868.
