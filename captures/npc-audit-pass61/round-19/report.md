# NPC pass 61 round 19

## Fault
The in-range hold must keep People walker paused.

## Fix
People still reads HG_TalkHold and pauses; NpcTalk refreshes expiry in range.

TEST ONLY, 0 Studio Play frames.
