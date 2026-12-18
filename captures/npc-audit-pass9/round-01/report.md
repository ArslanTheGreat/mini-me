# NPC audit pass 9 round 01 - People.build keeps the caller cfg

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build rewrote the caller's cfg table (`cfg.id = idText`, `cfg.accent = nil`, `cfg.hair = nil`, then `cfg.accent = ...`), so a shared folk config lost its original id and face colours after one build.
- **Fix:** People.build now keeps trimmed id, accent and hair in locals and never writes back into cfg; model name, PersonId and PersonName still use the trimmed id, and faceOn still gets the resolved accent and hair.
- **Proof method:** `scripts/test/test_npc_pass9_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map People copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `a2b69a1c`
- **Test:** `scripts/test/test_npc_pass9_round01.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
