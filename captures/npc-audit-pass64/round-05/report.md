# NPC pass 64 round 05

## Fault
Banner timer hide did not clear the rect before showing the next hint.

## Fix
Timer hides, clears attributes, then showNextHint publishes the live rect after setting text and Visible.

TEST ONLY, 0 Studio Play frames.
