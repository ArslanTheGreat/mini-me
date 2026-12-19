# Pickaxe audit pass 39 round 16 - PickaxeJuice.windowFrames refuses a non-number FOLLOW_FRAMES fallback

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** windowFrames fallback passed a table or boolean FOLLOW_FRAMES to tonumber.
- **Fix:** windowFrames clears a non-number, non-string FOLLOW_FRAMES to nil before the existing fallback line.
- **New vs earlier passes:** Pass 31 guarded raw FOLLOW_FRAME and pass 20 guarded the fallback numeric result; the raw FOLLOW_FRAMES input was unguarded.
- **Renumber note:** Pass 38 already landed on newest main from another lane (commits `8bd2b497`, `9b18ad05`, close `f4977c6b`), so this cycle claimed pass 39 and did not overwrite pass 38.
- **Proof method:** this round's new test failed on the pre-fix source; focused pass 39 after the fix: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass39_round16.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 39 `Ran 20 tests in 0.005s OK`
- **Changed source:** `projects/hidden-gems-beta/src/shared/PickaxeJuice.luau` plus byte-identical map copy under `projects/hidden-gems`.
- **Commit:** `f8b1354d`.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; Forge stat-driven hit unchanged (one hit at contact frame 7 in range by power vs ore need, pick head visual only); locked swing pose values and owner calls untouched; LF kept.
