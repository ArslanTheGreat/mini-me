# NPC pass 52 round 12

## Fault
PlayerRemoving cleared hold and last line but left HG_TalkUserId behind on the NPC.

## Fix
PlayerRemoving clears HG_TalkUserId in guarded pcall beside the hold clear.

TEST ONLY, 0 Studio Play frames.
