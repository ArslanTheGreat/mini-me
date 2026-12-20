# NPC pass 57 round 17

## Fault
NPC must not twist fully around to track through a block.

## Fix
turnBody adds not facingBlocked; blocked look falls through to the home facing branch.

TEST ONLY, 0 Studio Play frames.
