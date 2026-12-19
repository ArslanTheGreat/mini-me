# Map audit pass 20 round 08 (TEST ONLY)

- **Fault:** Map `DeepWellClient` drifted behind BETA: no `viewportH` short layout for the banner, reveal card or bulk summary, so a 320 x 568 phone or short window clipped the panel.
- **Fix:** Synced the map copy to BETA's responsive layout: `viewportH`, `short = viewportH() < 520` banner and card layouts, and viewport-height summary sizing.
- **Focused test:** test_map_pass20_round8: 2 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
