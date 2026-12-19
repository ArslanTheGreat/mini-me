# Movement audit pass 30 round 16 (TEST ONLY)

Fix commit: 3aee71c4

Round 16: FootDust.showCrater rejects a non-number, NaN or infinite fallHeight before the minFall compare and size maths. Fault: a NaN or infinite fall height passed the minFall compare and wrote a NaN crater size. Fix: showCrater returns false for a non-number or non-finite fallHeight first. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from height; a corrupt fall height probe shows no crater. Check planted feet and landing in clips 8865 to 8868.
