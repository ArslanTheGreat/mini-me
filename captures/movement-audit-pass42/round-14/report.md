# Movement audit pass 42 round 14 (TEST ONLY)

Fix commit: 44d0bb5d

Round 14: MovePoseRunner.watchPlayer HG_AttachCount. watchPlayer guards HG_AttachCount attribute type before tonumber. Fault: A table or boolean HG_AttachCount attribute errored inside tonumber on character respawn. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn and body rebuild; attach counter reads bad attribute as 0 and never errors. Check in clips 8865 to 8868.
