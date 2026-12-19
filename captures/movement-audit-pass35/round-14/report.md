# Movement audit pass 35 round 14 (TEST ONLY)

Fix commit: 410f95de

Round 14: Parkour.step guards input.fallSpeed type before tonumber. Fault: A table or boolean input.fallSpeed errored inside tonumber. Fix: step guards input.fallSpeed type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump and land from a fall; roll does not start on a bad fall speed and never errors. Check in clips 8865 to 8868.
