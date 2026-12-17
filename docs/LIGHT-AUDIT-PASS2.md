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


## Round 2 — Environment fill lowered (diffuse 0.20, specular 0.14)

- **Topic:** 1 (surface dusk)
- **Fault (failing test first):** EnvironmentDiffuseScale 0.28 and EnvironmentSpecularScale 0.22 let the skybox lift stone and metal like daylight.
- **Fix:** DayCycle apply(): EnvironmentDiffuseScale = 0.20, EnvironmentSpecularScale = 0.14, with the drift checks moved to 0.20 and 0.14; BETA and map copy identical; pass 11 round 1 pins updated.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round2 -v` — passing: Ran 3 tests in 0.017s — OK; failing-first: Ran 3 tests in 0.001s — FAILED (failures=1).
- **Map copies:** BETA `server/DayCycle.luau` and map copy byte-identical; `scripts/test/test_map_pass11_round1.py` env pins updated; `test_map_pass4_round9.luau_binary` finds `.tools/luau.exe`.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 3 — Sun arc lowered (GeographicLatitude 24 -> 52)

- **Topic:** 1 (blue daylight sky)
- **Fault (failing test first):** GeographicLatitude 24 put the noon sun almost overhead, which turns the Atmosphere into a bright blue midday wash.
- **Fix:** DayCycle apply(): Lighting.GeographicLatitude = 52 and drift check to 52; BETA and map copy identical; pass 11 round 1 mock pin updated to 52.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round3 -v` — passing: Ran 4 tests in 0.018s — OK; failing-first: Ran 4 tests in 0.002s — FAILED (failures=2).
- **Map copies:** BETA `server/DayCycle.luau` and map copy byte-identical; `scripts/test/test_map_pass11_round1.py` latitude pin updated.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 4 — Night, dawn and dusk air stays readable and gets hazier

- **Topic:** 6 (day, night and dawn readable and hazy)
- **Fault (failing test first):** Night haze 3.4 at density 0.34, dawn 2.8/0.32, dusk 2.9/0.32 and evening 3.0/0.32 left the night and the cliff edges reading too sharp.
- **Fix:** DayCycle KEYS: night den 0.36 haze 3.8, 4.5 den 0.35 haze 3.5, 6.0 den 0.36 haze 3.3, 18.1 den 0.36 haze 3.4, 20.0 den 0.34 haze 3.4; readability floors kept; BETA and map copy identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round4 -v` — passing: Ran 5 tests in 0.002s — OK; failing-first: Ran 5 tests in 0.004s — FAILED (failures=3).
- **Map copies:** BETA `server/DayCycle.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 5 — WorldPaint low walls get stoneLow (seam entry wall glare)

- **Topic:** 2 (seam entry wall glare)
- **Fault (failing test first):** WorldPaint.classifyBuilt sent every low wall through the generic stone rule (stoneGrey 108,102,94 or stoneWarm 130,116,96), so the entry stair low wall and its cousins rendered cream-bright under the seam lamp.
- **Fix:** WorldPaint: stoneLow = Color3.fromRGB(84, 78, 70) (luma 0.31) added to P and PALETTE_LIST; classifyBuilt now returns P.stoneLow, M.Slate for names with low wall, before the generic stone rules; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round5 -v` — passing: Ran 5 tests in 0.016s — OK; failing-first: Ran 5 tests in 0.004s — FAILED (failures=2, errors=1).
- **Map copies:** BETA `server/WorldPaint.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 6 — Stair lantern light 1.3/26 -> 1.0/22 (seam glare)

- **Topic:** 2 (seam entry wall glare)
- **Fault (failing test first):** The VillageCavern lantern helper ran its PointLight at Brightness 1.3 and Range 26, so every stair lantern and the mouth lanterns around the seam entry wall washed it bright.
- **Fix:** VillageCavern lantern(parent, cf): light.Range 26 -> 22 and light.Brightness 1.3 -> 1.0 in BETA and the patched map copy; colour, shadows flag and bulb kept.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round6 -v` — passing: Ran 4 tests in 0.002s — OK; failing-first: Ran 4 tests in 0.006s — FAILED (failures=3).
- **Map copies:** BETA `server/VillageCavern.luau` and patched `projects/hidden-gems/Server/VillageCavern.luau` both hold the new values (map branch and walkway patch kept; not byte-identical).
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 7 — Lamp parts are Glass, not Neon, in VillageCavern source

- **Topic:** 4 (leftover hot surfaces)
- **Fault (failing test first):** The lantern bulb, mouth crest, arena brazier bowl, mouth lamp and shaft lantern were Enum.Material.Neon in the source; only the runtime MoodLight pass turned them to Glass.
- **Fix:** VillageCavern: Enum.Material.Neon -> Enum.Material.Glass on the Lantern bulb, Crest, Brazier bowl, Mouth lamp and Shaft lantern; Neon stays only on Core and Crack glow; colours unchanged; BETA and patched map copy.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round7 -v` — passing: Ran 4 tests in 0.004s — OK; failing-first: Ran 4 tests in 0.006s — FAILED (failures=3).
- **Map copies:** BETA `server/VillageCavern.luau` and patched `projects/hidden-gems/Server/VillageCavern.luau` both hold the Glass parts and the two kept Neon effects.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 8 — Window glass palette 132,168,156 -> 112,142,132 (luma 0.63 -> 0.53)

- **Topic:** 4 (leftover hot surfaces)
- **Fault (failing test first):** WorldPaint.classifyBuilt and RusticLook's glass rule returned 132,168,156 for every window, pane and glass part and WorldPaint listed it in PALETTE_LIST; that is 0.63 luma, above the 0.60 world-part cap.
- **Fix:** WorldPaint (classifyBuilt and PALETTE_LIST) and RusticLook glass rule: 132,168,156 -> 112,142,132 (luma 0.53), M.Glass kept; BETA and map copies byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round8 -v` — passing: Ran 4 tests in 0.002s — OK; failing-first: Ran 4 tests in 0.003s — FAILED (failures=1).
- **Map copies:** BETA and map copies of `server/WorldPaint.luau` and `server/RusticLook.luau` byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 9 — Claim plot pads muted (226,196,140 -> 140,112,82; 255,214,120 -> 146,118,86)

- **Topic:** 4 (town palette hot surfaces)
- **Fault (failing test first):** Claim.luau built the Claim pad at 226,196,140 (luma 0.78) and the Collect pad at 255,214,120 (luma 0.85) out of WoodPlanks, so two flat pads in the town read as pale glare near the plaza.
- **Fix:** Claim.luau: Claim pad 140,112,82 and Collect pad 146,118,86, WoodPlanks kept, prompts and sign text unchanged; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round9 -v` — passing: Ran 4 tests in 0.004s — OK; failing-first: Ran 4 tests in 0.004s — FAILED (failures=2).
- **Map copies:** BETA `server/Claim.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 10 — Map ItemVisuals underglow clamps the shared Config glowBrightness 2.2 to 1.5

- **Topic:** 3 (game-created lights inside cap in source, BETA + HL/LM)
- **Fault (failing test first):** projects/hidden-gems/Server/ItemVisuals.luau set the underglow PointLight to spec.glowBrightness, and the read-only shared Config says 2.2, above the 1.6 cap.
- **Fix:** Map Server/ItemVisuals.luau: light.Brightness = math.min(spec.glowBrightness, 1.5); read-only Config.luau and map Outfitters.luau untouched; belt lantern (C.brightness = 2) stays a read-only source light capped at runtime by MoodLight.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round10 -v` — passing: Ran 3 tests in 0.002s — OK; failing-first: Ran 3 tests in 0.003s — FAILED (failures=1).
- **Map copies:** Map-only file `projects/hidden-gems/Server/ItemVisuals.luau`; shared `Config.luau` (BETA and map) left untouched as read-only.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 11 — AreaLight Seam glow 1.4 -> 1.1

- **Topic:** 2 (seam glare)
- **Fault (failing test first):** AreaLight's Seam glow point light ran Brightness 1.4 at Range 16, a cold cyan pool on the seam floor.
- **Fix:** AreaLight.luau: Seam glow Brightness 1.4 -> 1.1 (Range 16 kept); BETA and map copy byte-identical; rig-light sweep <= 1.6 / 40.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round11 -v` — passing: Ran 4 tests in 0.024s — OK; failing-first: Ran 4 tests in 0.002s — FAILED (failures=1).
- **Map copies:** BETA `server/AreaLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 12 — WorldMotion white anchors and bright mist/smoke colours muted

- **Topic:** 4 (mist, smoke and props)
- **Fault (failing test first):** WorldMotion coloured its invisible spray, sound and smoke anchor parts 255,255,255 (luma 1.00) and its Spray / Smoke emitters 190,205,215 and 214,214,220.
- **Fix:** WorldMotion.luau: anchor parts -> 70,78,86; Spray emitter -> 150,166,176; Smoke emitter -> 170,170,176; water and forge light kept; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round12 -v` — passing: Ran 4 tests in 0.022s — OK; failing-first: Ran 4 tests in 0.003s — FAILED (failures=2).
- **Map copies:** BETA `client/WorldMotion.luau` and map `Client/WorldMotion.luau` byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 13 — MoodLight allowlist matches whole words (Scoreboard is not a core)

- **Topic:** 5 (gems and effects never dimmed; allowlist edge case)
- **Fault (failing test first):** MoodLight.allowed(name) used string.find on the raw lower-case name, so any part whose name merely contained core, beam, glow or flash (Scoreboard, Encore) was treated as a gem or effect and never toned.
- **Fix:** MoodLight.luau rewrite: MoodLight.words() camel-case/word split, matches() whole-word and whole-phrase runs, MoodLight.allowed()/always() public; raw substring matcher removed; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round13 -v` — passing: Ran 3 tests in 0.045s — OK; failing-first: Ran 3 tests in 0.094s — FAILED (failures=2).
- **Map copies:** BETA `server/MoodLight.luau` and `projects/hidden-gems/Server/MoodLight.luau` byte-identical; `scripts/test/light2_helpers.py` Luau spec wrapper returns the module.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 14 — MoodLight tones prop boards and held lanterns on characters (BubbleBoard, Lantern)

- **Topic:** 5 (characters and props edge case)
- **Fault (failing test first):** skipped() skipped every part under a Model with a Humanoid, so the People NPC BubbleBoard (252,248,238, luma 0.97) and their held Lantern (255,200,120, Neon) never got toned at runtime.
- **Fix:** MoodLight.luau: MoodLight.ALWAYS = { BubbleBoard, Lantern } and scan() exempts those names from the character skip (skin/clothes still skipped); BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round14 -v` — passing: Ran 2 tests in 0.042s — OK; failing-first: Ran 2 tests in 0.041s — FAILED (failures=1, errors=1).
- **Map copies:** BETA `server/MoodLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 15 — MoodLight survives nil/non-instance entries and a broken instance; tone() guards non-colours

- **Topic:** 5 (nil or non-part instances edge case)
- **Fault (failing test first):** The scan loop called d:IsA and d.Color with no guard, so a non-instance entry or an instance whose property read throws ended the pass, and MoodLight.tone(nil) read c.R on a non-colour.
- **Fix:** MoodLight.luau: scan() skips non-instances, pcall per item, errors counted in HG_MoodErrors; tone() guards typeof(c) ~= Color3; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round15 -v` — passing: Ran 3 tests in 0.047s — OK; failing-first: Ran 3 tests in 0.041s — FAILED (failures=3).
- **Map copies:** BETA `server/MoodLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 16 — MoodLight luma epsilon 0.0005 so an already-dim 0.60 part is never rewritten

- **Topic:** 5 (already-dim edge case)
- **Fault (failing test first):** MoodLight compared luma with a bare > 0.60 in tone() and scan(), so a part already sitting at luma 0.60 within float noise (0.6000001) was rewritten every scan and counted as toned.
- **Fix:** MoodLight.luau: LUMA_EPSILON = 0.0005; tone() and scan() use MAX_LUMA + LUMA_EPSILON; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round16 -v` — passing: Ran 2 tests in 0.047s — OK; failing-first: Ran 2 tests in 0.050s — FAILED (failures=2).
- **Map copies:** BETA `server/MoodLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 17 — MoodLight capLight pcall read/write, NaN -> 0 and infinity -> cap

- **Topic:** 5 (Lights with missing properties edge case)
- **Fault (failing test first):** The inline light cap read light.Brightness and light.Range with no pcall and no NaN/infinity guard, so a Light with a missing property threw, and NaN or infinite values slipped past the > cap compare.
- **Fix:** MoodLight.luau: public MoodLight.capLight(light) with pcall read/write, NaN -> 0, infinity -> cap, non-number skipped; scan() uses it for every Light even under skipped girls; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round17 -v` — passing: Ran 2 tests in 0.044s — OK; failing-first: Ran 2 tests in 0.039s — FAILED (failures=2).
- **Map copies:** BETA `server/MoodLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 18 — MoodLight scan/refresh public and idempotent; second start() is a no-op

- **Topic:** 5 (re-run on respawn)
- **Fault (failing test first):** MoodLight had one private boot pass; start() returned after the first call and there was no public way to re-scan after a character respawn or a rebuilt map except a second full start that was a no-op.
- **Fix:** MoodLight.luau: public MoodLight.scan() returning counts and setting HG_Mood* attributes; refresh() returns scan(); start() calls scan() once, keeps the idempotent guard and returns counts; BETA and map copy byte-identical.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round18 -v` — passing: Ran 2 tests in 0.043s — OK; failing-first: Ran 2 tests in 0.044s — FAILED (failures=2).
- **Map copies:** BETA `server/MoodLight.luau` and map copy byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 19 — MoodLight never dims gems, shards, effects, gem girls or gem cards (proof)

- **Topic:** 5 (gems and effects never dimmed)
- **Fault (failing test first):** No single proof covered the Master rule end to end on the rewritten MoodLight: gems, shards, effects, gem cards and gem girls must all come out of a pass untouched while a near-white map part is still toned.
- **Fix:** Proof round: test_light_pass2_round19 (static skip list + Luau probe) pins gems/effects untouched and gem girls/cards skipped on the pass-2 MoodLight; no source change beyond rounds 13-18.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round19 -v` — passing: Ran 2 tests in 0.042s — OK; failing-first: Ran 2 tests in 0.052s — FAILED (failures=1).
- **Map copies:** No new source copy edit; BETA `server/MoodLight.luau` and map copy stay byte-identical.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Round 20 — OreBreak break chunks muted rock and source light sweep

- **Topic:** 4 (ore nodes, props, rifts, portals)
- **Fault (failing test first):** OreBreak break slabs and stump used CREAM 240,237,230 (luma 0.93) on the fresh cut face, a near-white chunk under the break glow, and nobody had swept every editable source light after the cap changes.
- **Fix:** map Server/Top/OreBreak.luau CREAM -> 150,142,132 (warm muted rock); test_light_pass2_round20 adds the static light sweep over every editable BETA and map source file.
- **Focused test:** `python -m unittest scripts.test.test_light_pass2_round20 -v` — passing: Ran 4 tests in 0.775s — OK; failing-first: Ran 4 tests in 1.336s — FAILED (failures=2).
- **Map copies:** Map-only `Server/Top/OreBreak.luau` (no BETA file); sweep covers BETA + map copies.
- **Proof level:** TEST ONLY (no Studio Play frame for this round in pass 2; see the Play checklist).


## Pass 2 close-out — 20 rounds on whites and lights (repo side, TEST ONLY)

Closed 2026-12-17 (Central). Base before round 1 was `main` after the closed light mood pass
(`c8c914e6`, Play-proven in `captures/light-mood-proof/proof.md`); no round repeats that pass.
All 20 rounds failed their focused test first, then fixed the source, then passed. No save, no
publish. **0 Studio Play frames for pass 2**; every round is `TEST ONLY` until the Play checklist
below is run in Studio Play.

| Round | Commit | What it fixed | Topic |
| --- | --- | --- | --- |
| 1 | `965b6648` | Noon air is denser, hazier and warmer (day keys 9.0, 12.0, 15.0) | 1 (town sky reads blue daylight) |
| 2 | `f74d2484` | Environment fill lowered (diffuse 0.20, specular 0.14) | 1 (surface dusk) |
| 3 | `1b5e7224` | Sun arc lowered (GeographicLatitude 24 -> 52) | 1 (blue daylight sky) |
| 4 | `b894f212` | Night, dawn and dusk air stays readable and gets hazier | 6 (day, night and dawn readable and hazy) |
| 5 | `5849c8d0` | WorldPaint low walls get stoneLow (seam entry wall glare) | 2 (seam entry wall glare) |
| 6 | `e61c93d9` | Stair lantern light 1.3/26 -> 1.0/22 (seam glare) | 2 (seam entry wall glare) |
| 7 | `0d47de93` | Lamp parts are Glass, not Neon, in VillageCavern source | 4 (leftover hot surfaces) |
| 8 | `d65c5a60` | Window glass palette 132,168,156 -> 112,142,132 (luma 0.63 -> 0.53) | 4 (leftover hot surfaces) |
| 9 | `ec8284b0` | Claim plot pads muted (226,196,140 -> 140,112,82; 255,214,120 -> 146,118,86) | 4 (town palette hot surfaces) |
| 10 | `899fd0b4` | Map ItemVisuals underglow clamps the shared Config glowBrightness 2.2 to 1.5 | 3 (game-created lights inside cap in source, BETA + HL/LM) |
| 11 | `dd8e5819` | AreaLight Seam glow 1.4 -> 1.1 | 2 (seam glare) |
| 12 | `4215a6fc` | WorldMotion white anchors and bright mist/smoke colours muted | 4 (mist, smoke and props) |
| 13 | `cbc26eb9` | MoodLight allowlist matches whole words (Scoreboard is not a core) | 5 (gems and effects never dimmed; allowlist edge case) |
| 14 | `4b3324a1` | MoodLight tones prop boards and held lanterns on characters (BubbleBoard, Lantern) | 5 (characters and props edge case) |
| 15 | `3c00c4ee` | MoodLight survives nil/non-instance entries and a broken instance; tone() guards non-colours | 5 (nil or non-part instances edge case) |
| 16 | `15fcda4e` | MoodLight luma epsilon 0.0005 so an already-dim 0.60 part is never rewritten | 5 (already-dim edge case) |
| 17 | `9d665b88` | MoodLight capLight pcall read/write, NaN -> 0 and infinity -> cap | 5 (Lights with missing properties edge case) |
| 18 | `604c3367` | MoodLight scan/refresh public and idempotent; second start() is a no-op | 5 (re-run on respawn) |
| 19 | `2bf5e73a` | MoodLight never dims gems, shards, effects, gem girls or gem cards (proof) | 5 (gems and effects never dimmed) |
| 20 | `e388186f` | OreBreak break chunks muted rock and source light sweep | 4 (ore nodes, props, rifts, portals) |

**Note on commits 13-19:** `MoodLight.luau` was rewritten once, in the round 13 commit, with all
pass-2 MoodLight changes (word allowlist, ALWAYS, per-item pcall, epsilon, capLight, scan/refresh).
Each of rounds 14-19 adds its own focused test (all failed first against the old MoodLight) and
its own proof and ledger row; the source is already in round 13. BETA `server/MoodLight.luau` and
`projects/hidden-gems/Server/MoodLight.luau` are byte-identical.

### What changed, grouped by Master's rule

- **Sky, air and haze (rounds 1-4):** `DayCycle` noon/day keys now read dim and hazy, not blue
  daylight (den 0.34/0.35/0.34, haze 2.9/3.03/2.9), night/dawn/dusk haze 3.3-3.8 with readable
  keys, env scales 0.20/0.14, latitude 52 so the sun stays low and warm rather than overhead blue.
- **Seam and walls (rounds 5, 8, 11):** `WorldPaint.stoneLow` 84,78,70 for low walls; glass
  112,142,132 in `WorldPaint` and `RusticLook`; `AreaLight` Seam glow 1.4 -> 1.1 (Range 16 kept).
- **Palette sweep (rounds 7, 9, 12, 20):** `VillageCavern` lantern 1.0/22 and five lamp parts
  Neon -> Glass; `Claim` pads 140,112,82 / 146,118,86; `WorldMotion` anchor parts 70,78,86 and
  Spray/Smoke emitters 150,166,176 / 170,170,176; map `OreBreak` CREAM 150,142,132.
- **Source lights and glow items (round 10, 20):** map `ItemVisuals` glow clamp 1.5; sweep test
  over every editable source light in BETA + map copies inside 1.6 Brightness / 40 Range.
- **MoodLight edge cases (rounds 13-19):** whole-word/phrase allowlist (`Scoreboard` is not a
  `core`), `ALWAYS = { BubbleBoard, Lantern }` for props under characters (skin/clothes skipped),
  non-instance skip + per-item pcall with `HG_MoodErrors`, `tone()` non-Colour3 guard,
  `LUMA_EPSILON = 0.0005`, `capLight()` pcall + NaN -> 0 + inf -> cap, public `scan()`/`refresh()`
  with idempotent `start()`, and a proof that gems, shards, effects, gem cards and gem girls are
  never dimmed.

### Checks

- All 20 focused tests: `test_light_pass2_round1` to `test_light_pass2_round20` pass (failed first;
  logs in `.tmp_move/pass2_logs/rN_fail.txt` / `rN_pass.txt`, local only).
- Existing lighting tests kept green: `test_light_mood` 28 OK, `test_mine_light` 12 OK,
  `test_day_cycle` OK, `test_map_pass11_round1` 3 OK, `test_map_pass5_round11` OK,
  `test_map_floor_faults` 20 OK, `test_all_luau_parse` OK (skipped on this VM, no syntax claim).
- `docs/PROOF-LEDGER.md`: 20 `light pass 2` rows with real commit hashes, all `TEST ONLY`.

### Play checklist (owed; TahaLaptop Studio Play, BETA place 102583151469622)

1. Spawn + town at day/noon: sky and air read dim and hazy, not blue daylight; day, night and dawn
   all stay readable with no blown-out white areas. Record mean luma and white share.
2. Seam entry wall and seam area: mean luma is not brighter than the old dark frame and there is no
   glare patch; Seam glow reads soft (1.1 / 16).
3. VillageCavern: lantern light 1.0 / 22; five lamp parts are Glass, only Core and Crack glow stay
   Neon.
4. WorldMotion: water spray and smoke read muted grey-blue, no white anchor or bright mist.
5. Ore node break: stump and slabs are warm muted rock, not cream / near-white.
6. MoodLight in Play Output: `[MoodLight] toned ... lights ... errors`; workspace attributes
   `HG_MoodParts`, `HG_MoodNeon`, `HG_MoodShiny`, `HG_MoodLights`, `HG_MoodErrors` (Errors 0).
   Respawn / rejoin: second start is a no-op; `MoodLight.refresh()` re-tones only new bright parts.
7. NPCs (People): white BubbleBoard and held Lantern tone down while skin and clothes keep their
   look; gems, shard models, gem cards and gem girls stay bright (colour, Neon, glow).
8. Saved place lights (`PlazaFill`, `MineMouthFill`, other live-place fills): confirm at runtime
   HG_MoodLights caps them to <= 1.6 / 40; they are capped only at runtime, not in saved source.
9. Map Outfitters belt lantern (read-only file, source `C.brightness = 2`): confirm runtime cap
   holds and ask owner whether to lower the saved source value.

### Needs owner / Master decision

- **Read-only map `Outfitters.luau` belt lantern `C.brightness = 2`** stays over cap in source;
  `MoodLight` caps it at runtime. Owner call: lower the source value or rely on runtime cap.
- **Live-place saved lights** (`PlazaFill`, `MineMouthFill`, and others) and any saved place parts
  are over cap in place source and capped only at runtime by `MoodLight`; lowering them permanently
  needs a Studio save, which this pass did not do.
- **Other chat's uncommitted WIP files** (`People`, `BibleSweep`, `Clutter`, `GirlCards`, etc.) were
  not edited; any near-white props there are handled by `MoodLight` at runtime (BubbleBoard and
  Lantern explicitly) but their source is untouched.
- **Sky tone:** rounds 1-4 tune toward the dim, hazy look Master asked for; if Master wants a
  deeper dusk, the next pass can push the noon keys further after Play frames.
- **Play frames** for pass 2 do not exist yet (Studio was in use by the map walk-around chat; the
  local bridge probe timed out). Run the checklist and attach frames to close `TEST ONLY`.
