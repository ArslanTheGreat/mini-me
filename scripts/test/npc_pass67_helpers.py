"""Helpers for NPC audit pass 67 (TEST ONLY)."""
from __future__ import annotations

from npc_pass63_helpers import (
    ROOT, PAIRS, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, GUIDANCE_BETA, GUIDANCE_MAP,
    TALKBOX_BETA, TALKBOX_MAP, READ_ONLY_NAMES, read, flat, guidancehud, talkbox,
    hudlayout, manifest, crosses, publish_rect, guard_changed, sha256,
)
from npc_pass64_helpers import attrs_for, published, bottom_bar, guide_panel, top_bar, red_banner, small_hint, bag_rect, talk_base, fit_live
from npc_pass65_helpers import travel_line
from npc_pass66_helpers import DEEPWELL_BETA, DEEPWELL_MAP, deepwell_prompt, deepwell_src, live_rect, fit_four, pairwise_clear, inside_view

PASS67_MARKERS = ("Pass 67 target 1", "Pass 67 target 2", "Pass 67 target 3", "Pass 67 target 4")


def page_open_model(kind, edge=None, reveal=False, fieldbag=False, cards_collection=False):
    """Model pageOpenNow() for card page, shop and outfitters."""
    if kind == "card":
        return edge == "CARDS" or reveal or cards_collection
    if kind == "shop":
        return edge in ("SHOP", "Gear") or fieldbag
    if kind == "outfitters":
        return edge in ("Gear", "OUTFITTERS") or fieldbag
    return bool(edge) or reveal or fieldbag or cards_collection


def page_close_order(kind, in_range_at_close=True):
    """Open page hides prompt; close shows once only when prompt was shown and still in range."""
    selected = True
    page_open = True
    in_range = True
    visible = False
    shows = 0

    def refresh():
        nonlocal visible, shows
        want = selected and in_range and not page_open
        if want and not visible:
            shows += 1
        visible = want
        return visible

    refresh()
    refresh()
    open_state = visible
    # page stays open a while
    for _ in range(5):
        refresh()
    still_hidden = visible
    page_open = False
    in_range = in_range_at_close
    refresh()
    after_close = visible
    refresh()
    after_second = visible
    return {
        "open": open_state,
        "still_hidden": still_hidden,
        "after_close": after_close,
        "after_second": after_second,
        "shows": shows,
    }


def travel_wait_model(travel_away_mid_wait=False):
    """Prompt waits for the visible travel wait line; travel away mid-wait stops clean."""
    selected = True
    in_range = True
    wait_line = True
    page_open = False
    visible = False
    shows = 0

    def refresh():
        nonlocal visible, shows
        want = selected and in_range and not page_open and not wait_line
        if want and not visible:
            shows += 1
        visible = want
        return visible

    refresh()
    while_wait = visible
    if travel_away_mid_wait:
        selected = False  # PromptHidden fired when the player travelled away
        refresh()
        wait_line = False
        refresh()
        after_line_clear = visible
        return {
            "while_wait": while_wait,
            "after_line_clear": after_line_clear,
            "shows": shows,
            "ghost": after_line_clear,
        }
    wait_line = False
    refresh()
    after_wait = visible
    refresh()
    return {
        "while_wait": while_wait,
        "after_wait": after_wait,
        "after_second": visible,
        "shows": shows,
        "ghost": False,
    }


def arbitration_model(well_dist, npc_dist, well_in_range=True, npc_in_range=True,
                      page_open=False, wait_line=False, selected_well=True,
                      npc_shown=True):
    """Pass 67 target 2: nearer prompt wins, other is suppressed, no stacked or lost prompt."""
    well_candidate = selected_well and well_in_range and not page_open and not wait_line
    other_nearer = npc_shown and npc_in_range and npc_dist <= well_dist
    well_visible = well_candidate and not other_nearer
    npc_suppressed = well_visible and npc_shown and npc_in_range
    npc_visible = npc_shown and npc_in_range and not npc_suppressed
    return {
        "well_visible": well_visible,
        "npc_visible": npc_visible,
        "npc_style": "Custom" if npc_suppressed else "Default",
        "shown": int(well_visible) + int(npc_visible),
    }


def plan_rects_320():
    """Real HudLayout.plan rects at 320x568 for stick, jump and two-row bottom bar."""
    w, h = 320, 568
    gap, side = 5, 44
    cols, row_gap, stick_end = 3, 5, 51
    jump_left = max(stick_end + side, w - 95)
    block_w = cols * side + (cols - 1) * gap
    block_h = 2 * side + row_gap
    bx = int((stick_end + ((jump_left - stick_end) - block_w) / 2) // 1)
    by = int((h - 4 - block_h) // 1)
    bar = (bx, by, block_w, block_h)
    buttons = []
    for i in range(6):
        col = i % cols
        row = i // cols
        buttons.append((bx + col * (side + gap), by + row * (side + row_gap), side, side))
    # HudLayout.plan: w = 308, x = 6, baseY = h - e - t - g = 512
    plan_w = 308
    x = (w - plan_w) // 2
    base_y = h - 6 - 44 - 6
    stick = (x, base_y - side, side, side)
    jump = (x + plan_w - side, base_y - side, side, side)
    return {"stick": stick, "jump": jump, "bar": bar, "buttons": buttons}


def cards_button_rect():
    """Party edge card slot from GirlCardsClient at 320x568: right edge, y 160 + 20."""
    return (208, 180, 96, 140)


def tap_hits(rect, x, y):
    return rect[0] <= x < rect[0] + rect[2] and rect[1] <= y < rect[1] + rect[3]


def tap_model(w, h, x, y, gui_enabled):
    """A visible prompt button captures only taps inside its rect; others reach the camera."""
    button = deepwell_prompt(w, h)
    hit = gui_enabled and tap_hits(button, x, y)
    return {"button_hit": hit, "reaches_camera": not hit}
