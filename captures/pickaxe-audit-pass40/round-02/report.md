# Pickaxe audit pass 40 round 02 (TEST ONLY)

- Round: 02 of 20
- Title: MineLifeClient.screenWidth refuses a non-Instance CurrentCamera
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: screenWidth read camera.ViewportSize.X on a non-Instance CurrentCamera.
- Fix: screenWidth clears a non-Instance CurrentCamera to nil before the viewport width read.
- New in pass 40: pass 36 round 2 guarded PickaxeJuiceClient banner camera; MineLifeClient.screenWidth was not guarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round02.py`
- Commit: `cd9c3f3e`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
