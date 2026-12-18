# Movement audit pass 25 round 08 (TEST ONLY)

Fix commit: 529fdddc

Round 08: MoveFeel.forgetCharacter now rejects or clears stale arm attributes on drop. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Die, sit or enter PlatformStand while sprinting: HG_RunArmsWeight and the four arm angles read 0 on the old body.
