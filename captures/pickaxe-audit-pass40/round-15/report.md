# Pickaxe audit pass 40 round 15 (TEST ONLY)

- Round: 15 of 20
- Title: ToolOwn.pickaxeCurrent refuses a non-Instance player
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: pickaxeCurrent called player:GetAttribute on a non-Instance player.
- Fix: pickaxeCurrent returns false for a non-Instance player before the tier read.
- New in pass 40: pass 28 round 20 guarded wantedIds' player; pickaxeCurrent was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/server/ToolOwn.luau, projects/hidden-gems/Server/ToolOwn.luau
- Test: `scripts/test/test_pickaxe_pass40_round15.py`
- Commit: `46898419`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
