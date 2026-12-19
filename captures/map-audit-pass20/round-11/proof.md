# Map audit pass 20 round 11 (TEST ONLY)

- **Fault:** Map `DeepWellClient` lacked the ready-toast gate, so the ready toast could draw over an open Deep Well screen or reveal card.
- **Fix:** Map copy now returns from the ready event when `screen.Visible or reveal.Visible`, before bumping `readyToken` (synced with BETA).
- **Focused test:** test_map_pass20_round11: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
