# World audit pass 8 round 17 (TEST ONLY)

Fix commit: 4136b0e9

Round 17: SeamRush.giveHeavyCore checked only that a HumanoidRootPart child existed, so a non-BasePart root reached the CFrame multiply and weld Part0. Added root:IsA("BasePart") to the early return. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run a seam rush, pay it out and take the heavy core; the core follows the character at the expected slow walk speed.
