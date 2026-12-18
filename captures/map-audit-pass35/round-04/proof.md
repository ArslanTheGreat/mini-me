# Map audit pass 35 round 04 / world pass 16 folded (TEST ONLY)

- **Fault:** DeepWell.state returns state for a bad player and can call walletShards on it, so a non-Instance reaches the wallet path.
- **Fix:** `DeepWell.state` now returns the zero state unless player is an Instance before reading `profiles[player]`.
- **Focused test:** `test_map_pass35_round4` failed first then 1 test OK; proof `captures/map-audit-pass35/round-04/proof.md`.
- **World pass 16 fold:** World pass 16 round 5 folded into this combined pass 35 round 4.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
