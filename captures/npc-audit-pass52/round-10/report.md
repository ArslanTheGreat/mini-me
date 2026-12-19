# NPC pass 52 round 10

## Fault
Shared, Config, Wallet and People waits had no timeout and nil require paths at boot.

## Fix
Shared waits 10 s, Config 5 s with an economy fallback, Wallet and People wait 5 s and require only when present.

TEST ONLY, 0 Studio Play frames.
