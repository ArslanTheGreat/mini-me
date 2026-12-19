# Pickaxe audit pass 40 round 13 (TEST ONLY)

- Round: 13 of 20
- Title: PickaxeSwing.r6JointOf refuses a non-Instance character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: r6JointOf called character:GetDescendants on a non-Instance character.
- Fix: r6JointOf returns nil when character is not an Instance.
- New in pass 40: pass 26 round 6 guarded playR6's character; r6JointOf was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/shared/PickaxeSwing.luau, projects/hidden-gems/Shared/PickaxeSwing.luau
- Test: `scripts/test/test_pickaxe_pass40_round13.py`
- Commit: `cc66e1a4`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
