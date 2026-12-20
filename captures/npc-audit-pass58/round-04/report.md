# NPC pass 58 round 04

## Fault
A cleared hint must not let the old delayed task flush a ghost next hint.

## Fix
HINT_GAP_SECONDS stays 3; clearHint bumps hintToken and the delayed task checks the token.

TEST ONLY, 0 Studio Play frames.
