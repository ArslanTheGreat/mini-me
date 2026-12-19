# NPC pass 56 round 03

## Fault
Closing one talk can clear the other player's line and hold.

## Fix
releaseHold clears line and return face only when no holder remains.

TEST ONLY, 0 Studio Play frames.
