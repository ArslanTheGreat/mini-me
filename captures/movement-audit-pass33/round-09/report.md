# Movement audit pass 33 round 09 (TEST ONLY)

Fix commit: 897647f6

Round 09: SprintWind.follow refuses a non-finite root position before CFrame.lookAt. Fault: sprintWind.follow refuses a non-finite root position before CFrame.lookAt. Fix: sprintWind.follow refuses a non-finite root position before CFrame.lookAt. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with Shift; the few sprint wind air lines stay along the sides and follow the character. Check in clips 8865 to 8868.
