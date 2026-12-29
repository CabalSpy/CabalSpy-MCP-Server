"""Offline tests for the tool list, its schemas, and the filters of the CabalSpy API tools."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from test_csid_tools import call, mock, ok, own_key, run, srv  # noqa: F401

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def tools() -> dict:
    return {t.name: t for t in run(srv.mcp.list_tools())}


def props(tools: dict, name: str) -> dict:
    return tools[name].inputSchema["properties"]


def params(mock) -> dict:  # noqa: F811
    return dict(mock.last().url.params)


def test_tool_count_matches_the_readme(tools):
    assert len(tools) == 49
    assert sum(name.startswith("csid_") for name in tools) == 15
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "tools-49-" in readme and "49 tools: 34 covering" in readme and "Fifteen `csid_` tools" in readme
    for name in tools:
        assert f"`{name}`" in readme, name


def test_version_is_the_same_everywhere():
    for name in ("package.json", "server.json"):
        assert json.loads((ROOT / name).read_text(encoding="utf-8"))["version"] == srv.VERSION
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## {srv.VERSION} " in changelog and "## Unreleased" not in changelog
    # The registry rejects longer descriptions.
    assert len(json.loads((ROOT / "server.json").read_text(encoding="utf-8"))["description"]) <= 100


def test_every_default_is_a_valid_choice(tools):
    seen = 0
    for name, t in tools.items():
        for pname, p in t.inputSchema.get("properties", {}).items():
            if "enum" in p:
                seen += 1
                assert "default" not in p or p["default"] in p["enum"], f"{name}.{pname}"
    assert seen > 40


def test_choices_are_in_the_schema(tools):
    assert props(tools, "get_leaderboard")["blockchain"]["enum"] == srv.CHAINS
    assert props(tools, "get_leaderboard")["period"]["enum"] == ["6h", "1d", "7d", "30d"]
    assert "elysium" not in props(tools, "get_deployer_profile")["blockchain"]["enum"]
    assert "rugger" not in props(tools, "get_deployer_feed")["min_tier"]["enum"]
    for name in ("csid_kols", "csid_callouts", "csid_callout_leaderboard"):
        chain = props(tools, name)["chain"]
        assert "elysium" in chain["enum"] and "elysium" in chain["description"], name
    # Comma separated parameters are not single choices.
    assert "enum" not in props(tools, "get_calls")["tier"]


def test_wrong_choices_still_get_a_helpful_answer(mock):  # noqa: F811
    assert "elysium" in call("get_leaderboard", blockchain="tron")["allowed"]
    assert call("get_almost_bonded_tokens", blockchain="solana", min_tier="rugger")["parameter"] == "min_tier"
    assert mock.requests == []


def test_leaderboard_cursor(mock):  # noqa: F811
    mock.routes[("api.test", "/v1/wallet/leaderboard")] = ok({"leaderboard": []})
    call("get_leaderboard", blockchain="solana")
    assert "cursor" not in params(mock)
    call("get_leaderboard", blockchain="solana", cursor="abc")
    assert params(mock)["cursor"] == "abc"


def test_signal_filters(mock):  # noqa: F811
    mock.routes[("api.test", "/v1/signals")] = ok({"signals": []})
    call("get_signals", blockchain="solana")
    assert params(mock) == {"blockchain": "solana", "type": "kol", "mode": "cluster", "hours": "6", "limit": "15"}
    call("get_signals", blockchain="solana", kol="3,5", smart="2", kol_min_buy=0.5, kol_max_buy=10, kol_exit="2,1",
         min_value=1, min_token_age=1, max_token_age=24, include_wallets="A,B", exclude_wallets="C")
    sent = params(mock)
    assert sent["kol"] == "3,5" and sent["smart"] == "2" and sent["kol_exit"] == "2,1"
    assert (float(sent["kol_min_buy"]), float(sent["kol_max_buy"]), float(sent["min_value"])) == (0.5, 10, 1)
    assert (float(sent["min_token_age"]), float(sent["max_token_age"])) == (1, 24)
    assert sent["include_wallets"] == "A,B" and sent["exclude_wallets"] == "C"
    assert "smart_min_buy" not in sent and "min_win_rate" not in sent


def test_signal_history_filters(mock):  # noqa: F811
    mock.routes[("api.test", "/v1/signals/history")] = ok({"signals": []})
    call("get_signal_history", blockchain="bnb")
    assert params(mock) == {"blockchain": "bnb", "type": "kol", "days": "30", "limit": "25"}
    call("get_signal_history", blockchain="bnb", smart="2", smart_exit="1", min_win_rate=60)
    sent = params(mock)
    assert sent["smart"] == "2" and sent["smart_exit"] == "1" and float(sent["min_win_rate"]) == 60


def test_almost_bonded_max_progress(mock):  # noqa: F811
    mock.routes[("api.test", "/v1/tokens/almost-bonded")] = ok({"tokens": []})
    call("get_almost_bonded_tokens", blockchain="rh")
    assert "max_progress" not in params(mock)
    call("get_almost_bonded_tokens", blockchain="rh", max_progress=95)
    assert float(params(mock)["max_progress"]) == 95


def test_competition_prizes_and_paging(mock, own_key):  # noqa: F811
    comp = {"id": "k1", "name": "Weekly", "chains": ["solana", "bnb"], "status": "running",
            "qualification": {"min_volume_usd": 100}, "prize_pool": {"amount": 1000, "currency": "USD"}}
    mock.routes[("csid.test", "/v1/competitions")] = ok([comp], pagination={"total": 3})
    out = call("csid_competitions", offset=1, limit=1)
    assert params(mock)["offset"] == "1" and out["next_offset"] == 2
    item = out["competitions"][0]
    assert item["chains"] == ["solana", "bnb"] and item["prize_pool"]["amount"] == 1000 and item["qualification"]

    mock.routes[("csid.test", "/v1/competitions/detail")] = ok(comp)
    mock.routes[("csid.test", "/v1/competitions/standings")] = ok(
        {"final": False, "prize_pool": {"winners": 1}, "standings": [{"rank": 1, "external_id": "u1"}]},
        pagination={"total": 1})
    out = call("csid_competitions", competition_id="k1", only="winners")
    assert params(mock)["only"] == "winners" and "offset" not in params(mock)
    assert out["prize_pool_now"] == {"winners": 1} and "next_offset" not in out
    assert call("csid_competitions", competition_id="k1", only="losers")["parameter"] == "only"


def test_no_outdated_texts(tools):
    texts = [srv.mcp.instructions, *(t.description for t in tools.values()),
             *(json.dumps(t.inputSchema) for t in tools.values())]
    texts += [(ROOT / f).read_text(encoding="utf-8") for f in
              ("README.md", "glama.json", "smithery-config-schema.json", "MCP_server.py")]
    for text in texts:
        assert "1000 requests" not in text and "with 1000" not in text
        assert "comes back empty" not in text
