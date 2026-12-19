# Movement audit pass 35 round 12 (TEST ONLY)

Fix commit: 410f95de

Round 12: Parkour.canVault guards obstacle distance, height and clear operand types before tonumber. Fault: A table or boolean obstacle distance, height or clear errored inside tonumber. Fix: canVault guards obstacle distance, height and clear operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump at a low obstacle; vault rejects bad obstacle operands safely and never errors. Check in clips 8865 to 8868.
