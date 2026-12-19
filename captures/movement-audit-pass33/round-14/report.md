# Movement audit pass 33 round 14 (TEST ONLY)

Fix commit: 77103df9

Round 14: MovePose.roundProof treats a non-number or non-string value as 0 before tonumber. Fault: movePose.roundProof treats a non-number or non-string value as 0 before tonumber. Fix: movePose.roundProof treats a non-number or non-string value as 0 before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn and move through walk, sprint and slide poses; published pose attributes stay finite and rounded. Check in clips 8865 to 8868.
