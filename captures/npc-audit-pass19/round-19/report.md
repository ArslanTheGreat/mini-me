# NPC audit pass 19 round 19 - DeepWell.pulse guards the beam IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse called beam:IsA("BasePart") raw, so a malformed portal beam errored the pulse.
- **Fix:** Call beam:IsA inside pcall and bump the beam only on a validated BasePart.
- **Proof method:** `scripts/test/test_npc_pass19_round19.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round19.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
