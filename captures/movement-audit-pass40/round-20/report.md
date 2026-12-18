# Movement audit pass 40 round 20 (TEST ONLY)

Fix commit: 8ce7b55a

Round 20: PlayerMoves.writeStamina boolean flags. writeStamina guards exhausted and sprinting flag types before compare and SetAttribute. Fault: A table or boolean mismatch on stamina flags reached SetAttribute. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; stamina flags reset to false before attribute writes and never error. Check in clips 8865 to 8868.
