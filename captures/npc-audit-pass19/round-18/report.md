# NPC audit pass 19 round 18 - DeepWell.pulse bump helper guards the part IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse bump called part:IsA("BasePart") raw, so a malformed portal part errored the pulse.
- **Fix:** Call part:IsA inside pcall inside the bump helper and set the pulse attributes only on a BasePart.
- **Proof method:** `scripts/test/test_npc_pass19_round18.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round18.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
