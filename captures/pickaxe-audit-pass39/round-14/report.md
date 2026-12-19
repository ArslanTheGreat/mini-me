# Pickaxe audit pass 39 round 14 - OreNodes.letter refuses an empty LETTERS list

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** OreNodes.letter computed a modulus by #letters when LETTERS was an empty table.
- **Fix:** letter returns I when #letters < 1 before the modulus.
- **New vs earlier passes:** Pass 38 round 13 guarded a non-table LETTERS list; an empty table still became a zero modulus.
- **Renumber note:** Pass 38 already landed on newest main from another lane (commits `8bd2b497`, `9b18ad05`, close `f4977c6b`), so this cycle claimed pass 39 and did not overwrite pass 38.
- **Proof method:** this round's new test failed on the pre-fix source; focused pass 39 after the fix: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass39_round14.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 39 `Ran 20 tests in 0.005s OK`
- **Changed source:** `projects/hidden-gems-beta/src/server/OreNodes.luau` plus byte-identical map copy under `projects/hidden-gems`.
- **Commit:** `f8b1354d`.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; Forge stat-driven hit unchanged (one hit at contact frame 7 in range by power vs ore need, pick head visual only); locked swing pose values and owner calls untouched; LF kept.
