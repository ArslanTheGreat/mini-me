# Map audit pass 35 round 18 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.nextToken indexes tokens with a bad player and returns a count, so bad input enters the token table.
- **Fix:** `TravelDoors.nextToken` now returns 0 unless player is an Instance before writing `tokens[player]`.
- **Focused test:** `test_map_pass35_round18` failed first then 1 test OK; proof `captures/map-audit-pass35/round-18/proof.md`.
- **World pass 16 fold:** World pass 16 round 19 folded into this combined pass 35 round 18.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
