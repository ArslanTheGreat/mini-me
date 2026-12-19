# Map audit pass 24 round 14 (TEST ONLY)

- **Fault:** Gemkin mining: `GemkinMine.swing` reads raw `G.tierReference`, `G.luckK` and `ctx.worked`, so a missing config or non-table ctx errors a swing.
- **Fix:** `GemkinMine.swing` now uses a table ctx, table tierReference and luckK fallbacks, and passes ctxTable to bonus and endurance.
- **Focused test:** `test_map_pass24_round14` failed first then 1 test OK; proof `captures/map-audit-pass24/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
