# Map audit pass 22 round 09 (TEST ONLY)

- **Fault:** Gemkin refill: `GemGrowth.refill` loops `p.team` and calls `Growth.level(p, worker.id)` without checking `p` or worker entries, so a bad team errors the refill wait.
- **Fix:** `Growth.refill` now returns the floor wait for a non-table profile and skips non-table worker entries in a table-checked `p.team` loop.
- **Focused test:** `test_map_pass22_round9` failed first then 1 test OK; proof `captures/map-audit-pass22/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
