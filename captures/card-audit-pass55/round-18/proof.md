# Card audit pass 55 round 18 proof (TEST ONLY)

- test: scripts/test/test_card_pass55_round18.py
- Pass 55 round 18: Truth parts cannot touch event. FindTruth step lacked CanTouch false and plinth/gem had no explicit false. Fix: CanTouch=false on step, plinth and gem; test pins all three. TEST ONLY.
- fix/tests commit: d59e43b3f
