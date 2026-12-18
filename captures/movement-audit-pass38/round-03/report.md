# Movement audit pass 38 round 03 (TEST ONLY)

Fix commit: 79890cf2

Round 03: FootDust.showCrater position and normal. showCrater guards position and normal component types before the finite checks. Fault: A table or boolean position or normal component errored in math.abs. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fall and land hard; crater uses safe zero position and normal on bad types and never errors. Check in clips 8865 to 8868.
