# Map audit pass 35 round 10 / world pass 16 folded (TEST ONLY)

- **Fault:** DeepWell.buildGirl reads id on a bad girl table, so a bad entry errors the Deep Well girl build.
- **Fix:** `DeepWell.buildGirl` now returns nil unless girl is a table with a string id before reading `GIRL_LOOK[girl.id]`.
- **Focused test:** `test_map_pass35_round10` failed first then 1 test OK; proof `captures/map-audit-pass35/round-10/proof.md`.
- **World pass 16 fold:** World pass 16 round 11 folded into this combined pass 35 round 10.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
