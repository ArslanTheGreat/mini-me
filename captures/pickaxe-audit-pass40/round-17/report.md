# Pickaxe audit pass 40 round 17 (TEST ONLY)

- Round: 17 of 20
- Title: PickaxeJuiceClient.hitSound refuses a non-Instance state character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: hitSound called FindFirstChild on a non-Instance state.character.
- Fix: hitSound clears a non-Instance state.character to nil before the root lookup.
- New in pass 40: pass 34 round 20 guarded onImpact's state.character; hitSound was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau, projects/hidden-gems/Client/PickaxeJuiceClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round17.py`
- Commit: `e8de7bd0`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
