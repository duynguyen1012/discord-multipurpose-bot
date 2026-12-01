"""Automated QA test suite verifying REST API authentication, SQLite XP progression, and anti-scam filters."""

import asyncio
import json
from types import SimpleNamespace
from aiohttp.test_utils import make_mocked_request

import core.shared as shared
from core.api_server import create_handle_api, handle_health
from core.database import db_get_user, db_update_xp


class _DummyJsonRequest:
    """Lightweight aiohttp Request double for deterministic handler testing."""

    def __init__(self, headers: dict, raw_body: str):
        self._req = make_mocked_request("POST", "/api", headers=headers)
        self.headers = self._req.headers
        self._raw_body = raw_body

    async def json(self):
        return json.loads(self._raw_body)


def _make_fake_bot():
    guild = SimpleNamespace(
        id=1001,
        name="QA Test Guild",
        members=[1, 2, 3, 4],
        text_channels=[SimpleNamespace(id=2001, name="general")],
    )
    return SimpleNamespace(
        user="MultipurposeBot#0001",
        guilds=[guild],
        latency=0.042,
        cogs={"AIChatbot": object(), "Economy": object(), "Moderation": object()},
        voice_clients=[],
    )


def test_tc_api_02_rejects_missing_or_invalid_api_key():
    """TC-API-02: Missing or wrong X-API-Key header must return HTTP 401 Unauthorized."""
    handler = create_handle_api(_make_fake_bot())

    resp_missing = asyncio.run(handler(_DummyJsonRequest({}, '{"action": "STATUS"}')))
    assert resp_missing.status == 401

    resp_wrong = asyncio.run(
        handler(_DummyJsonRequest({"X-API-Key": "invalid-key"}, '{"action": "STATUS"}'))
    )
    assert resp_wrong.status == 401


def test_tc_api_01_returns_dashboard_telemetry_with_valid_key():
    """TC-API-01: Valid X-API-Key returns HTTP 200 JSON runtime stats."""
    handler = create_handle_api(_make_fake_bot())
    req = _DummyJsonRequest(
        {"X-API-Key": shared.API_SECRET},
        json.dumps({"action": "GET_DASHBOARD_STATS"}),
    )
    resp = asyncio.run(handler(req))
    assert resp.status == 200
    payload = json.loads(resp.text)
    assert payload["ok"] is True
    assert payload["bot_status"] == "Online"
    assert payload["total_servers"] == 1
    assert payload["total_users"] == 4
    assert "Economy" in payload["loaded_cogs"]


def test_tc_api_negative_json_and_secondary_key_privilege_boundary():
    """Verify malformed JSON returns 400 and non-owner API secret cannot mutate system config (403)."""
    shared.config["api_secrets"] = ["readonly-monitor-key"]
    handler = create_handle_api(_make_fake_bot())

    bad_json_resp = asyncio.run(
        handler(_DummyJsonRequest({"X-API-Key": shared.API_SECRET}, "{not-valid-json"))
    )
    assert bad_json_resp.status == 400

    forbidden_resp = asyncio.run(
        handler(
            _DummyJsonRequest(
                {"X-API-Key": "readonly-monitor-key"},
                json.dumps({"action": "UPDATE_CONFIG", "payload": {"prefix": "?"}}),
            )
        )
    )
    assert forbidden_resp.status == 403

    health_resp = asyncio.run(handle_health(make_mocked_request("GET", "/")))
    assert health_resp.status == 200


def test_tc_db_user_initialization_and_monotonic_xp_leveling():
    """Verify SQLite user bootstrap and monotonic XP-to-level progression."""
    xp0, lvl0 = db_get_user("guild_qa_1", "user_qa_1")
    assert (xp0, lvl0) == (0, 1)

    old_lvl, new_lvl = db_update_xp("guild_qa_1", "user_qa_1", 850)
    assert old_lvl == 1
    assert new_lvl >= 3

    stored_xp, stored_lvl = db_get_user("guild_qa_1", "user_qa_1")
    assert stored_xp == 850
    assert stored_lvl == new_lvl


def test_tc_sec_phishing_and_scam_link_regex():
    """Verify global anti-scam regex flags malicious lookalike domains while passing clean URLs."""
    assert shared.SCAM_REGEX_GLOBAL.search("Claim https://discorcl.gift/abc123 now!")
    assert shared.SCAM_REGEX_GLOBAL.search("Check steamcommunlty.com/trade")
    assert shared.SCAM_REGEX_GLOBAL.search("https://github.com/duynguyen1012") is None
