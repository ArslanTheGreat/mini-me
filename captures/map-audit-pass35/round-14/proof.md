# Map audit pass 35 round 14 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.joinSource calls GetJoinData on a non-Instance player, so bad input errors the arrival source read.
- **Fix:** `TravelDoors.joinSource` now returns `0, ""` unless player is an Instance before reading join data.
- **Focused test:** `test_map_pass35_round14` failed first then 1 test OK; proof `captures/map-audit-pass35/round-14/proof.md`.
- **World pass 16 fold:** World pass 16 round 15 folded into this combined pass 35 round 14.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
