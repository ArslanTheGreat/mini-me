# NPC pass 65 round 07

## Fault
TalkBox must not use old geometry or HudLayout hint geometry.

## Fix
TalkBox uses live published banner attrs and live travel label rect only; no HudLayout.hintBanner or geometry fallback.

TEST ONLY, 0 Studio Play frames.
