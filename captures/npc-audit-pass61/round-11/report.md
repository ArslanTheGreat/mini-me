# NPC pass 61 round 11

## Fault
A leftover same-press event after a second-press close could reopen talk.

## Fix
Added lastClose, samePressClose and markPressClose with 0.35 second window.

TEST ONLY, 0 Studio Play frames.
