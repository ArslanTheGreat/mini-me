# Map audit pass 35 proofs (combined map + world pass 16, TEST ONLY)

Pass 35 is 20 fresh map/world rounds on current main after pass 34, merged with the world walk-around lane. World pass 16 was open with only round 1 landed (`03fc3de8a`/`1c968e68f`, `WalletLogic.balance`); its remaining rounds 2-20 are folded into pass 35 rounds 1-19, and pass 35 round 20 is the extra combined map/world round. World pass 16 is closed on the repo side in `docs/WORLD-AUDIT-PASS16.md`.

All 20 rounds are source and focused-test proof only. The configured bridge URL does not resolve from this cloud chat and `127.0.0.1:8787` is connection refused, so no Studio Play bridge or PC is reachable and no real Studio Play frames were taken; **0 Studio Play frames** exist in this pass. Real Studio Play walk-around proof on TahaLaptop is still owed. Lighting stays dim and hazy; no lighting pass was run. HUD, lighting, movement, pickaxe, card, NPC and Boofy read-only files were not touched. The count mirror was left to the board lane.

The world files `DeepWell.luau` and `TravelDoors.luau` stay byte-identical between map and BETA. The two open world stale pins are fixed in their tests without weakening: `test_world_pass7_round12` and `test_world_pass9_round16`. The failing-first log is `failing-first.log`.
