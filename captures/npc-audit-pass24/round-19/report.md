# NPC audit pass 24 round 19 - DeepWell.pulse bump guards the PulseFrom and PulseTo writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse bump wrote the PulseFrom and PulseTo attributes raw, so a failed pulse attribute write could error the pulse.
- **Fix:** DeepWell.pulse bump wraps the PulseFrom and PulseTo attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round19.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
