# Pickaxe audit pass 40 round 07 (TEST ONLY)

- Round: 07 of 20
- Title: MineLifeClient.startStrike refuses a non-Instance player.Character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: startStrike walked a non-Instance player.Character for a Humanoid.
- Fix: startStrike clears a non-Instance player.Character to nil before the Humanoid lookup.
- New in pass 40: pass 39 round 2 guarded MineLife.hurt's player and pass 40 round 5 toolOnCharacter; startStrike was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round07.py`
- Commit: `cd9c3f3e`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
