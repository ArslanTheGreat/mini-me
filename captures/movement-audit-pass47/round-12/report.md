# Movement audit pass 47 round 12 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 12: PlayerMoves.probeVault - PlayerMoves.probeVault guards hum, root and character as Instances, then reads root.Position; a Folder root errors before returning no obstacle. PlayerMoves.probeVault now returns nil when root is not a BasePart before reading root.Position. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
