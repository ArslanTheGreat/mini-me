"""Shared checks for NPC pass 50 fail-first paging, attribute, click and guidance rounds."""

from __future__ import annotations

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix
from scripts.test.npc_pass48_helpers import check_guidance

__all__ = ["H", "check_fix", "check_guidance", "server_pair", "client_pair", "both_text"]


def server_pair(name: str):
    return (H.BETA / "server" / name, H.MAP / "Server" / name)


def client_pair(name: str):
    return (H.BETA / "client" / name, H.MAP / "Client" / name)


def both_text(pair) -> str:
    beta, map_path = pair
    beta_text = H.text(beta)
    assert beta_text == H.text(map_path), f"BETA and map copies differ: {beta} vs {map_path}"
    return beta_text
