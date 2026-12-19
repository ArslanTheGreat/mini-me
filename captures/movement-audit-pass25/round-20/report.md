# Movement audit pass 25 round 20 (TEST ONLY)

Fix commit: f3c774bd

Round 20: PlayerMoves.stepSprint now rejects or clears stale jump intent on early guards. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Press jump just before dying or sitting, then respawn: the next frame does not start a vault or slide jump from the old press.
