# Pickaxe audit pass 40 round 09 (TEST ONLY)

- Round: 09 of 20
- Title: MineLifeClient.watchTools refuses a non-Instance player.Character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: watchTools walked a non-Instance player.Character for tools and ChildAdded.
- Fix: watchTools clears a non-Instance player.Character to nil before the missing-body return.
- New in pass 40: pass 15 round 16 guarded watchTools after respawn wait; the character instance type was not guarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round09.py`
- Commit: `cd9c3f3e`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
