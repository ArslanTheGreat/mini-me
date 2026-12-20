# NPC pass 61 round 13

## Fault
Prompt route could reopen after the second-press close.

## Fix
samePressClose check before duplicate check; markPressClose in second-press close.

TEST ONLY, 0 Studio Play frames.
