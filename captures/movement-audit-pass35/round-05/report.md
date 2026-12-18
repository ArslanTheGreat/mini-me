# Movement audit pass 35 round 05 (TEST ONLY)

Fix commit: 1d270999

Round 05: MovePose.footAt guards q type before tonumber. Fault: A table or boolean gait phase q errored inside tonumber. Fix: footAt guards q type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; foot offset stays at the cycle start and never errors. Check in clips 8865 to 8868.
