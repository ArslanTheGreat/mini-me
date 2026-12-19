# Movement audit pass 43 round 02 (TEST ONLY)

Fix commit: 44971f97

Round 02: Locomotion.watch Instance guard. Locomotion.watch refuses a non-Instance character before WaitForChild. Fault: A number or string character errored at char:WaitForChild in watch; watch now returns before the wait when char is not an Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stance watch; a bad character event exits watch before WaitForChild. Check in clips 8865 to 8868.
