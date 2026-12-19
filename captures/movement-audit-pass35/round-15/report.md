# Movement audit pass 35 round 15 (TEST ONLY)

Fix commit: 410f95de

Round 15: Parkour.step guards stored cooldown entry type before tonumber. Fault: A table or boolean stored cooldown entry errored inside tonumber. Fix: step guards stored cooldown entry type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Slide, roll, dash and wall run; cooldowns reset safely and never error. Check in clips 8865 to 8868.
