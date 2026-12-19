# Movement audit pass 31 round 10 (TEST ONLY)

Fix commit: eaffcced

Round 10: Parkour.step sanitizes dash uses. Fault: A string dash count errored on the compare and a NaN count allowed endless dashes. Fix: step normalizes state.uses with tonumber and finite, negative and floor guards. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Dash twice and land to reset the count; a corrupt count recovers to two. Check reversal and dash in clips 8865 to 8868.
