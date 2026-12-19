# NPC audit pass 48 round 09 - A talk that ends while the guidance card is hidden does not clear the hint.

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A talk that ends while the guidance card is hidden does not clear the hint.
- **Fix:** npcMatches resolves the speaker id without reading FieldGuide or GuideHud, so the server clears the hint for hidden cards too.
- **Proof method:** `scripts/test/test_npc_pass48_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix; the map Guidance keeps its map-specific place block. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass48_round09.py` (fix/tests commit `6d6ab1dae`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass48/focused-pass48.log`)
- **Regression:** all NPC tests passed (`Ran 972 tests in 0.768s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round09_fault (combined baseline 20 tests, 20 failures; assertion missing the pass 48 fix marker)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests in 0.011s OK)
