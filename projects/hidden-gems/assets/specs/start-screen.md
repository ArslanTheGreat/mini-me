# Hidden Gems — start screen spec (v59.1)

Status: **authored before the screen code.** Runtime owner: `src/client/StartScreen.luau`. Geometry: `src/shared/StartScreenLayout.luau`.
Copy and counters: `src/shared/StartScreenData.luau`. Research: [`docs/start-screen-research.md`](../../../../docs/start-screen-research.md).

This is a UI Hero / Turnaround / Exploded sheet, not a mesh sheet. It keeps the same
seven-point contract as the world assets: the Hero view is absolute ground truth, and every
other view or number must agree with it.

## Hero view

One frame at 1920 × 1080. A dark glass field fills the screen, a cyan horizon cuts the lower
third, and a huge, barely visible 45° gem sits behind the masthead. **HIDDEN** is white,
**GEMS** is gold, both in ten individually popped letters. A single line of frontier copy sits
under the title. A dark research card carries the live field-note count and one research
prompt. One gold **PLAY** button is the only action. A small field-division line closes the
bottom.

The Hero view is the first tap: a player can read the promise and enter the world without a
tutorial, a second screen or a menu. If a smaller layout, a tween or a copy variant disagrees
with this framing, the Hero view wins.

## Turnaround view

| View | What must read |
| --- | --- |
| Phone portrait, 390 × 844 | Title at 25% height; research card at 57%; PLAY at 80%; all inside the safe area and away from the bottom thumbstick / jump corners. |
| Phone landscape, 844 × 390 | Compact layout: title 18%, card 55% with 150 px height, PLAY at 82%, footer 98%; no overlap, proved by `StartScreenLayout.spec.luau`. |
| Tablet / desktop, 1920 × 1080 | Centred 620 px card, 360 × 72 px button, title scale capped at 0.95 so it does not collide with the kicker. |
| Gamepad / keyboard | PLAY is selectable, `GuiService.SelectedObject` is set on gamepad, Return and Space also activate it. `Activated` handles touch and mouse. |
| Reduced motion | No burst, no floating shards, no button pulse and no positional tween. Content snaps in; the title rests at scale 1 and rotation 0. |

## Exploded structural view

| Layer | Instances | Rule |
| --- | --- | --- |
| Backdrop | `HeroBackdrop` + vertical `UIGradient` | Full safe-area frame; no texture download. |
| Atmosphere | `Atmosphere` CanvasGroup, horizon, halo, gem mark, 7 shards | Decoration only; `ZIndex` 1–2, never intercepts input. |
| Content | `HeroContent` CanvasGroup | Fades in as one group; owns every readable element. |
| Masthead | Kicker, two title rows, 10 letter labels, subtitle | Each letter has its own `UIScale`, rotation and delayed Back-Out pop. |
| Research card | 280–620 × 150 px panel, 6 labels, progress bar | Shows the real 28 notes / 21 gems / 6 bands counters and the live `CodexFound` / `CodexAll` progress. |
| Call to action | Glow frame + `TextButton` + stroke + 7 px play notch | Minimum hit box 238 × 64 px; normal 360 × 72 px; one visible action only. |
| Input shield | 1 transparent `TextButton` named `ClickShield` | Sinks clicks aimed at the world behind the title; no label, no action. |
| Footer | Hint and field-division line | No links, no technical version, no second action. |

## Seven-point numerical contract

1. **Overview** — one `ScreenGui` named `HiddenGemsStart`, `ResetOnSpawn = false`,
   `IgnoreGuiInset = false`, `DisplayOrder = 50`. Root fills the screen. The content column is
   centred: title 25% from the top in the normal layout (18% compact), research card
   56% (55% compact), PLAY 74% (82% compact), footer 95% (98% compact).
2. **Proportions** — title type 88 px / 66 px, kicker 12 px, subtitle 14–16 px, research title
   11 px, stats 10 px, note 13 px, progress 9 px, button 28 px, footer 9 px. Card width is 86%
   of the viewport, clamped to 280–620 px and always 150 px high. Button width is 72% of the
   viewport, clamped to 238–360 px, and 72 px high in the normal layout or 56 px in compact.
   No reading text is smaller than 9 px at design size; the note is 13 px.
3. **Parts** — 1 ScreenGui, 2 CanvasGroups, 1 backdrop, 1 horizon, 1 halo, 1 gem mark,
   7 ambient shards, 1 kicker, 10 title letters, 1 subtitle, 1 card, 1 accent, 6 card labels
   (title, tag, stats, note kicker, note, progress), 1 progress bar + fill, 1 button glow,
   1 `TextButton`, 1 stroke, 1 play notch, 1 transparent click shield, 1 hint, 1 footer.
   Burst shards are temporary and destroyed after 1 second.
4. **Palette and material** — backdrop `#04080E`, deep panel `#0C1822`, ink `#050A10`,
   gold `#FFD46A`, amber `#FF9E3A`, cyan `#57E2EC`, white `#F0F6F8`, muted `#9AB1BC`.
   Flat UI only; no material, texture or image asset is required.
5. **Glow and particles** — the halo sits at 0.82 transparency, the gem mark at 0.955, ambient
   shards at 0.38–0.48, the button glow pulses between 0.80 and 0.46. All glow is local UI; no
   light, particle emitter or reward-bearing instance is created.
6. **Articulation** — letter scales 0.35 → 1, rotation ±9° → 0° over 0.46 s Back-Out with a
   0.12 s + 0.035 s/letter stagger. The burst runs 0.85 s Quart-Out. Ambient shards drift for
   3.2–5 s and reverse. The button pulse is 1.8 s. Research copy swaps every 5 s. Reduced
   motion sets all of these to their end state, and the button only changes colour/stroke.
7. **Conflict resolution** — the Hero view is absolute ground truth. A layout, tween or copy
   change that hides the PLAY action, overlaps the research card, puts the only action in a
   reserved mobile corner, gives the client gameplay authority, or promises a different
   frontier loses. The screen reads `CodexFound` / `CodexAll`; it never writes an attribute,
   fires a remote or creates a reward.

## Research contract

The research card is part of the core loop promise, not a slogan:

- It shows the **real** counts from `Discoveries.count()`, `AssetForge.coverage().gems` and
  `#Abyss.zones()`, so the numbers cannot drift from the game.
- It shows live `CodexFound / CodexAll`, so a returning player sees progress before PLAY.
- Its four prompts name the Field Guide, the six marine bands, the card/Muse bond and the
  server-tracked mythical meetings. It never replaces the guide, grants a reward or marks a
  location.
- Copy rules: sentence case for body, short lines, no coordinates, no fake urgency, no
  unverified claim about drop rates or playtime.

## Acceptance checks

- `StartScreenLayout.spec.luau` proves six viewports, including **844 × 390** and **600 × 600**,
  have no overlapping bands and keep PLAY at 44 px or more.
- `StartScreen.spec.luau` proves the counters and prompts resolve.
- `test_hidden_gems_start_screen.py` proves the client wiring, the single Play action, the
  reduced-motion branch, the no-authority rule and the presence of this sheet and its research.
- `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test` passes.
- The screen has **not** been seen in a Roblox viewport or on a physical phone in this chat.
  That is still a manual check.
