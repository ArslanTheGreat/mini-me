# NPC pass 57 round 12

## Fault
A cleared hint must not let an old queued hint pop up later.

## Fix
dropHintQueue cancels pending state and bumps token; duplicate busy text is skipped.

TEST ONLY, 0 Studio Play frames.
