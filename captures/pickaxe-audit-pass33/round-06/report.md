# Pickaxe audit pass 33 round 6 - ToolInput.useTool cooldown spent before remote check

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolInput.useTool cooldown spent before remote check fault exposed on the pickaxe path.
- **Fix:** useTool resolves a valid HG_ToolUse RemoteEvent before ready(id, tool) spends the local cooldown; a missing or non-RemoteEvent remote returns early.
- **New vs earlier passes:** Pass 19 guarded the use remote lookup; the cooldown was still spent before the remote type was checked.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 33 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass33_round06.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 33 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `291bf8d6` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
