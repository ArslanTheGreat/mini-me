# Movement audit pass 29 round 16 (TEST ONLY)

Fix commit: 167a1e5b

Round 16: build adds root:IsA("BasePart") to the humanoid and root refusal. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Spawn with a stock R6 character: walk speed and state publish; a Folder named HumanoidRootPart is rejected. Check stride and lean in clips 8865 to 8868.
