# NPC pass 59 round 03

## Fault
The head must rotate forward after a real ray and reset when the queue empties.

## Fix
facingTurnFinish clears the head slot, advances the pointer and clears the queued flag.

TEST ONLY, 0 Studio Play frames.
