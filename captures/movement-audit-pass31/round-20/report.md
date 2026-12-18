# Movement audit pass 31 round 20 (TEST ONLY)

Fix commit: e30e5f38

Round 20: SprintWind.buildHost requires BasePart root. Fault: A Folder named HumanoidRootPart passed the truthy check and errored on root.CFrame. Fix: buildHost refuses a root that is not a BasePart before host creation and owner assignment. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst and Gale; a Folder root builds no host. Check sprint wind and stride in clips 8865 to 8868.
