# NPC pass 58 round 07

## Fault
A banner timer running across clear must not re-show or advance queued hints.

## Fix
clearHints bumps hintSerial; the show timer exits when hintSerial differs from its serial.

TEST ONLY, 0 Studio Play frames.
