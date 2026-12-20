# NPC pass 58 round 05

## Fault
Client hint UI must clear the visible banner and all queued text.

## Fix
Added clearHints: empty queue, bump serial, clear busy, text, visibility and HintText attribute.

TEST ONLY, 0 Studio Play frames.
