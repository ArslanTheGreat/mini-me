# Pickaxe audit pass 40 round 16 (TEST ONLY)

- Round: 16 of 20
- Title: PickaxeJuiceClient.pickNow refuses a non-Instance player
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: pickNow called player:GetAttribute on a non-Instance player in the BETA_Pick fallback.
- Fix: pickNow returns nil for a non-Instance player before the fallback attribute read.
- New in pass 40: pass 34 round 14 guarded pickNow's character; the player fallback was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau, projects/hidden-gems/Client/PickaxeJuiceClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round16.py`
- Commit: `e8de7bd0`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
