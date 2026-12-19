# Movement audit pass 37 round 10 (TEST ONLY)

Fix commit: 043d17fe

Round 10: Parkour.step guards stored climbTop and climbDistance types before tonumber. Fault: A table or boolean stored state.climbTop or state.climbDistance errored inside tonumber in mantle. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb and mantle; stored climb top and distance fall back to zero on bad types and never error. Check in clips 8865 to 8868.
