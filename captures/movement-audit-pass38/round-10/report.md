# Movement audit pass 38 round 10 (TEST ONLY)

Fix commit: b8813f54

Round 10: PlayerMoves.writeStamina value. writeStamina guards stored stamina.value type before tonumber. Fault: A table or boolean stamina.value errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; stamina write reads a bad stored value as zero and never errors. Check in clips 8865 to 8868.
