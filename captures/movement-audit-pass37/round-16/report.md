# Movement audit pass 37 round 16 (TEST ONLY)

Fix commit: e3835f1c

Round 16: FootDust.playStep sanitizes the stored SoundPlays attribute before incrementing it. Fault: A table or boolean SoundPlays attribute errored in addition. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; step sound counter reads a bad SoundPlays attribute as zero and never errors. Check in clips 8865 to 8868.
