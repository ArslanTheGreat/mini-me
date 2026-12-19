# NPC pass 52 round 17

## Fault
build parented the screen to playerGui even after the wait timed out to nil.

## Fix
build returns before creating the screen when playerGui is nil.

TEST ONLY, 0 Studio Play frames.
