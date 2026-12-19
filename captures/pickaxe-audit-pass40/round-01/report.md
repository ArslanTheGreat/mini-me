# Pickaxe audit pass 40 round 01 (TEST ONLY)

- Round: 01 of 20
- Title: MineLifeClient.bindHintCamera refuses a non-Instance CurrentCamera
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: bindHintCamera read workspace.CurrentCamera and called GetPropertyChangedSignal on a non-Instance value.
- Fix: bindHintCamera clears a non-Instance CurrentCamera to nil before the equality check and viewport signal.
- New in pass 40: pass 36 round 2 guarded PickaxeJuiceClient banner camera reads; MineLifeClient's hint camera was not guarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/MineLifeClient.luau, projects/hidden-gems/Client/MineLifeClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round01.py`
- Commit: `6b36a7f2`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
