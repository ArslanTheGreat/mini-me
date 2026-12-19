# Map audit pass 22 round 18 (TEST ONLY)

- **Fault:** Ore damage: `HG_OreDamage` treats any child named `Chunk` or `Rubble` as a BasePart, reading `.Transparency` on folders or models and erroring the damage refresh.
- **Fix:** `rubbleOf`, `hideChunkAndRubble`, `dropChunk` and `apply` now require `Chunk`/`Rubble` to be BaseParts and `apply` reads a local checked chunk.
- **Focused test:** `test_map_pass22_round18` failed first then 1 test OK; proof `captures/map-audit-pass22/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
