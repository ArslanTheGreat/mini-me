# Movement audit pass 32 round 20 (TEST ONLY)

Fix commit: 5cf438bf

Round 20: GaleWind.play - GaleWind.play refuses a non-BasePart HumanoidRootPart. Fault: A Folder named HumanoidRootPart passed the truthy root check and started the wind window. Fix: play returns false for a non-BasePart root before stop and the timer. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Cast Long Wind; a Folder root does not start the wind. Check sprint wind and stride in clips 8865 to 8868.
