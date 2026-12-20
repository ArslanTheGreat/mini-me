# NPC pass 65 round 14

## Fault
Closing the card page did not kick the queued hint.

## Fix
RenderStepped calls showNextHint when hideGuide is false; model shows the queued hint after close.

TEST ONLY, 0 Studio Play frames.
