# NPC pass 65 round 02

## Fault
TalkBox could return the default rect on top of the travel wait line.

## Fix
fitTalkBox reads liveTravelLine and treats a travel hit like a banner hit before the early return.

TEST ONLY, 0 Studio Play frames.
