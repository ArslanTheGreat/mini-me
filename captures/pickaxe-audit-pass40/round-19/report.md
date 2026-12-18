# Pickaxe audit pass 40 round 19 (TEST ONLY)

- Round: 19 of 20
- Title: PickaxeJuiceClient.onImpact clears a non-Instance seam
- Result: TEST ONLY, 0 done, 0 Studio Play frames
- Fault: onImpact called seam:GetAttribute on a seam from seamNear that was not an Instance.
- Fix: onImpact clears a non-Instance seam to nil before MineStr and LastHitPoints reads.
- New in pass 40: pass 40 round 18 guarded state.character in impactFrameFlash; the seam value was still unguarded.
- Sources (BETA and map copy, byte-identical): projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau, projects/hidden-gems/Client/PickaxeJuiceClient.luau
- Test: `scripts/test/test_pickaxe_pass40_round19.py`
- Commit: `e8de7bd0`

No Studio Play comparison was made. Studio is not reachable from this cloud chat.
The swing pose values and the Forge stat-driven hit design are unchanged: the swing is visual only,
one hit lands at contact frame 7 when in range and the pick power meets the ore need, and the pick
head position stays visual only. No save and no publish.
