# Movement audit pass 48 round 17 (TEST ONLY)

Fix commit: 647c98ddd

Round 17: PlayerMoves.stepSprint vault dir - PlayerMoves.stepSprint used a truthy parkour.dir in moveInput and indexed parkour.dir.x and .z; a corrupt non-table vault direction errored. PlayerMoves.stepSprint now requires type(parkour.dir) == "table" before copying the vault direction into moveInput. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
