# NPC pass 56 round 05

## Fault
Leave sweep used single user id and could drop another holder.

## Fix
releaseStaleTalks checks hadHold and clears only this player; pair stays identical.

TEST ONLY, 0 Studio Play frames.
