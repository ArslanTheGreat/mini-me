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
