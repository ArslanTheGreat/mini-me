"""Helpers for NPC audit pass 65 (TEST ONLY)."""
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


def npctalk():
    return flat(read(PAIRS["NpcTalk.luau"][0]))


def travel_line(w, h):
    """Live HG_TravelLine rect from TravelDoorsClient: 0.86 height, 44 px, anchor bottom."""
    width = min(340, max(160, w - 24))
    return ((w - width) / 2, h * 0.86 - 44, width, 44)


def fit_live_travel(w, h, attrs, travel):
    """Pass 65 talk box fit: clear of guide, banner, live travel line, banner and bar."""
    r, guide_rect, top, banner, bag, bar, two_row = talk_base(w, h)
    gp = guide_panel(w, h)
    small = small_hint(w, h)
    pub = published(attrs)
    banner_hit = pub is not None and crosses(r, pub)
    travel_hit = travel is not None and crosses(r, travel)
    if not crosses(r, gp) and not banner_hit and not travel_hit:
        return r, gp, two_row, pub, travel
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
    for c in candidates:
        inside = c[0] >= 12 and c[1] >= 12 and c[0] + c[2] <= w - 12 and c[1] + c[3] <= h - 12
        clear = not crosses(c, gp)
        clear = clear and not crosses(c, top)
        clear = clear and not crosses(c, banner)
        clear = clear and not crosses(c, small)
        if pub is not None:
            clear = clear and not crosses(c, pub)
        clear = clear and not crosses(c, bar)
        if travel is not None:
            clear = clear and not crosses(c, travel)
        if inside and clear:
            return c, gp, two_row, pub, travel
    return None, gp, two_row, pub, travel


def pairwise_clear(*rects):
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            if crosses(rects[i], rects[j]):
                return False
    return True


def inside_view(w, h, rect, margin=0):
    return (rect[0] >= margin and rect[1] >= margin
            and rect[0] + rect[2] <= w - margin and rect[1] + rect[3] <= h - margin)


def guidance_before_close(hints, attrs):
    """Hints arriving while the card page is open stay queued; no banner is active."""
    queue = list(hints)
    return {
        "shown": [],
        "queue": queue,
        "active": attrs_for(False, True, True, publish_rect(320))["active"],
    }


def guidance_after_close(hints):
    """After the page closes, show one hint, then wait for its timer before the next."""
    queue = list(hints)
    shown = []
    busy = False

    def show_next():
        nonlocal busy
        if busy or not queue:
            return
        busy = True
        shown.append(queue.pop(0))

    show_next()
    after_first = (list(shown), list(queue), busy)
    snapshots = [after_first]
    while busy or queue:
        busy = False
        show_next()
        snapshots.append((list(shown), list(queue), busy))
    return shown, snapshots


def teleport_prompt_cycle(fixed=True):
    """Prompt triggered under held key, NPC teleported away, key released, NPC returns."""
    enabled = True
    held_release = False
    held_gate = False
    hold = False
    talk_open = False
    ghost = False
    opens = 0
    # Prompt triggered under held key opens the talk and holds the prompt off.
    opens += 1
    talk_open = True
    hold = True
    held_release = True
    enabled = False
    # Server teleports the NPC away. Server range watcher closes the talk clean.
    hold = False
    talk_open = False
    ghost = False
    in_range = False
    # Key is released while the NPC is away.
    if fixed:
        if not in_range:
            pass
    else:
        held_release = False
        held_gate = False
    # NPC returns in range; the next refresh can restore the prompt.
    in_range = True
    if held_release and not enabled:
        enabled = True
        held_release = False
    if held_gate and not enabled:
        enabled = True
        held_gate = False
    talkable_on_return = enabled
    if enabled:
        opens += 1
        talk_open = True
        hold = True
        enabled = False
    return {
        "talkable_on_return": talkable_on_return,
        "opens": opens,
        "enabled": enabled,
        "hold": hold,
        "ghost": ghost,
        "talk_open": talk_open,
    }
