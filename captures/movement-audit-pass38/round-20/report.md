# Movement audit pass 38 round 20 (TEST ONLY)

Fix commit: 79890cf2

Round 20: FootDust.stopStepSounds token. stopStepSounds guards stored state.soundToken type before tonumber. Fault: A table or boolean stored state.soundToken errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and land; step sound stop reads bad stored token as zero and increments once. Check in clips 8865 to 8868.
