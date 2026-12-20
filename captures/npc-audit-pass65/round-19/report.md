# NPC pass 65 round 19

## Fault
Gate-held prompt dropped out of range and server close path must release hold.

## Fix
refreshTalkPrompts keeps heldTalkPrompts entry while out of range; existing server closeRangeTalk releases hold, clears last and fires empty close.

TEST ONLY, 0 Studio Play frames.
