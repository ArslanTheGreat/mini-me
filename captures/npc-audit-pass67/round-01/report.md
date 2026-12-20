# NPC pass 67 round 01

## Fault
TalkBox/page gate read EdgeMenu, reveal flag, FieldBag, GirlCards Collection and DeepWell screen/reveal. could fail without the pass 67 gate.

## Fix
pageOpenNow in DeepWellClient reads all page signals for card page, shop and outfitters.

TEST ONLY, 0 Studio Play frames.
