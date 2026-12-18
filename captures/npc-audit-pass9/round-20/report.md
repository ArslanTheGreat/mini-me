# NPC audit pass 9 round 20 - DeepWell.cheer ignores a stale or destroyed girl model

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.cheer set CheerUntil on any truthy DeepWell.girls entry, so a destroyed or stale girl model was written after a rebuild.
- **Fix:** require model and model.Parent before setting CheerUntil.
- **Proof method:** `scripts/test/test_npc_pass9_round20.py` failed on the pre-fix tree and passed after the fix. DeepWell copies are byte-identical; Guidance edits keep the existing map-specific branches. This is code/test proof, not Play proof.
- **Fix commit:** `2b79117e`
- **Test:** `scripts/test/test_npc_pass9_round20.py`
