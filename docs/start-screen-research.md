# Start screen research — Hidden Gems (December 2026)

Status: **design research, not a playtest.** Retrieved 2026-12-09. This dossier is the
evidence behind [`assets/specs/start-screen.md`](../projects/hidden-gems/assets/specs/start-screen.md)
and the first screen in [`StartScreen.luau`](../projects/hidden-gems/src/client/StartScreen.luau).

The question was narrow: what should the first ten seconds do for a Roblox player who may
leave in one tap? The answer is not a longer intro. It is a fast, legible promise of the
loop, one obvious action, and proof that the world remembers the player.

## Sources

| # | Source | What it says | How it is used |
| --- | --- | --- | --- |
| 1 | [Roblox — Onboarding](https://create.roblox.com/docs/production/game-design/onboarding) | Successful onboarding teaches the essentials, gets to the fun quickly and leaves players wanting more. New players decide within minutes. | One sentence of fantasy, one research promise, one PLAY action. No tutorial wall. |
| 2 | [Roblox — Engagement](https://create.roblox.com/docs/production/analytics/engagement) | Ensure players have fun in the first five minutes; avoid long tutorials; make learning contextual and action-based. | The screen hands control to the world immediately; the first vein hint is contextual and appears after PLAY. |
| 3 | [Roblox — Retention](https://create.roblox.com/docs/production/analytics/retention) | A complex or time-consuming FTUE hurts retention; aim for fun in five minutes or less, and preview progress. | The research card previews the 28-note guide, 21 gems and six bands, plus the player's own live counter. |
| 4 | [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) | Use hierarchy, larger/bolder titles, contrast and feedback for hover, pressed and released states. Motion draws attention but must be used in moderation. | HIDDEN GEMS dominates; PLAY has hover, press, release, glow and sound; shards are low-contrast decoration. |
| 5 | [Roblox — Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design) | Support multiple inputs, responsive layouts, dynamic sizing and legibility on the smallest expected screen. | Scale-capped title, clamped card and button, compact layout under 600 px height, keyboard, gamepad and touch. |
| 6 | [Roblox — Position and size](https://create.roblox.com/docs/ui/position-and-size) | Mobile controls reserve the bottom-left and bottom-right corners; frequent buttons must stay in comfortable thumb zones. | PLAY is centred at 74–80% height, never in a bottom corner. The HUD waits behind the screen. |
| 7 | [Roblox — Accessibility](https://create.roblox.com/docs/production/publishing/accessibility) | `GuiService.ReducedMotionEnabled` maps the Reduce Motion setting; tweens should snap or fade instead of moving. Text needs size and contrast. | Reduced motion removes the burst, ambient drift, pulse and positional tweens; content fades and the title rests at its final state. |
| 8 | [Roblox — Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) | Personalised thumbnails produced an average +8.5% qualified play-through rate in testing. Theme and colour help players decide. A dark theme is explicitly shown as a valid expression. | The screen uses the game's existing dark-glass/gold identity rather than a generic bright template. The numbers are discovery evidence, not a prediction for this screen. |
| 9 | [Roblox — Home update, 29 July 2026](https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571) | Games with gameplay video saw up to +39% playtime from Recommended For You in May–July 2026 tests. | Confirms that a truthful preview of the real loop matters more than a cinematic promise. The start screen must show the actual Field Guide promise. |
| 10 | [Simplified — Roblox UI design](https://simplified.media/guides/roblox-ui-design) | Recommends a 44 × 44 px minimum touch target, visible hover/pressed states and `Activated` for touch. | PLAY is 238–360 px wide and 64–72 px high. The screen uses `Activated`, not a mouse-only click. |

The 44 px baseline is a cross-platform accessibility baseline, not a Roblox-only number. The
official UI and adaptive docs require legibility and input fluidity but do not pin one minimum
in those pages, so the implementation takes the stricter common value.

## Findings

1. **The first screen must not become the tutorial.** The official guidance repeats the same
   three ideas: teach only what is needed, reach fun quickly, and avoid a long tutorial. A
   start screen with a Play button is a doorway, not a lesson. The teaching stays contextual:
   the first-vein toast appears after PLAY, when the player is in the world.
2. **Research is the differentiator, so it belongs in the first promise.** The game already
   has a 28-note Field Guide, 21 gem signatures, six marine bands, cards and Muse bonds. The
   start screen names and counts them instead of hiding them behind a menu. This makes the
   research loop visible before the first swing and gives a returning player a reason to press
   PLAY: their own field-note progress is already on the card.
3. **One action beats a menu.** The screen has exactly one button. There is no settings,
   credits, shop or second "continue" path competing with PLAY. This matches the hierarchy
   guidance and keeps the first decision at one tap.
4. **Dark glass and gold are the game's own language.** The HUD, cards and abyss UI already
   use deep navy, cyan and gold. The start screen reuses that palette. The thumbnail research
   supports a coherent, relevant theme; it does not say every game should be dark.
5. **Motion should sell the pop, then get out of the way.** Letters pop with a Back-Out
   stagger, a small shard burst frames the title, and the button has a slow glow. The research
   card and Play button do not move after entrance. Motion that delays the action is a cost,
   not a feature.
6. **Reduced motion is a first-class branch, not a cleanup.** Roblox exposes
   `GuiService.ReducedMotionEnabled`; the docs recommend time 0 or a fade. The screen checks
   the property at creation and listens for changes. It cancels ambient tweens, settles the
   letters, removes the burst and pulse, and keeps the UI static. No gameplay state changes.
7. **Safe areas and touch targets are design constraints.** PLAY sits in the centre-lower third,
   not the reserved corners, and the card is clamped so it does not touch the edges. The
   screen uses the default safe insets (`IgnoreGuiInset = false`), so the Roblox top bar and
   device cutouts are outside the layout.

## Research as a core loop

The existing loop is: **enter a band → observe a landmark, creature or seam → record a field
note → earn a first-find reward → open a card / deepen a Muse bond → go deeper.** The start
screen makes that loop explicit in three ways:

- It counts the authored research: **28 field notes, 21 gems, six marine bands**, generated
  from the same pure modules the runtime uses.
- It shows the live **FIELD NOTES n / 28** progress from the server-owned `CodexFound` and
  `CodexAll` attributes, so the player's own research is visible before the world loads in
  front of them.
- It rotates four **research prompts** that point at the Field Guide, the six marine bands,
  the card/Muse bond and the server-tracked mythical meetings. They invite observation; they
  do not grant rewards or reveal coordinates.

The screen does not invent a new research currency, a quest marker or a second progression
system. The core loop already owns those rewards. The screen only makes the loop legible.

## What this research does not prove

- No Roblox viewport, physical phone, tablet or console was available in this chat. The
  layout is specified and statically checked, not seen.
- No A/B test has run. The +8.5% and +39% figures belong to Roblox's thumbnail and video
  tests, not to this start screen. They are context for "show the real loop", not a forecast.
- The 5-minute guidance is a design target, not a measurement of this game.
- The start screen cannot fix a slow first vein or a confusing HUD. Those are live-play
  questions for the first Studio session.

## Measurement plan (when a live test exists)

| Question | Signal | Target / use |
| --- | --- | --- |
| Does the screen cost players? | Time from `HiddenGemsStart` shown to `Activated` | Median under 10 s; investigate a long tail. |
| Do players understand the promise? | First-vein interaction within 5 minutes | Compare with and without the research card copy. |
| Does research read as core? | Field Guide opens and first note found in session 1 | If low, the card copy is not landing. |
| Does the screen retain? | D1 and qualified play-through rate | Compare cohorts, not a single week. |
| Does reduced motion work? | Manual check with Reduce Motion on | No burst, no drift, no pulse, instant content. |

No analytics code was added for this pass. A start screen that silently ships an untested
tracking call would be a larger change than the request.
