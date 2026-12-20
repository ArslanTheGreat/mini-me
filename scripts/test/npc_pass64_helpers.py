import math
from pathlib import Path
from npc_pass63_helpers import (
    ROOT, PAIRS, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, GUIDANCE_BETA, GUIDANCE_MAP,
    TALKBOX_BETA, TALKBOX_MAP, READ_ONLY_NAMES, read, flat, guidancehud, talkbox,
    hudlayout, manifest, crosses, publish_rect, guard_changed, sha256,
)

def attrs_for(visible, guide_hidden, gui_enabled, rect):
    if visible and not guide_hidden and gui_enabled:
        return {"active": True, "x": rect[0], "y": rect[1], "w": rect[2], "h": rect[3]}
    return {"active": False, "x": 0, "y": 0, "w": 0, "h": 0}

def published(attrs):
    if attrs.get("active") is not True:
        return None
    x, y, w, h = attrs.get("x"), attrs.get("y"), attrs.get("w"), attrs.get("h")
    if not all(isinstance(v, (int, float)) for v in (x, y, w, h)):
        return None
    if w <= 0 or h <= 0:
        return None
    return (x, y, w, h)

def bottom_bar(w, h):
    n, gap, side = 6, 5, 44
    if w < 390 and h >= 380:
        cols, row_gap, stick_end = 3, 5, 51
        jump_left = max(stick_end + side, w - 95)
        block_w = cols * side + (cols - 1) * gap
        block_h = 2 * side + row_gap
        bx = math.floor(stick_end + ((jump_left - stick_end) - block_w) / 2)
        by = math.floor(h - 4 - block_h)
        return (bx, by, block_w, block_h), True
    width = n * side + (n - 1) * gap
    return (6, h - 6 - side, width, side), False

def guide_panel(w, h):
    width = min(566, max(180, w - 24))
    card_left = w - 12 - 72
    card_room = card_left - 12 - 6
    if card_room >= 180:
        width = min(width, card_room)
    ph = 114 if width < 460 else 96
    max_y = 193 if w < 390 and h > w and h < 620 else 214
    y = max(12, min(max_y, h - ph - 12))
    return (12, y, width, ph)

def top_bar(w, h):
    return (0, 8, w, 28)

def red_banner(w, h):
    bh = 28 if min(w, h) < 420 else 34
    inset = min(86, w * 0.22) + 8
    return (inset, 42, w - inset, bh)

def small_hint(w, h):
    b = red_banner(w, h)
    return (0, b[1] + 4, min(86, w * 0.22), b[3] - 8)

def bag_rect(w, h):
    bw = max(112, min(340, w - 24))
    return ((w - bw) / 2, (h - 260) / 2, bw, 260)

def talk_base(w, h):
    bar, two_row = bottom_bar(w, h)
    tw = min(340, w - 24)
    th = 110
    x = (w - tw) / 2
    guide_rect = (12, 214, 566, 96)
    top = top_bar(w, h)
    banner = red_banner(w, h)
    bag = bag_rect(w, h)
    first = (x, bar[1] - 8 - th, tw, th)
    def hard(r):
        return crosses(r, guide_rect) or crosses(r, top) or crosses(r, banner) or crosses(r, bar)
    if not hard(first) and not crosses(first, bag):
        r = first
    else:
        second = (x, guide_rect[1] - 8 - th, tw, th)
        r = second if not hard(second) else first
    return r, guide_rect, top, banner, bag, bar, two_row

def fit_live(w, h, attrs):
    r, guide_rect, top, banner, bag, bar, two_row = talk_base(w, h)
    gp = guide_panel(w, h)
    small = small_hint(w, h)
    pub = published(attrs)
    banner_hit = pub is not None and crosses(r, pub)
    if not crosses(r, gp) and not banner_hit:
        return r, gp, two_row, pub
    candidates = [
        (r[0], gp[1] - 8 - r[3], r[2], r[3]),
        (r[0], gp[1] + gp[3] + 8, r[2], r[3]),
    ]
    if pub is not None:
        candidates.append((r[0], pub[1] + pub[3] + 8, r[2], r[3]))
        candidates.append((r[0], pub[1] - 8 - r[3], r[2], r[3]))
    for c in candidates:
        inside = c[0] >= 12 and c[1] >= 12 and c[0] + c[2] <= w - 12 and c[1] + c[3] <= h - 12
        clear = not crosses(c, gp)
        clear = clear and not crosses(c, top)
        clear = clear and not crosses(c, banner)
        clear = clear and not crosses(c, small)
        if pub is not None:
            clear = clear and not crosses(c, pub)
        clear = clear and not crosses(c, bar)
        if inside and clear:
            return c, gp, two_row, pub
    return None, gp, two_row, pub
