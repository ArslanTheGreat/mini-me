# Movement audit pass 43 round 20 (TEST ONLY)

Fix commit: c18597ec

Round 20: SprintBar fallback. SprintBar.finiteNumber guards a non-number or non-finite fallback. Fault: A non-number or non-finite fallback passed to finiteNumber was returned unchanged; finiteNumber now normalizes fallback to 0 before returning it. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and boost stamina bar; bad fallback values become 0. Check in clips 8865 to 8868.
