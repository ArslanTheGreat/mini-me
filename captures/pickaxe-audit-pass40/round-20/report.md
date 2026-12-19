# Pickaxe audit pass 40 round 20 (TEST ONLY)

- Round: 20 of 20
- Title: ToolUse.onUse refuses a non-Instance player
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: onUse read player.Name on a non-Instance player before any guard.
- Fix: onUse returns early when player is not an Instance.
- New in pass 40: pass 39 round 12 guarded onUse's character; the player itself was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/server/ToolUse.luau, projects/hidden-gems/Server/ToolUse.luau
- Test: `scripts/test/test_pickaxe_pass40_round20.py`
- Commit: `e8de7bd0`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
