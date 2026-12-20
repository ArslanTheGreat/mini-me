"""Helpers for NPC audit pass 66 (TEST ONLY)."""
from __future__ import annotations

from npc_pass63_helpers import (
    ROOT, PAIRS, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, GUIDANCE_BETA, GUIDANCE_MAP,
    TALKBOX_BETA, TALKBOX_MAP, READ_ONLY_NAMES, read, flat, guidancehud, talkbox,
    hudlayout, manifest, crosses, publish_rect, guard_changed, sha256,
)
from npc_pass64_helpers import (
    attrs_for, published, bottom_bar, guide_panel, top_bar, red_banner,
    small_hint, bag_rect, talk_base, fit_live,
)
from npc_pass65_helpers import travel_line

DEEPWELL_BETA = "projects/hidden-gems-beta/src/client/DeepWellClient.luau"
DEEPWELL_MAP = "projects/hidden-gems/Client/DeepWellClient.luau"
DEEPWELL_PROMPT_Y = 110
DEEPWELL_PROMPT_H = 44
AWAY_SECONDS = 30


def deepwell_src():
    return flat(read(DEEPWELL_BETA))


def deepwell_prompt(w, h):
    """Pass 66 Deep Well prompt button rect: centered, y 110, 44 px, same width rule as panel."""
    width = min(340, max(160, w - 24))
    return ((w - width) / 2, DEEPWELL_PROMPT_Y, width, DEEPWELL_PROMPT_H)


def live_rect(gui_enabled, visible, text, x, y, w, h):
    """Model liveTravelLine / liveDeepWellPrompt nulling for hidden, empty or malformed."""
    if not gui_enabled or not visible:
        return None
    if not isinstance(text, str) or not text.strip():
        return None
    if not all(isinstance(v, (int, float)) for v in (x, y, w, h)):
        return None
    if w <= 0 or h <= 0:
        return None
    return (x, y, w, h)


def fit_four(w, h, attrs, travel, well):
    """Pass 66 talk box fit: clear of guide, hint banner, live travel line, Deep Well prompt, bar."""
    r, guide_rect, top, banner, bag, bar, two_row = talk_base(w, h)
    gp = guide_panel(w, h)
    small = small_hint(w, h)
    pub = published(attrs)
    banner_hit = pub is not None and crosses(r, pub)
    travel_hit = travel is not None and crosses(r, travel)
    well_hit = well is not None and crosses(r, well)
    if not crosses(r, gp) and not banner_hit and not travel_hit and not well_hit:
        return r, gp, two_row, pub, travel, well
    candidates = [
        (r[0], gp[1] - 8 - r[3], r[2], r[3]),
        (r[0], gp[1] + gp[3] + 8, r[2], r[3]),
    ]
    if pub is not None:
        candidates.append((r[0], pub[1] + pub[3] + 8, r[2], r[3]))
        candidates.append((r[0], pub[1] - 8 - r[3], r[2], r[3]))
    if travel is not None:
        candidates.append((r[0], travel[1] - 8 - r[3], r[2], r[3]))
        candidates.append((r[0], travel[1] + travel[3] + 8, r[2], r[3]))
    if well is not None:
        candidates.append((r[0], well[1] - 8 - r[3], r[2], r[3]))
        candidates.append((r[0], well[1] + well[3] + 8, r[2], r[3]))
    for c in candidates:
        inside = c[0] >= 12 and c[1] >= 12 and c[0] + c[2] <= w - 12 and c[1] + c[3] <= h - 12
        clear = not crosses(c, gp)
        clear = clear and not crosses(c, top)
        clear = clear and not crosses(c, banner)
        clear = clear and not crosses(c, small)
        if pub is not None:
            clear = clear and not crosses(c, pub)
        if travel is not None:
            clear = clear and not crosses(c, travel)
        if well is not None:
            clear = clear and not crosses(c, well)
        clear = clear and not crosses(c, bar)
        if inside and clear:
            return c, gp, two_row, pub, travel, well
    return None, gp, two_row, pub, travel, well


def pairwise_clear(*rects):
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            if crosses(rects[i], rects[j]):
                return False
    return True


def inside_view(w, h, rect, margin=0):
    return (rect[0] >= margin and rect[1] >= margin
            and rect[0] + rect[2] <= w - margin and rect[1] + rect[3] <= h - margin)


def blocker_key(attrs, travel, well):
    def key(rect):
        return "none" if rect is None else "%.2f,%.2f,%.2f,%.2f" % rect
    pub = published(attrs)
    return key(pub) + "|" + key(travel) + "|" + key(well)


def watch_place(old_key, new_key, visible):
    """Model watch(): update key; call place exactly once only when key changed and box is visible."""
    places = 0
    key = old_key
    if key is None:
        key = new_key
    elif key != new_key:
        key = new_key
        if visible:
            places += 1
    return key, places


def away_return(seconds):
    """Prompt held while NPC is away for `seconds`, then NPC returns in range before expiry."""
    held_release = True
    held_gate = True
    enabled = False
    away_since = 0.0
    talk_open = False
    ghost = False
    opens = 1
    expired = False
    if seconds >= AWAY_SECONDS:
        expired = True
        held_release = False
        held_gate = False
        away_since = None
        enabled = True
    talkable_on_return = False
    if not expired:
        enabled = True
        held_release = False
        held_gate = False
        away_since = None
        talkable_on_return = True
        opens += 1
        talk_open = True
        enabled = False
    return {
        "expired": expired,
        "held_release": held_release,
        "held_gate": held_gate,
        "away": away_since is not None,
        "talkable_on_return": talkable_on_return,
        "enabled": enabled,
        "opens": opens,
        "talk_open": talk_open,
        "ghost": ghost,
        "stuck": held_release or held_gate or away_since is not None,
    }


def away_expire(seconds, alive=True):
    """Prompt held while NPC is away for `seconds`; expire at 30 seconds clean."""
    held_release = True
    held_gate = True
    enabled = False
    away_since = 0.0
    ghost = False
    talk_open = False
    opens = 1
    expired = False
    if seconds >= AWAY_SECONDS:
        expired = True
        held_release = False
        held_gate = False
        away_since = None
        if alive:
            enabled = True
    return {
        "expired": expired,
        "held_release": held_release,
        "held_gate": held_gate,
        "away": away_since is not None,
        "enabled": enabled,
        "opens": opens,
        "talk_open": talk_open,
        "ghost": ghost,
        "stuck": held_release or held_gate or away_since is not None,
    }


def guidance_queue_after_page(hints, page_seconds):
    """Card page stays open: hints queue with no banner; after close one at a time in order."""
    queue = list(hints)
    shown = []
    active_banner = False
    busy = False
    while page_seconds > 0:
        page_seconds -= 0.25
    before = {"shown": list(shown), "queue": list(queue), "banner": active_banner}
    snapshots = []

    def next_hint():
        nonlocal busy, active_banner
        if busy or not queue:
            return None
        busy = True
        hint = queue.pop(0)
        shown.append(hint)
        active_banner = True
        return hint

    next_hint()
    snapshots.append((list(shown), list(queue), busy))
    while busy or queue:
        busy = False
        next_hint()
        snapshots.append((list(shown), list(queue), busy))
    return before, shown, snapshots
