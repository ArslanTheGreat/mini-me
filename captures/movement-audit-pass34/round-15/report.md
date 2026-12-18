# Movement audit pass 34 round 15 (TEST ONLY)

Fix commit: cbb88707

Round 15: PlayerMoves.probeVault - PlayerMoves.probeVault refuses a non-finite root position. Fault: A NaN or infinite root position reached workspace:Raycast. Fix: probeVault checks finiteVector(root.Position) before the first ray. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
