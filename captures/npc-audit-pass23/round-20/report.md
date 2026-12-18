# NPC audit pass 23 round 20 - DeepWell.pulse guards the portal and face lookups inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse called workspace FindFirstChild and portal and face FindFirstChild raw, so a failed portal lookup could error the pulse.
- **Fix:** DeepWell.pulse wraps the portal, face, beam and PortalGlow lookups inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round20.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
