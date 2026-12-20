# NPC pass 64 round 07

## Fault
Two hints on one frame must not mismatch attributes and drawn banner.

## Fix
Queue shows the first hint and publishes its rect; the second only queues and cannot overwrite the live rect.

TEST ONLY, 0 Studio Play frames.
