# NPC pass 54 round 01

## Fault
Old speaker hold can stay on another TownFolk model when the same player opens a second talk.

## Fix
Add releaseStaleTalks(player, keepModel) in NpcTalk and call it before the new talk hold.

TEST ONLY, 0 Studio Play frames.
