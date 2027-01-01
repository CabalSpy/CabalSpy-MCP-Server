"""Offline tests for the sniper tools. No network and no API key needed."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import MCP_server as srv  # noqa: E402

SNIPER_TOOLS = {
    "get_sniper_leaderboard", "get_sniper_profile", "get_sniper_snipes", "get_sniper_activity",
    "get_sniper_calendar", "get_linked_snipers", "get_sniper_stats", "get_token_snipers",
    "get_token_first_buyers", "get_token_sniper_chart", "get_deployer_snipers",
    "get_tokens_snipers_batch", "classify_wallets",
}


@pytest.fixture
def api(monkeypatch):
    """Answers every request with `reply` and records it."""
    class Api:
        reply = (200, {"success": True, "data": {"ok": True, "image_url": "x"},
                       "pagination": {"has_more": True, "next_cursor": "c2"}})
        requests: list[httpx.Request] = []

    state = Api()
    state.requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        state.requests.append(request)
        return httpx.Response(state.reply[0], json=state.reply[1])

    monkeypatch.setattr(srv, "_TRANSPORT", httpx.MockTransport(handler))
    return state


def run(coro):
    return asyncio.run(coro)


def test_all_sniper_tools_are_registered_and_read_only():
    tools = {t.name: t for t in run(srv.mcp.list_tools())}
    assert SNIPER_TOOLS <= set(tools)
    assert len(tools) == 62
    for name in SNIPER_TOOLS:
        assert tools[name].annotations.readOnlyHint is True
        assert "ctx" not in tools[name].inputSchema["properties"]


GETS = [
    (lambda: srv.get_sniper_leaderboard("solana", period="7d", sort="roi", min_snipes=10, exclude_kol=True, limit=5),
     "/v1/snipers/leaderboard",
     {"blockchain": "solana", "period": "7d", "sort": "roi", "min_snipes": "10", "exclude_kol": "true", "limit": "5"}),
    (lambda: srv.get_sniper_profile("bnb", "W"), "/v1/snipers/profile",
     {"blockchain": "bnb", "address": "W", "period": "30d"}),
    (lambda: srv.get_sniper_snipes("solana", "W", status="holding", entry_class="block_0", include_trades=True),
     "/v1/snipers/snipes",
     {"blockchain": "solana", "address": "W", "period": "all", "status": "holding", "class": "block_0",
      "sort": "time", "include": "trades", "limit": "10"}),
    (lambda: srv.get_sniper_activity("rh", mint="M", event_type="sniper_exit", min_value_usd=100, confirmed_only=True),
     "/v1/snipers/activity",
     {"blockchain": "rh", "mint": "M", "type": "sniper_exit", "min_value_usd": "100", "confirmed_only": "true",
      "limit": "25"}),
    (lambda: srv.get_sniper_calendar("eth", "W", from_date="2026-12-29"), "/v1/snipers/calendar",
     {"blockchain": "eth", "address": "W", "from": "2026-12-29"}),
    (lambda: srv.get_linked_snipers("base", "W"), "/v1/snipers/linked",
     {"blockchain": "base", "address": "W", "limit": "20"}),
    (lambda: srv.get_sniper_stats("solana"), "/v1/snipers/stats", {"blockchain": "solana", "period": "1d"}),
    (lambda: srv.get_token_snipers("solana", "M", sort="pnl"), "/v1/tokens/snipers",
     {"blockchain": "solana", "mint": "M", "sort": "pnl", "limit": "15"}),
    (lambda: srv.get_token_first_buyers("solana", "M", role="same_block_group"), "/v1/tokens/first-buyers",
     {"blockchain": "solana", "mint": "M", "role": "same_block_group", "limit": "20"}),
    (lambda: srv.get_token_sniper_chart("solana", "M"), "/v1/tokens/snipers/chart",
     {"blockchain": "solana", "mint": "M", "interval": "1m"}),
    (lambda: srv.get_deployer_snipers("solana", "D", cursor="c"), "/v1/deployers/snipers",
     {"blockchain": "solana", "address": "D", "limit": "20", "cursor": "c"}),
]


@pytest.mark.parametrize(("call", "path", "params"), GETS)
def test_get_tools_send_the_documented_parameters(api, call, path, params):
    result = run(call())
    assert api.requests[-1].url.path == path
    assert dict(api.requests[-1].url.params) == params
    assert result["ok"] is True and "image_url" not in result
    assert result["pagination"]["next_cursor"] == "c2"
    single_solana_token = params.get("mint") and params["blockchain"] == "solana"
    assert ("trade_url" in result) is bool(single_solana_token)


def test_batch_tools_post_their_list(api):
    run(srv.get_tokens_snipers_batch("solana", ["M1", "M2"]))
    assert api.requests[-1].url.path == "/v1/tokens/snipers/batch"
    assert json.loads(api.requests[-1].content) == {"blockchain": "solana", "mints": ["M1", "M2"]}
    run(srv.classify_wallets("bnb", ["W"]))
    assert api.requests[-1].url.path == "/v1/wallets/classify"
    assert json.loads(api.requests[-1].content) == {"blockchain": "bnb", "addresses": ["W"]}


@pytest.mark.parametrize(("call", "parameter"), [
    (lambda: srv.get_sniper_leaderboard("elysium"), "blockchain"),
    (lambda: srv.get_sniper_leaderboard("solana", period="24h"), "period"),
    (lambda: srv.get_sniper_snipes("solana", "W", entry_class="block_1"), "entry_class"),
    (lambda: srv.get_sniper_activity("solana", event_type="exit"), "event_type"),
    (lambda: srv.get_token_first_buyers("solana", "M", role="insider"), "role"),
    (lambda: srv.get_token_sniper_chart("solana", "M", interval="2m"), "interval"),
    (lambda: srv.get_tokens_snipers_batch("solana", []), "mints"),
    (lambda: srv.get_tokens_snipers_batch("solana", ["M"] * 51), "mints"),
    (lambda: srv.classify_wallets("solana", ["W"] * 101), "addresses"),
])
def test_bad_values_cost_no_request(api, call, parameter):
    result = run(call())
    assert (result["error"], result["parameter"]) == ("invalid_parameter", parameter)
    assert api.requests == []


def test_not_found_says_what_is_missing(api):
    api.reply = (404, {"success": False, "error": {"code": "sniper_not_found", "message": "x"}})
    assert "sniper" in run(srv.get_sniper_profile("solana", "W"))["message"]
    result = run(srv.get_token_snipers("solana", "M"))
    assert "first trade" in result["message"] and "trade_url" not in result
    assert "labeled wallets" not in result["message"]
