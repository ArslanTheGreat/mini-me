# World audit pass 8 round 13 (TEST ONLY)

Fix commit: 469715c6

Round 13: FindGround.start had no started guard, so a second call destroyed and rebuilt HG_FindGround with duplicate steps and lips. Added a started local, an early return and started = true after the build so a failure remains retryable. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run the server and confirm each find plinth has one step and two lips, with the Output line showing the expected find plinth count.
