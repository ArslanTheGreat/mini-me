# NEXT-THREE - the next three jobs, picked by research

Hidden Gems only: a mine-and-gems game on phones, portrait, third person, R6. Movement at BETA v635
is locked, the mine, chibis and card art are parked, and Boofy owns the phone HUD. This file picks the
next three jobs from what top short-form Roblox games do in the first 30 seconds, at the first reward
and on the next day. It is a plan, not game code: the build chat writes `src`, Boofy draws any HUD.

Sources are checked on **2026-12-15** and listed at the end. Chart numbers move; game guides are
third-party and change with updates. Re-check a number in the game before tuning against it.
Numbers source for seam pay, core chance and reward values: `docs/ECONOMY-FINDING.md`.

## The three jobs, ranked

1. **First 30 seconds:** "I tap a glowing rock beside spawn, it cracks in three hits, and shards jump
   into my counter - I know what I do here."
2. **First reward:** "I mine to 250 Shards with 20 Glimmer, open the Shop, and my pickaxe
   changes in my hand."
3. **Tomorrow:** "I log back in after school, my claim shelf banked shards while I was away, and my
   first seams today pay a bonus."

Why this order: a new player must do the core action and get a first reward before any daily hook can
keep them, and the top games put that first loop inside the first minute [S4][S5][S8][S19][S13].
Return hooks come third because D1 retention is low (median 10.3% across the 2026 benchmark) and a
daily reward only amplifies a first session that already works [S25][S12].

## 1. First 30 seconds: one glowing starter rock on the spawn deck

- **Why now.** Roblox's own guidance says get players to the fun within the first five minutes, avoid
  long tutorials, and give starter items or currency [S4]; the FTUE should be brief and contextual, not
  a wall of text [S5][S6], and the largest drop-off is usually the first core step [S7]. The top 2026
  game Steal An Egg starts in Forest with no Speed gate: pick up an egg, a 10-second grow, hatch pays
  +420 Speed and $100 at once [S18][S19]. Grow a Garden starts with 20 Sheckles, enough for two carrot
  seeds, then harvest and sell to the trader [S13][S14]. In Hidden Gems today the only `tutorial` node
  (`Config.nodeLayout`, 3 hits, guaranteed core) sits in the Sunlit Ledge mine box (`Config.nodeArea`),
  and the opening chain's first step sends the player to a seam in the parked mine
  (`Guidance.STEPS[1]`, "A seam glows close to the spawn"). The spawn deck at `4000, 0, 812` has no
  core action in sight.
- **Smallest version this week.** One starter rock on the spawn deck, outside the parked mine: 3 hits,
  guaranteed core, step 1 pays 50 Shards, reusing the existing cut and `Wallet.add` path. Change opening
  step 1 to "break the glowing rock on the deck" and point its marker at it. The existing wallet chip
  and prompt show the result; no new HUD.
- **Touches in the repo.** `projects/hidden-gems-beta/src/shared/Config.luau` (starter node row,
  position, `economy.shardsPerTier.tutorial`), `src/server/VillageCavern.luau` (builds nodes and sets
  `Kind`), `src/server/Guidance.luau` (`STEPS[1]`, `spotFor`), read-only `src/server/Wallet.luau`.
  New guard: `scripts/test/test_first_minute.py` pins the starter rock's 3 hits, 50 Shards and step-1
  target. Build chat owns `src`.
- **One picture.** A portrait phone frame in Play, about 15 s after joining on a new account: the
  glowing rock in front, `W_Shards` going 0 to 50, the existing first-step panel ticked, and the timer
  printed from join to first Shard (target: under 30 s).

## 2. First reward: Stone Pickaxe for 250 Shards + 20 Glimmer inside two minutes

- **Why now.** Roblox's retention guide says deliver a joyful moment after the first core loop and
  preview the next progress [S5]; engagement guidance says give starter currency so the core loop pays
  early [S4]. In Hidden Gems the pickaxe ladder sets the Stone Pickaxe at **250 Shards + 20 Glimmer**
  (`PickaxeLadder.luau:66`), and `ToolOwn` rebuilds the blade in the hand. The Shop still hardcodes
  "Pickaxe tier up" at 50 Shards, and opening step 3 says "EARN 50 SHARDS" then points at the Deep
  Well, so the old chain leads to a parked girl card instead of the visible pickaxe upgrade. Step 1
  now pays 50 Shards + 20 Glimmer, the starter rock drops 1 guaranteed grade I core (32.82 Shards
  average on cut), and about 8 normal seams at the 1/3 core chance (23.28 Shards a seam average)
  reach 250 Shards. In Grow a Garden the first sale buys a strawberry that keeps producing [S13];
  in Steal An Egg a hatch pays a one-time bonus of about 100 seconds of that pet's income plus Speed
  [S19][S20]; Pet Simulator 99's first free gift opens at 5 minutes of playtime [S21].
- **Smallest version this week.** Keep ladder prices. Step 1 pays 50 Shards + 20 Glimmer (not 250);
  the starter rock has 3 hits, a guaranteed grade I core and 0 rock Shards. Make opening step 2 point
  at the Shop's pickaxe row (no Deep Well, no card change) and pay step 2 reward 25 Shards on the
  buy. The Shop panel and the wallet chip already exist; Boofy draws them and needs no new layout.
- **Touches in the repo.** `src/shared/Config.luau` (`shardsPerTier.tutorial = 0`, core chance 1/3
  from `docs/ECONOMY-FINDING.md` Fix A), `src/server/Guidance.luau` (`STEPS` rewards, titles, lines
  and order), `src/server/Shop.luau` (ladder price 250 Shards + 20 Glimmer, cap 8),
  `src/server/ToolOwn.luau` (already rebuilds the tool from tier), same
  `scripts/test/test_first_minute.py` pinning the first reward. Not touched: `GirlCards`, `DeepWell`,
  `CardArt`, `CardArtIds`.
- **One picture.** One portrait frame within 120 s of the first rock, at the Shop: `W_Shards` at
  least 250 before and 250 lower after the buy (average ~269 -> ~19), `W_Glimmer` 20 -> 0, the new
  pickaxe tier in hand, and a print of step 1 +50 Shards, `toolTier=2` and seconds from join
  (target: under 120 s).

## 3. Tomorrow: a 24-hour payout that waited while away

- **Why now.** Grow a Garden crops keep growing offline, the seed shop restocks every 5 minutes, and
  three daily quests pay seed packs [S15][S14][S16][S17]. Pet Simulator 99 has 12 free rewards on
  playtime timers (5, 10, 15, 20, 30 minutes, up to 3 hours) and a weekly Saturday update [S21][S22][S23].
  GameAnalytics' 2025 report names daily quests, time-gated rewards, rotating shops and offline/idle
  progression as the re-entry pattern; its 2026 report puts median D1 retention at 10.3% and D7 at
  1.6% [S24][S25]. A DevForum thread says daily rewards work best with playtime rewards and a goal to
  spend them on, with streak slack [S10]; a top-creator experiment added a free item at the end of a
  level and saw +12.5% playtime and +5.3% D1 retention [S11], while another thread warns daily rewards
  alone are only amplifiers [S12]. Hidden Gems already has an 8-hour offline claim trickle
  (`Claim.OFFLINE_CAP`, 12 Shards a minute, saved `pending` and `Claim_Pending`), but only after a
  player claims a plot past the Shop. Its `Guidance.DAILY` tasks reset every 15, 20 and 30 minutes and
  live only in the in-memory `state` table, so nothing in the quest layer survives to tomorrow.
- **Smallest version this week.** Add one 24-hour task to `Guidance` ("break 10 seams today", 70
  Shards plus a +10/day streak bonus capped +40) with `lastDaily` and `streak` saved in the profile
  beside `tutorialDone`, and keep Claim's
  existing offline trickle as the "while you were away" payout shown on the existing sign and
  `Claim_Pending`. No new popup, no new HUD. If the first claim needs to be offered at spawn, that is
  a one-line change in Claim; Boofy adds any wording later.
- **Touches in the repo.** `src/server/Guidance.luau` (24 h slot, read/write the saved fields),
  `src/server/Save.luau` (default profile fields `lastDaily`, `streak`), `src/shared/Config.luau`
  (period and pay), `src/server/Claim.luau` (only if the first claim moves to spawn),
  `scripts/test/test_first_minute.py` (24 h window, save round trip). Does not touch HUD, cards,
  movement, the look, or the mine.
- **One picture.** One portrait frame on a returning test account: the claim shelf collected
  (`Claim_Pending` N to 0, wallet up by N) and the 24 h task marked paid, with `lastDaily` and
  `streak` printed beside the wallet before and after.

## What to refuse

- **Locked movement (BETA v635).** No edit to `MovePoseRunner.turn`, `walkReverse`,
  `turnAlign.RigidityEnabled`, the walk clip id, or the settled walk 18 / sprint 26 speeds. Leave
  `docs/BASELINE-MOVEMENT.md` and `scripts/test/test_backward_walk.py` as they are.
- **The look.** No new colours, materials, lighting, shapes, camera style or screen theme. Reuse the
  existing node colours and pieces; proof stills come from the current look.
- **The cards.** No card art, chibis, `GirlCards`, Deep Well pulls or gacha as a first-minute or
  return hook. Chibis and card art are parked, and the first step's 50 Shards must not lead to a Well pull.
- **The HUD while Boofy owns the phone HUD.** No new button, panel, popup, banner, arrow, timer or
  counter, and no edits to `HudButtons`, `WalletHud`, `GuidanceHud`, `HudLayout`, `HudClient` or
  `BagClient`. The server publishes attributes; Boofy draws any new display.
- **Also refuse.** Mine work (parked: seams, riser, rock skirt, cave light, deep halls), game code
  written from this desk, any Robux price or offer, a publish, and any job that needs a new asset
  before it works.

## Sources

Roblox charts and what players play now (checked 2026-12-15):

- [S1] endgametools, "Most played Roblox games right now", 15 Dec 2026 - top 50 with player counts
  (Anime Pixel Legends, Brookhaven, Steal An Egg, Adopt Me, Blox Fruits): https://endgametools.com/en/roblox/charts
- [S2] GEEIQ, "Top Roblox games in December 2026" - Steal An Egg ~837k online, Pet Simulator 99
  ~213k, Fisch, Grow a Garden in the top 20: https://geeiq.com/resources/blog/top-roblox-games
- [S3] statroblox, "Top 100 Roblox Games of 2026" (10 Dec 2026) - Steal An Egg 1.28M average players,
  Steal a Brainrot, 99 Nights in the Forest: https://statroblox.com/top-100/2026

Roblox's own guidance (official docs and staff posts):

- [S4] Roblox Creator Hub, Engagement - fun within the first five minutes, avoid long tutorials, give
  starter items and currency, clear goals and progression:
  https://create.roblox.com/docs/production/analytics/engagement
- [S5] Roblox Creator Hub, Retention - D1 core loop and FTUE, brief tutorial, joyful moment after the
  first core loop, preview progress; D7 means progression, D30 means end game:
  https://create.roblox.com/docs/production/analytics/retention
- [S6] Roblox Creator Hub, Onboarding - FTUE is the first few minutes; D1 is won in the player
  funnel: https://create.roblox.com/docs/production/game-design/onboarding
- [S7] Roblox staff, "Improving Onboarding through Funnel Events", DevForum, 12 Jul 2024 - the
  onboarding funnel tracks the first few minutes and names drop-off points:
  https://devforum.roblox.com/t/improving-onboarding-through-funnel-events/3064458
- [S8] Roblox staff, "Boost Your Discovery by Building Games People Want to Play", DevForum, 6 Aug
  2026 - great first session, satisfying core loop, reasons to return:
  https://devforum.roblox.com/t/boost-your-discovery-by-building-games-people-want-to-play/4779042
- [S9] DevForum, "Game's retention and average session time extremely low", 18 Jan 2026 - make the
  first hatch easy, remove failure in the tutorial, first-session retention drives D1:
  https://devforum.roblox.com/t/game%E2%80%99s-retention-and-average-session-time-extremely-low/4269329
- [S10] DevForum, "Do daily rewards actually keep players retention?", 18 Mar 2025 - daily plus
  playtime rewards, a manageable reward, streak slack:
  https://devforum.roblox.com/t/do-daily-rewards-actually-keep-players-retention/3556728
- [S11] Roblox staff, "Running Successful Experiments: Insights from Top Creators", DevForum, 31 Mar
  2026 - free reward at the end of an Obby level: +12.5% playtime, +5.3% D1:
  https://devforum.roblox.com/t/running-successful-experiments-insights-from-top-creators/4549276
- [S12] DevForum, "Suggestions on how to improve D1 retention?", 14 Feb 2026 - daily rewards are
  amplifiers and may not move retention alone:
  https://devforum.roblox.com/t/suggestions-on-how-to-improve-d1-retention/4369566

Grow a Garden (guides and clips):

- [S13] Slyther Games, "Grow a Garden Beginner's Guide", 21 May 2025 - start with 20 Sheckles, buy
  two carrot seeds, harvest, sell to the trader; strawberry keeps producing:
  https://www.slythergames.com/2025/05/21/grow-a-garden-beginners-guide/
- [S14] Game Rant, "Grow a Garden Beginner's Guide", 15 Aug 2025 - three daily quests pay seed packs;
  seed shop refreshes every five minutes; start with 20 Sheckles:
  https://gamerant.com/grow-a-garden-tips-and-tricks-beginner-guide
- [S15] GEEIQ, "Grow a Garden hits 35.9B visits", 28 Sep 2026 - five-minute shop refresh, plants grow
  while away, hourly weather mutations:
  https://geeiq.com/resources/blog/grow-a-garden
- [S16] Eurogamer, "Grow a Garden tips and tricks", 14 May 2025 - weather mutations and daily quests:
  https://www.eurogamer.net/grow-a-garden-tips-tricks
- [S17] rblxguide, "Grow a Garden Beginner Guide", 18 May 2026 - first 30 minutes loop, restock
  timers, a simple daily loop:
  https://rblxguide.com/games/grow-a-garden/updates/grow-a-garden-beginner-guide
- Grow a Garden first-time clips (title and description only; I could not watch the video here):
  https://www.youtube.com/watch?v=tf2os_On0Xw (ZXMany first time playing) and
  https://www.youtube.com/watch?v=PhYGA3nTQh0 (Kibbles beginner guide chapters).
  Support the guide claims above; not used for a number.

Steal An Egg (guides and clips):

- [S18] obbydesk, "Steal An Egg Guide", 7 Oct 2026 - developer's seven-step loop; free 10,000 Speed
  for like, favourite and group; Forest needs no Speed:
  https://www.obbydesk.com/blog/steal-an-egg-beginner-guide
- [S19] rblxguide, "Steal a Egg Beginner Guide", 11 Oct 2026 - Forest Chicken grows in 10 s, hatch
  pays +420 Speed and $100; table of first eggs:
  https://rblxguide.com/games/steal-an-egg/updates/beginner-guide
- [S20] Gaming Route, "Steal an Egg Roblox Beginner Guide", 15 Oct 2026 - Speed gates (Lake 900,
  Desert 10K), free Speed first, no codes:
  https://gamingroute.com/steal-an-egg-roblox-beginner-guide/
- Steal An Egg first-time clip (title and description only; I could not watch the video here):
  https://www.youtube.com/watch?v=I0p1bWkP6y8 (Tongbos first egg tutorial).

Pet Simulator 99:

- [S21] Pet Simulator Wiki, "Free Rewards (Pet Simulator 99)", updated 28 Sep 2026 - 12 gifts on
  playtime timers, first at 5 minutes, then 10, 15, 20, 30, up to 3 hours; countdown on each:
  https://petsimulatorwiki.com/wiki/free-rewards-pet-simulator-99/
- [S22] Pet Simulator Fandom, "Free Rewards (Pet Simulator 99)", updated 19 Nov 2026 - same timers
  and reward tiers: https://pet-simulator.fandom.com/wiki/Free_Rewards_(Pet_Simulator_99)
- [S23] BIG Games, Pet Simulator 99 FAQ - updates every Saturday at 11:00 AM Central:
  https://www.biggames.io/faq/pet-simulator-99

Industry reports and retention clips:

- [S24] GameAnalytics, "The 2025 Roblox Benchmark Report" - daily quests, time-gated rewards,
  rotating shops, offline/idle progression:
  https://www.gameanalytics.com/reports/2025-roblox-report
- [S25] GameAnalytics, "2026 Roblox Benchmark Report" - median D1 10.3%, D7 1.6%, D30 0.5%:
  https://www.gameanalytics.com/reports/2026-roblox-report
- [S26] Masty, "First Minute Maxxing: Why Players Leave Your Roblox Game in 60 Seconds", YouTube, 15
  Nov 2026 - chapters "The first 60 seconds", "What kills D1", "First reward + wow" (chapters read
  from the search result; I could not watch the video here):
  https://www.youtube.com/watch?v=w7mWQootV8k
- [S27] Rodex, "The first five minutes of a Roblox game" - 0-10 s spawn facing the first action,
  10-60 s one core action with feedback, 1-3 min one full loop with a visible reward:
  https://rodex.gg/guides/first-five-minutes-of-a-roblox-game
