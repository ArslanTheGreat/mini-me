# NPC pass 54 round 10

## Fault
The forced flag must reset after the walk-away hide call.

## Fix
Set forceHide = false after TalkBox.hide() in the moved branch.

TEST ONLY, 0 Studio Play frames.
