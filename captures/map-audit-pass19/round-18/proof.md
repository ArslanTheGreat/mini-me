# Map audit pass 19 round 18 (TEST ONLY)

- **Fault:** Guidance QuestPrompt ties NpcTalk's Talk prompt on quest givers.
- **Fix:** QuestPrompt.Priority = 10 is set before parenting (create and reused branches).
- **Focused test:** test_map_pass19_round18: 2 tests OK (map layout guards kept).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
