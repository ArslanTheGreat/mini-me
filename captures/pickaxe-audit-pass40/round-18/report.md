# Pickaxe audit pass 40 round 18 (TEST ONLY)

- Round: 18 of 20
- Title: PickaxeJuiceClient.impactFrameFlash refuses a non-Instance state character
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: impactFrameFlash called GetAttribute on a non-Instance state.character.
- Fix: impactFrameFlash clears a non-Instance state.character to nil before reading stage attributes.
- New in pass 40: pass 33 round 5 guarded the raw stage attribute; the state character type was not guarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau, projects/hidden-gems/Client/PickaxeJuiceClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round18.py`
- Commit: `e8de7bd0`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
