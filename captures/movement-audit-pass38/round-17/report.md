# Movement audit pass 38 round 17 (TEST ONLY)

Fix commit: 79890cf2

Round 17: Parkour.step vault height. step guards input.obstacle.height type before tonumber at vault start. Fault: A table or boolean input.obstacle.height errored inside tonumber at vault start. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault; step reads a bad obstacle height as default rise and never errors. Check in clips 8865 to 8868.
