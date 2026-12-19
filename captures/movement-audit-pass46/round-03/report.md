# Movement audit pass 46 round 03 (TEST ONLY)

Fix commit: 24fb516fd

Round 03: PlayerMoves.writeAttributes - PlayerMoves.writeAttributes indexes hum.WalkSpeed without checking hum Instance; it now returns before speed normalization and the WalkSpeed write when typeof(hum) is not Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
