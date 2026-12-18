# Movement audit pass 30 round 10 (TEST ONLY)

Fix commit: c25cd89b

Round 10: MovePoseRunner.attach requires HumanoidRootPart to be a BasePart before building the runner. Fault: a Folder named HumanoidRootPart passed attach and errored when the turn Attachment was parented to it. Fix: attach refuses a root that is not a BasePart with the no HumanoidRootPart reason. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Spawn with a stock R6 character; a Folder root is refused. Check stride and lean into turn in clips 8865 to 8868.
