# NPC pass 58 round 01

## Fault
A clear during the 3 second hint gap could leave queued hints behind.

## Fix
Guidance adds clearHint to set Q_NpcHint empty and dropHintQueue with a bumped token.

TEST ONLY, 0 Studio Play frames.
