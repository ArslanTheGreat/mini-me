# STAMINA

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Master: "a stamina bar pops up liek a really small white one veritcally beside the player that goes down whiel running and thas how long u can run until ur forced to only bbe able to walk until the bar fills again".

## 1. Where it lives

A new `client/StaminaBar.luau` owns the bar and the stamina number. `PlayerMoves` stays the only sprint input and speed owner; it asks `StaminaBar.canSprint()` before it allows sprint. The bar is a `BillboardGui` on the character's root, not a `ScreenGui` panel. It is not in `HudLayout` or any HUD file: `HudLayout` is the shared screen-space layout for HUD panels, and a world bar tied to the character must not move HUD panels or touch Boofy's HUD.

At 720 × 1280 the bar is **4 px wide and 48 px tall**, with 2 px rounded ends. It sits **2.2 studs to the character's right and 0.4 studs up**. It is small on purpose: no panel, no backing plate, no text.

## 2. The numbers

- **8.0 s** of sprint at 26 empties a full bar.
- **6.0 s** refills an empty bar to full.
- Refill starts only after **0.6 s** with no sprint input.
- The forced walk lasts until the bar is **full again**, not a part refill.
- A full bar lasts **8.0 s** at steady sprint 26. The 0.53 s burst at 29 drains 1.12×, so it costs about **0.06 s extra**; a burst start empties in about **7.94 s**.

## 3. The rule

While the bar is not empty, sprint works exactly as it does now. When it reaches zero, sprint input is refused and the player walks at 18. It stays refused until the bar is full. Refill runs at the same rate whether the player walks or stands still. A refused sprint press does not reset the 0.6 s pause; the player is already not sprinting.

## 4. The look

White, thin, rounded ends, low transparency. The fill is white at 0.15 transparency; the empty track is the same white at 0.55 transparency. It fades in at 0.15 s when it first drains, stays visible while it is not full, and fades out over about 1 s after it is full. No text, no numbers, no icon. It never reads or writes the camera.

## 5. What must not change

Walk 18, sprint 26, the 29/0.53 burst, the locked turn, the wind, the footsteps, the HUD, and Boofy's files. The bar must never read or write `workspace.CurrentCamera`, `Camera.CFrame`, or any camera property.

## 6. Proof

Print `HG_Stamina` (0 to 1), `HG_StaminaState` (`run`, `forced`, `refill`), and the elapsed seconds. Hold sprint from full: the bar reaches 0 at **8.0 s** (about **7.94 s** with the burst). Stop and wait 0.6 s: the bar reaches full at **6.0 s**. Take one frame while running at 26 with the bar beside the character, and one frame while walking at 18 after it emptied, with the bar still visible and `HG_Sprint` false.
