# NPC pass 62 round 01

## Fault
Held E or touch state was not tracked across a talk prompt.

## Fix
Added talkInputDown, heldForRelease, isTalkHoldInput and guarded InputEnded.

TEST ONLY, 0 Studio Play frames.
