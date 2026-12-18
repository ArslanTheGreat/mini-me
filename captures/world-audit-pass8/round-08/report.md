# World audit pass 8 round 08 (TEST ONLY)

Fix commit: 8c6ba337

Round 08: TalkBox.hide guarded its box writes but then read box:SetAttribute unconditionally, so a hide call before the box existed errored. Added an early return when box is nil. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Press E near a villager to open talk, tap outside or press Escape to hide; no Output error appears while the talk screen builds.
