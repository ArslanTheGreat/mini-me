# NPC pass 62 round 14

## Fault
A later line in the same talk could overwrite the pre-bump snapshot.

## Fix
talkRideSnap is set only when nil, so later lines cannot replace the pre-bump snapshot.

TEST ONLY, 0 Studio Play frames.
