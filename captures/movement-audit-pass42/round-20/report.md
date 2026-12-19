# Movement audit pass 42 round 20 (TEST ONLY)

Fix commit: a14aec22

Round 20: FootIK.step stored Weight. FootIK.step guards stored per-leg Weight type before tonumber. Fault: A table or boolean stored per-leg Weight errored inside tonumber in FootIK.step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, jump and land; foot planting reads bad weight as 0 and never errors. Check in clips 8865 to 8868.
