# Movement audit pass 43 round 06 (TEST ONLY)

Fix commit: 44971f97

Round 06: FootIK.start foot height. FootIK.start guards foot.Size.Y before the sole thickness write. Fault: A non-number, non-finite or non-positive foot height became a bad sole thickness in FootIK.start; start now guards foot.Size.Y and falls back to twice FootIK.SOLE. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump, landing and stair planting; bad foot height uses the safe sole fallback. Check in clips 8865 to 8868.
