# Movement audit pass 33 round 05 (TEST ONLY)

Fix commit: 897647f6

Round 05: FootDust.step treats an infinite Humanoid Health as dead. Fault: footDust.step treats an infinite Humanoid Health as dead. Fix: footDust.step treats an infinite Humanoid Health as dead. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Kill and respawn the character; foot puffs and step sounds stop at death and resume after respawn. Check in clips 8865 to 8868.
