# Pickaxe audit pass 40 round 11 (TEST ONLY)

- Round: 11 of 20
- Title: PickaxeSwing.toolOf refuses a non-Instance character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: ToolOf called character:GetChildren on a non-Instance character.
- Fix: toolOf returns nil when character is not an Instance.
- New in pass 40: pass 26 round 6 guarded PickaxeSwing.playR6's character; toolOf was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/shared/PickaxeSwing.luau, projects/hidden-gems/Shared/PickaxeSwing.luau
- Test: `scripts/test/test_pickaxe_pass40_round11.py`
- Commit: `cc66e1a4`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
