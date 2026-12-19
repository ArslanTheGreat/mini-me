# Movement audit pass 43 round 18 (TEST ONLY)

Fix commit: c18597ec

Round 18: SprintWind velocity components. SprintWind.movementDirection guards velocity X and Z types before the magnitude check. Fault: Non-number velocity X or Z values reached the finite compare in movementDirection; movementDirection now normalizes both velocity components before the magnitude check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint wind and Gale; bad velocity components read as 0 before the magnitude check. Check in clips 8865 to 8868.
