# NPC pass 62 round 12

## Fault
Ride speed and state could drift after a bump write mid talk.

## Fix
Model restores speed 34, unblocked and non-gliding exact after bump writes speed 0/blocked.

TEST ONLY, 0 Studio Play frames.
