# NPC pass 64 round 08

## Fault
The next hint after the timer must publish the drawn rect again.

## Fix
Timer clear then showNextHint publishes the live rect for the next shown hint.

TEST ONLY, 0 Studio Play frames.
