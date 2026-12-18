# Pickaxe audit pass 40 round 06 (TEST ONLY)

- Round: 06 of 20
- Title: MineLifeClient.seamAhead refuses a non-Instance player.Character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: seamAhead called ch:FindFirstChild on a non-Instance player.Character.
- Fix: seamAhead clears a non-Instance player.Character to nil before the root lookup.
- New in pass 40: pass 24 round 7 guarded a non-BasePart root; the character instance type was not guarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round06.py`
- Commit: `cd9c3f3e`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
