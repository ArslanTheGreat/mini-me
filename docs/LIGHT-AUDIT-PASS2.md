# Lighting audit pass 2 — 20 rounds on whites and lights

Started 17 Dec 2026 (Central). Rules: areas stay dim and hazy, no blown-out whites or harsh
lights; gems, shards, gem cards and gem girls may stay bright. Each round failed its focused
test first, then fixed the source in BETA and the HL/LM map copies, then passed. No round
repeats the closed light mood pass (`c8c914e6`). No save and no publish.


## Round 1 — Noon air is denser, hazier and warmer (day keys 9.0, 12.0, 15.0)

- **Topic:** claim holds; light pass 2 round 1: noon air denser, hazier and warmer so the town sky stops reading as blue daylight (TEST ONLY)
- **Fault (failing test first):** Noon Atmosphere was the thinnest row of the day (density 0.28, haze 2.1) with a blue-bright sky decay 106,94,88 and air 146,136,124, so noon still read as blue daylight.
- **Fix:** DayCycle KEYS 9.0/12.0/15.0 now hold den 0.34/0.35/0.34, haze 2.9/3.0/2.9, decay 84,76,72 / 86,78,72 / 84,76,70 and air 138,128,116 / 132,122,110 / 136,126,114; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round1 -v` — passing: Ran 4 tests in 0.016s — OK; failing-first: Ran 4 tests in 0.005s — FAILED (failures=2).
- **Map copies:** BETA `server/DayCycle.luau` and `projects/hidden-gems/Server/DayCycle.luau` byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).
