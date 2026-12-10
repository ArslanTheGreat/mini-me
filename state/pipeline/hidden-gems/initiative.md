---
department: roblox
budget_usd: 0
ad_credits: 0
---

# Hidden Gems — project report & collaboration proposal (v0.6)

Roblox game development · December 2026. Mine. Discover. Build your team. Explore deeper.

Hidden Gems is a proposed Roblox collection and mining game in which gemstones awaken as
original humanoid gem girls. Players explore mining grounds, discover characters, assign them
to mining operations, and gradually build a workforce capable of uncovering increasingly rare
gems.

## 01 / Game design

### The opportunity

Combine the accessibility of a mining simulator, the excitement of a character collection game,
and the progression of an idle management game with a light adventure RPG. The experience
should be easy to understand, enjoyable in the first minute, and expandable if player demand
proves strong.

### Design pillar

| Player experience | Detail |
| --- | --- |
| Discovery | Find living gems with distinct rarity, appearance and utility. |
| Progression | Improve mining efficiency and unlock level-gated maps. |
| Management | Recruit rare Captains to lead independent mining teams. |
| Cooperation | Mine alongside friends and tackle larger deposits together. |

### At a glance

- Concept assessment: 84.75 / 100 concept score.
- Development assessment: 5.5 / 10 proposed initial release complexity.
- Stage: pre-prototype; no audience data yet.
- Timing: 4–8 weeks indicative for a focused release (subjective planning estimate, not a
  probability of success or a delivery commitment; assumes an experienced developer and a
  limited scope, and artwork, testing and learning can extend it).

Purpose: share the current vision, agree on a small prototype and invite feedback. No funding,
roles or ownership terms are assumed.

### The core gameplay loop

A collection simulator on the surface; a mining management game underneath.

| Step | What the player does |
| --- | --- |
| 01 Explore | Walk to a mining trigger location on the current map. |
| 02 Mine | Mine personally or assign inventory-based gem characters. |
| 03 Collect | Return to the deposit when excavation is complete to claim rewards. |
| 04 Discover | Reveal new gem girls, including rare discoveries. |
| 05 Improve | Build a stronger team and increase mining efficiency. |
| 06 Advance | Meet level requirements, unlock new maps and pursue Captains. |

### Mining modes

| Mode | Confirmed behaviour |
| --- | --- |
| Personal mining | Automatic while in-game; optional active actions provide bonuses. Personal progress requires the game to remain open. |
| Assigned gem mining | Characters mine on the player's behalf. Offline progress is allowed within a time limit; the limit is not set. |
| Captain-led mining | A rare Captain can supervise a separate team, allowing the player to leave its mining area. |
| Cooperative mining | Players can mine together. Contribution and reward mechanics remain to be balanced. |

### The first 90 seconds (proposed)

Reach a nearby deposit → start mining → try an optional active bonus → discover a guaranteed
first gem girl → open inventory → assign the character to a deposit. The first character should
ideally be a miner; the exact starter, selection method and timing remain undecided.

Design rule: teach the player by letting them discover and use their first character, not
through lengthy instructions.

## 02 / Progression

Characters, maps and co-op through a small set of systems.

### Gem characters

Gem girls remain in the inventory and do not appear as companions on the map. Original 2D
portraits or cards are the proposed presentation. Characters have different rarity and mining
or fighting utility; Diamonds are intended to be especially difficult to acquire. Captains are
rare and unlock autonomous teams.

### Character roles

| Role | Function |
| --- | --- |
| Miner | Improves mining efficiency and rewards. |
| Fighter | Supports proposed protection and quick combat. |
| Captain | Leads a separate mining team so the player can move on. |

Proposed simplification: use mining, luck and combat statistics, plus a fixed or limited
Captain capacity. Avoid complex skill trees, equipment and elemental systems at launch.
Whether Captain is a distinct role or a special trait remains undecided.

### Level-gated map progression

| Illustrative map | Level* | Purpose |
| --- | --- | --- |
| Emerald Valley | 1 | Tutorial, basic gems and co-op deposits. |
| Crystal Caverns | 10 | Improved discoveries and mining efficiency. |
| Ancient Mines | 20 | First access to Captain discoveries. |
| Future maps | TBD | New environments, rare gems and advanced deposits. |

\*Map names, levels and first Captain location are placeholders, not approved values. Drop
rates vary by mining ground and acquired gems; exact effects are undecided.

### Cooperative mining: recommended approach

Players contribute to a shared deposit and combine mining power. Each qualifying participant
receives their own reward roll, avoiding disputes over a single rare gem. Use a minimum
contribution requirement and modest co-op advantages so solo play remains viable. These
implementation details are proposals.

## 03 / Market fit

Why the concept is worth testing. This is a research-informed assessment, not a prediction of
commercial performance.

Earlier Roblox research identified fast comprehension, meaningful progression, memorable
discoveries, return incentives and intentional co-play as recurring success factors, and warned
that short-lived hits frequently lose most of their audience after the initial spike. Hidden
Gems is designed to retain familiar mechanics while differentiating itself through living gems
and Captains.

| Research factor | Hidden Gems response | Score / 10 |
| --- | --- | --- |
| Concept simplicity | Mine for collectible characters. | 9 |
| Original twist | Living gems form the workforce. | 8 |
| First-minute enjoyment | Guaranteed tutorial discovery. | 9 |
| Replayability | Collection, maps and Captains. | 9 |
| Social interaction | Co-op mining; PvP not required at launch. | 8 |
| Viral moments | Rare character reveals and discoveries. | 8 |
| Ease of development | Inventory characters; phased scope. | 7.5 |
| Content expansion | New gems, deposits and maps. | 9 |

Weighted concept score: 84.75/100. Weights in table order: 15%, 10%, 15%, 15%, 10%, 10%, 15%,
10%. This is a subjective design rubric, not an 84.75% chance of success.

### Validation targets (proposed)

| Metric | Planning target | Strong target |
| --- | --- | --- |
| Day 1 retention | 10% | 18%+ |
| Day 7 retention | 2% | 5%+ |
| Day 30 retention | 0.5% | 2%+ |
| Average session | 10 minutes | 15–20 minutes |
| First character | Within 60 seconds | Within 30 seconds |

Research basis: "What Makes a Roblox Game Popular (and Why Short-Term Hits Die)", Dec. 2026,
§§1–7 (uploaded report); earlier project research and scoring discussion. The report cites a
GameAnalytics benchmark sample of games with 1M+ monthly active users; it is not representative
of all launches. Market findings have not been independently re-verified for this proposal.

## 04 / Development plan

Build the smallest fun version; prove the central loop before investing in complex multiplayer
or economy features.

| Stage | Scope and exit criteria |
| --- | --- |
| 1 Prototype | One map, mining trigger, timer, guaranteed starter, basic inventory. Test whether discovery and assignment feel satisfying. |
| 2 Core systems | Rarity tables, level gates, team assignment, Captain unlock, capped offline progress, reliable saving and collection. |
| 3 Social & polish | Co-op deposits, original portraits, mobile-friendly interface, discovery effects, analytics and bug fixes. |
| 4 Test release | Proposed 2–3 maps and 10–20 characters. Observe onboarding, retention, co-play and feedback before expanding. |
| 5 Future expansions | Quick auto-battle, PvE, PvP/plundering, trading and potential auction house; each subject to design and feasibility review. |

Estimated effort: playable prototype roughly 1–2 weeks; focused release roughly 4–8 weeks; full
proposed feature set 3–6+ months. Initial release complexity 5.5/10; the full concept about
7.5/10. These are indicative estimates for experienced development, not a staffing plan.

| Risk | Mitigation |
| --- | --- |
| Boring early mining | Short first excavation; optional active bonuses; satisfying reveal. |
| Rare Captain bottleneck | Gate availability by map, then balance acquisition timing. |
| Data loss / exploitation | Server-authoritative rewards, persistent deposit IDs, reliable save and claim logic. |
| Multiplayer complexity | Keep co-op simple; defer plundering and marketplace security. |
| Art & IP | Create original designs and lore; avoid copying Steven Universe characters or assets. |

## 05 / Collaboration

Open decisions and next steps. A working proposal for discussion, not a locked specification.

### Confirmed direction

Hybrid simulator / idle strategy / adventure RPG; inventory-only gem girls; explorable
level-gated maps; location-dependent rarity; personal automatic mining with optional bonuses;
capped offline assigned mining; return to deposit to collect; rare Captains available on later
maps; Captain-led separate teams; cooperative mining; guaranteed first gem during the tutorial.

### Decisions to refine

| Topic | Question |
| --- | --- |
| Mining rewards | Are ordinary minerals always awarded, or is every excavation a character discovery? |
| Offline mining | How long is the cap? Can a team without a Captain continue while the player is logged out? |
| Captains & teams | How many teams can operate? Is Captain a designated role or a rare trait? Can teams operate across maps? |
| Progression | How are levels earned? What are the map requirements, durations and drop rates? |
| Co-op | How do contributions, reward eligibility, disconnections and offline assignments interact? |
| Combat & economy | What form should quick battles, plundering and trading take? Avoid wagering pending policy review; auction house is optional. |
| Visual style | What original art direction, character roster and discovery presentation fit the game? |

### Suggested collaboration plan

- Agree on the smallest playable prototype and the core art direction.
- Divide responsibilities for Roblox Studio/Luau, map building, character art, UI and testing.
- Prototype the tutorial, first discovery and mining assignment before committing to a larger
  production schedule.

Success criterion for the next milestone: a new player can enter, mine, discover their first gem
and use it to improve mining without external explanation.

## Constraints for this build

- Original characters, worlds and assets only. The roster, portraits and lore are original work;
  no Steven Universe characters, assets or artist-specific styles (the proposal's own Art & IP
  risk line).
- PvP/plundering, trading, auction house and wagering are out of scope for the prototype and
  each needs a design and policy review before it is built.
- Rewards and saves are server-authoritative; QA runs on the local test instance only, never
  against live player data.
- No external funding, roles or ownership terms are assumed by this initiative. No spend or
  publication happens without the operator's Shield-gated sign-off for this run.

## Research evidence (collected automatically)

Use these findings when planning. Cite the URL for any claim you repeat; do not
invent numbers that are not in this evidence.

# Research brief — hidden-gems

- Initiative: `initiatives/hidden-gems.md`
- Generated: 2026-12-07T00:31:35Z
- Queries: `roblox hidden gems project`, `roblox game design`, `roblox design pillar`, `roblox core gameplay loop`, `roblox mining modes`, `roblox first seconds proposed`

Every row below carries the URL it came from. Rows without a source are excluded.

## Trending on Roblox now

| Game | Players now | Rating | Genre | Source |
| --- | --- | --- | --- | --- |
| Snipe For Animals | 137,659 | 96.3% | Simulation | [https://www.roblox.com/games/134649509355224](https://www.roblox.com/games/134649509355224) |
| Half Punch | 60,668 | 92.4% | Action | [https://www.roblox.com/games/73547227876007](https://www.roblox.com/games/73547227876007) |
| [🚇] Find The Anomaly | 21,145 | 88.5% | Survival | [https://www.roblox.com/games/104950695908342](https://www.roblox.com/games/104950695908342) |
| Draw Me! 🎨 | 33,609 | 86.8% | Party & Casual | [https://www.roblox.com/games/80898524797320](https://www.roblox.com/games/80898524797320) |
| Silent Killer Simulator | 24,310 | 82.9% | Shooter | [https://www.roblox.com/games/120256203702735](https://www.roblox.com/games/120256203702735) |
| [CHAPTER 2] Jupiter Incident: 2011 | 15,363 | 85.1% | Survival | [https://www.roblox.com/games/71816964379167](https://www.roblox.com/games/71816964379167) |
| [REVAMP!] Southwest Florida | 10,454 | 90.0% | Simulation | [https://www.roblox.com/games/5104202731](https://www.roblox.com/games/5104202731) |
| untitled monkey game | 52,592 | 82.5% | Survival | [https://www.roblox.com/games/78203199643918](https://www.roblox.com/games/78203199643918) |
| Grow Wings! | 25,404 | 96.4% | Simulation | [https://www.roblox.com/games/135213262003668](https://www.roblox.com/games/135213262003668) |
| DON'T TRUST YOUR FRIENDS [SKINWALKER] | 18,633 | 83.5% | Survival | [https://www.roblox.com/games/123104944483519](https://www.roblox.com/games/123104944483519) |

## Comparable open-source projects (GitHub)

| Repository | Stars | Updated | What it is | Source |
| --- | --- | --- | --- | --- |
| Sleitnick/AeroGameFramework | 224 | 2026-09-28 | AeroGameFramework is a Roblox game framework that makes development easy and fun. The framework is designed to simplify the communication between modules and seamlessly bridge the gap between the server and client. | [https://github.com/Sleitnick/AeroGameFramework](https://github.com/Sleitnick/AeroGameFramework) |
| jaycash619/interactive-systems-lab | 68 | 2026-11-12 | Charlie Barra Portfolio 2026: Game Design, Programming and Interactive Systems Showcase | [https://github.com/jaycash619/interactive-systems-lab](https://github.com/jaycash619/interactive-systems-lab) |
| RobloxChatLauncher/RobloxChatLauncher | 26 | 2026-11-27 | A secure, lightweight launcher designed to restore in-game communication and bring back the co-op gameplay Roblox removed behind facial and ID verification. | [https://github.com/RobloxChatLauncher/RobloxChatLauncher](https://github.com/RobloxChatLauncher/RobloxChatLauncher) |

## Tooling (GitHub)

| Repository | Stars | Updated | What it is | Source |
| --- | --- | --- | --- | --- |
| Sleitnick/Knit | 631 | 2026-12-04 | Lightweight game framework for Roblox | [https://github.com/Sleitnick/Knit](https://github.com/Sleitnick/Knit) |
| rojo-rbx/rbxlx-to-rojo | 301 | 2026-12-04 | Tool to one time convert Roblox places to Rojo projects | [https://github.com/rojo-rbx/rbxlx-to-rojo](https://github.com/rojo-rbx/rbxlx-to-rojo) |
| AJAY94633/signal-run-relay | 70 | 2026-11-12 | Cooperative Luau Relay Game Framework for Cubacadabra Worlds 2026 | [https://github.com/AJAY94633/signal-run-relay](https://github.com/AJAY94633/signal-run-relay) |
| emnaghorbel65-cpu/Roblox-CLI-Generator | 68 | 2026-11-12 | Best Roblox Rojo CLI Project Generator 2026 | [https://github.com/emnaghorbel65-cpu/Roblox-CLI-Generator](https://github.com/emnaghorbel65-cpu/Roblox-CLI-Generator) |
| felixscd/Roblox-Project-Foundation | 68 | 2026-11-12 | Roblox Default Project Template 2026: Quick Start Boilerplate for New Games | [https://github.com/felixscd/Roblox-Project-Foundation](https://github.com/felixscd/Roblox-Project-Foundation) |
| yahyaadraoui88-cell/Roblox-Project-Forge | 68 | 2026-11-12 | Clean Roblox Game Framework 2026: Scalable Module Architecture for Pro Developers | [https://github.com/yahyaadraoui88-cell/Roblox-Project-Forge](https://github.com/yahyaadraoui88-cell/Roblox-Project-Forge) |
| narenkarthikeyanu999/charmed-recess | 68 | 2026-11-12 | Cooperative Spell-Casting Game Framework 2026: Build Kid-Friendly Luau Worlds | [https://github.com/narenkarthikeyanu999/charmed-recess](https://github.com/narenkarthikeyanu999/charmed-recess) |
| sahrul-rgb/typed-fish-framework | 68 | 2026-11-12 | Best Typed Roblox Framework 2026: Fish-Inspired ECS Game Engine on GitHub | [https://github.com/sahrul-rgb/typed-fish-framework](https://github.com/sahrul-rgb/typed-fish-framework) |

## Videos (YouTube)

_No video rows were collected._

## Articles (web)

_No article rows were collected._

## What this does not prove

- Player counts are a single snapshot of the Roblox Discover endpoint, not retention or revenue.
- A game appearing in a Discover sort means Roblox surfaced it today; it does not explain why.
- GitHub stars measure attention, not quality, licensing safety or fitness for this concept.
- Reading a repository is not permission to copy its code or assets; licence and originality
  still apply (see the department playbook Hard Rules).
- Nothing here is a model summary: rows without a source URL are dropped, and a source that
  failed is listed under "Skipped" rather than filled in.

## Skipped sources

- youtube: YOUTUBE_API_KEY is not set
- web search: LEAD_SEARCH_CMD is not set

## Sources

- [Snipe For Animals](https://www.roblox.com/games/134649509355224) — Roblox Discover, trending snapshot
- [Half Punch](https://www.roblox.com/games/73547227876007) — Roblox Discover, trending snapshot
- [[🚇] Find The Anomaly](https://www.roblox.com/games/104950695908342) — Roblox Discover, trending snapshot
- [Draw Me! 🎨](https://www.roblox.com/games/80898524797320) — Roblox Discover, trending snapshot
- [Silent Killer Simulator](https://www.roblox.com/games/120256203702735) — Roblox Discover, trending snapshot
- [[CHAPTER 2] Jupiter Incident: 2011](https://www.roblox.com/games/71816964379167) — Roblox Discover, trending snapshot
- [[REVAMP!] Southwest Florida](https://www.roblox.com/games/5104202731) — Roblox Discover, trending snapshot
- [untitled monkey game](https://www.roblox.com/games/78203199643918) — Roblox Discover, trending snapshot
- [Grow Wings!](https://www.roblox.com/games/135213262003668) — Roblox Discover, trending snapshot
- [DON'T TRUST YOUR FRIENDS [SKINWALKER]](https://www.roblox.com/games/123104944483519) — Roblox Discover, trending snapshot
- [Sleitnick/AeroGameFramework](https://github.com/Sleitnick/AeroGameFramework) — GitHub repository
- [jaycash619/interactive-systems-lab](https://github.com/jaycash619/interactive-systems-lab) — GitHub repository
- [RobloxChatLauncher/RobloxChatLauncher](https://github.com/RobloxChatLauncher/RobloxChatLauncher) — GitHub repository
- [Sleitnick/Knit](https://github.com/Sleitnick/Knit) — GitHub repository
- [rojo-rbx/rbxlx-to-rojo](https://github.com/rojo-rbx/rbxlx-to-rojo) — GitHub repository
- [AJAY94633/signal-run-relay](https://github.com/AJAY94633/signal-run-relay) — GitHub repository
- [emnaghorbel65-cpu/Roblox-CLI-Generator](https://github.com/emnaghorbel65-cpu/Roblox-CLI-Generator) — GitHub repository
- [felixscd/Roblox-Project-Foundation](https://github.com/felixscd/Roblox-Project-Foundation) — GitHub repository
- [yahyaadraoui88-cell/Roblox-Project-Forge](https://github.com/yahyaadraoui88-cell/Roblox-Project-Forge) — GitHub repository
- [narenkarthikeyanu999/charmed-recess](https://github.com/narenkarthikeyanu999/charmed-recess) — GitHub repository
- [sahrul-rgb/typed-fish-framework](https://github.com/sahrul-rgb/typed-fish-framework) — GitHub repository

