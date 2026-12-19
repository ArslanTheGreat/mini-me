# Movement audit pass 41 round 14 (TEST ONLY)

Fix commit: 8ce7b55a

Round 14: PlayerMoves.writeAttributes speed. writeAttributes guards speed type before compare and WalkSpeed write. Fault: A table or boolean speed errored in compare or WalkSpeed write. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; speed write reads bad speed as 0 and never errors. Check in clips 8865 to 8868.
