# Who may save BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: nobody
SINCE: -
EXPIRES: -
NOTE: pass 148 saved BETA v381 (cutting house 0.6 west, 0 cuts, gap 0.000) and W02 v31 (9 parts set down); W03 not saved, v35 stands. Not published. The lock is free.

Rules:
- Before you save, write your name, the time, and an expiry 20 minutes ahead. If the lock is held by the other side and not expired, do not save: wait, or ask on the board.
- After the save, set HOLDER back to `nobody`.
- A lock older than its EXPIRES is free, no permission needed. Say on your board that you took it over.
- Reading the place never needs the lock. Only saving does.
- A save is acknowledged only by the gate: `place_snapshot.py take before` before the save,
  `take after` after it, then `python3 scripts/place_snapshot.py gate before after --holder <name>`.
  `SAVE ACK` needs the lock in your name, a before snapshot taken after `SINCE`, and a diff that is
  not a `WIPE`. `SAVE REFUSED` means the save does not stand, whatever the place says.
