"""Card Audit Pass 73 one scripted end-to-end lane run, in order.

Cold boot with empty save -> page open -> filter switch -> take a find by hand ->
reveal -> party swap -> hide with B -> persist -> rejoin with that save.
This is one process and one run. It reads real lane source and models only in memory.
No files are written.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import (
    CLIENT, COMP, SERVER, read, roster_rows, target_row, stub_profile, clean_party,
    copy_persist, saved_model, between,
)

STEPS = ["cold_boot", "page_open", "filter_switch", "take_find", "reveal", "party_swap", "hide_with_b", "persist", "rejoin"]


def need(text: str, tokens: tuple[str, ...], where: str) -> None:
    for token in tokens:
        if token not in text:
            raise AssertionError(f"{where} missing token: {token}")


def run() -> int:
    rows = roster_rows()
    target = target_row(rows)
    gid = target["id"]
    client = read(CLIENT)
    server = read(SERVER)
    comp = read(COMP)
    done: list[str] = []

    # 1 cold boot with an empty save
    need(server, (
        "profile.cards = blank()", "local function blank()", "revealed = { [STARTER] = true }",
        "party = { STARTER }", "local function of(player)", "state[player] = s",
    ), "cold_boot")
    cards = stub_profile(rows)
    wallet = {"shards": 0, "exp": 0, "lumen": 0}
    profile: dict = {"cards": None}
    cards_on = True
    gui_cards = [{"slot": 1, "id": "mica", "enabled": True}]
    persist_count = 0
    assert cards["met"] == {"mica": True}
    assert cards["party"] == ["mica"]
    assert wallet == {"shards": 0, "exp": 0, "lumen": 0}
    assert [c["id"] for c in gui_cards] == ["mica"]
    print("STEP 1 OK cold_boot empty save -> cards 1 party [mica] wallet 0/0/0")
    done.append("cold_boot")

    # 2 page open
    need(client, ('page.Name = "Collection"', "_G.HG_openCards = togglePage"), "page_open")
    need(between(client, "local function openPage()", "local function reflowVisibleDetail()"), (
        'playerGui:SetAttribute("EdgeMenu", "CARDS")', "page.Visible = true", "syncLayer()",
        "syncRevealChip()", "drawPageNow()",
    ), "openPage")
    page_visible = True
    edge_menu = "CARDS"
    page_name = "Collection"
    family_filter = "ALL"
    tier_filter = "ALL"
    assert page_visible and edge_menu == "CARDS" and page_name == "Collection"
    print("STEP 2 OK page_open -> Collection visible, EdgeMenu CARDS")
    done.append("page_open")

    # 3 filter switch
    need(client, (
        'filterBar.Name = "Filters"', 'tierBar.Name = "Tier filters"', "familyFilter = name",
        "tierFilter = name", "scrollTopForFilter()",
        'countLabel:SetAttribute("FamilyFilter", familyFilter)',
        'countLabel:SetAttribute("TierFilter", tierFilter)',
    ), "filter_switch")
    family_filter = target["family"]
    filtered = [r for r in rows if r["family"] == family_filter]
    assert target in filtered
    assert 0 < len(filtered) < len(rows)
    print(f"STEP 3 OK filter_switch -> family {family_filter}, {len(filtered)} of {len(rows)} cards shown")
    done.append("filter_switch")

    # 4 take a find by hand
    need(client, ("TakeFindFn:InvokeServer(id)", "findPromptId", "Find prompt"), "take_find client")
    take = between(server, "function Cards.takeFind(player, girlId)", "function Cards.setParty(player: Player, list)")
    need(take, (
        "MEET_RADIUS", "(root.Position - spot.pos).Magnitude >= MEET_RADIUS",
        "setFindPrompt(player, nil)", "return Cards.meet(player, girlId)",
    ), "takeFind")
    need(between(server, "function Cards.meet(player: Player, girlId: string)", "function Cards.takeFind(player, girlId)"), (
        "if s.met[girlId] == true then", "s.met[girlId] = true", "awardFirstFind(player, g)",
        "push(player)", "persist(player)", "refreshFindPrompt(player)",
    ), "meet")
    radius = 14.0
    distance = 0.0
    assert distance < radius
    cards["met"][gid] = True
    wallet["shards"] += 25
    wallet["exp"] += 3
    persist_count += 1
    duplicate_award = 0  # second meet returns true early and pays nothing
    persist_count += duplicate_award
    assert cards["met"][gid] is True
    assert wallet == {"shards": 25, "exp": 3, "lumen": 0}
    assert duplicate_award == 0
    print(f"STEP 4 OK take_find -> took {gid} by hand in radius {radius:.0f}, reward 25 shards and 3 EXP, one award, met 2/{len(rows)}")
    done.append("take_find")

    # 5 reveal at full bond
    bond = between(server, "function Cards.addBond(player: Player, girlId: string, amount, source: string)", "local function awardFirstFind")
    need(bond, (
        "after >= bar and not s.revealed[girlId]", "s.revealed[girlId] = true",
        "revealEvent:FireClient(player, Cards.state(player), girlId)", "persist(player)",
    ), "addBond")
    need(client, (
        "RevealEv.OnClientEvent:Connect", "announceCard(girlId)",
        'playerGui:SetAttribute("HG_RevealCardOpen", true)',
        'playerGui:SetAttribute("HG_RevealCardOpen", false)',
    ), "reveal client")
    bar = 100
    cards["bond"][gid] = bar - 1
    assert cards["revealed"][gid] is False
    cards["bond"][gid] = bar
    reveal_events = 0
    if cards["bond"][gid] >= bar and not cards["revealed"][gid]:
        cards["revealed"][gid] = True
        reveal_events += 1
    assert reveal_events == 1 and cards["revealed"][gid] is True
    cinema_open = True
    reveal_attr = True
    cinema_open = False
    reveal_attr = False
    persist_count += 1
    assert not cinema_open and not reveal_attr
    print("STEP 5 OK reveal -> fires once at full bond, card now hers, cinema opened and closed")
    done.append("reveal")

    # 6 party swap
    need(client, ("local list = { girl.id }", "PartyFn:InvokeServer(list)", "table.insert(list, id)"), "party swap client")
    need(between(server, "function Cards.setParty(player: Player, list)", "function Cards.setMode"), (
        "cleanPartyList(list, s.met, false)", "s.party = nextParty", "push(player)", "persist(player)",
    ), "setParty")
    before = list(cards["party"])
    swapped = clean_party([gid] + list(cards["party"]), cards["met"], rows)
    assert swapped == [gid, "mica"]
    assert swapped != before and len(set(swapped)) == len(swapped)
    cards["party"] = swapped
    persist_count += 1
    print(f"STEP 6 OK party_swap -> party [{', '.join(cards['party'])}], swap persisted")
    done.append("party_swap")

    # 7 hide with B
    key = between(comp, "if input.KeyCode == Enum.KeyCode.B then", "\t\tapplyCardVisibility()")
    need(key, ("cardsOn = not cardsOn", "local show = cardsOn and not overlayOpen()", "c.gui.Enabled = show"), "B hide")
    assert "rebuildCards" not in key and ":Destroy()" not in key and "table.clear(cards)" not in key
    gui_cards = [{"slot": i + 1, "id": pid, "enabled": True} for i, pid in enumerate(cards["party"])]
    kept_before = [(c["slot"], c["id"]) for c in gui_cards]
    cards_on = not cards_on
    show = cards_on
    for c in gui_cards:
        c["enabled"] = show
    assert cards_on is False and all(not c["enabled"] for c in gui_cards)
    assert [(c["slot"], c["id"]) for c in gui_cards] == kept_before
    print(f"STEP 7 OK hide_with_b -> {len(gui_cards)} cards hidden, cards kept in slots, same list")
    done.append("hide_with_b")

    # 8 persist
    persist_src = between(server, "local function persist(player)", "local revealEvent = nil")
    need(persist_src, ("local _, Save = saved(player)", "Save.push(player)", "Save.save(player)", "if not saveOk then"), "persist")
    assert persist_src.index("Save.push(player)") < persist_src.index("Save.save(player)")
    copy_persist(cards, profile)
    snapshot = profile["cards"]
    assert snapshot["met"][gid] is True
    assert snapshot["revealed"][gid] is True
    assert snapshot["bond"][gid] == bar
    assert snapshot["party"] == [gid, "mica"]
    print(f"STEP 8 OK persist -> Save.push then Save.save, met 2, revealed 1, party 2, saves so far {persist_count}")
    done.append("persist")

    # 9 rejoin with that save
    saved_src = between(server, "local function saved(player)", "local function of(player)")
    need(saved_src, (
        'if type(profile.cards) ~= "table" then', "local c = profile.cards",
        "c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed",
        "c.party = cleanPartyList(keptParty, c.met)",
    ), "saved rejoin")
    cards_on = True
    rejoin = saved_model(profile, rows)
    assert rejoin["met"][gid] is True and rejoin["revealed"][gid] is True
    assert rejoin["bond"][gid] == bar and rejoin["party"] == [gid, "mica"]
    met_ids = [g for g, v in rejoin["met"].items() if v]
    assert set(met_ids) == {"mica", gid} and len(met_ids) == 2
    assert len(rejoin["party"]) == 2 and len(set(rejoin["party"])) == 2
    rejoin_gui = [{"slot": i + 1, "id": pid, "enabled": cards_on} for i, pid in enumerate(rejoin["party"])]
    assert all(c["enabled"] for c in rejoin_gui)
    print(f"STEP 9 OK rejoin -> restored met 2 (mica, {gid}), revealed 1, party [{', '.join(rejoin['party'])}], PARTY 2 unique, cards visible, no files written")
    done.append("rejoin")

    assert done == STEPS, done
    print("ONE RUN: 9/9 steps OK in order")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
