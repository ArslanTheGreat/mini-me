# NPC pass 54 round 09

## Fault
The walk-away branch must set forceHide before calling TalkBox.hide().

## Fix
Set forceHide = true before TalkBox.hide() in the moved branch.

TEST ONLY, 0 Studio Play frames.
