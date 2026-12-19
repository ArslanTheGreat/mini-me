# Pickaxe audit pass 40 round 10 (TEST ONLY)

- Round: 10 of 20
- Title: MineLifeClient.hookTool refuses a non-Instance tool
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: hookTool called tool:IsA and indexed hooked on a non-Instance tool.
- Fix: hookTool returns early when tool is not an Instance.
- New in pass 40: pass 36 round 4 guarded ToolInput.hookTool; MineLifeClient.hookTool was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round10.py`
- Commit: `cd9c3f3e`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
