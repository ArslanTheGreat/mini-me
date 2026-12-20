# NPC pass 65 round 12

## Fault
Hints started and consumed while the card page was open.

## Fix
showNextHint returns before setting Visible or starting the timer when hintsBlockedNow is true.

TEST ONLY, 0 Studio Play frames.
