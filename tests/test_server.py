import json
import pytest

from mcp_web_search.sanitizer import is_domain_allowed, sanitize_text
from mcp_web_search.server import web_search


def test_sanitize_text_strips_html_and_truncates():
    raw = "<script>alert('x')</script>Hello <b>world</b>!\x00\n  More text here."
    cleaned = sanitize_text(raw, max_chars=25)
    assert "<" not in cleaned
    assert "\x00" not in cleaned
    assert len(cleaned) <= 25
    assert cleaned.endswith("...")


def test_domain_allowlist_and_blocklist():
    assert is_domain_allowed("https://docs.snowflake.com/en/test", allowed_domains=["snowflake.com"])
    assert not is_domain_allowed("https://evil.com/test", allowed_domains=["snowflake.com"])
    assert not is_domain_allowed(
        "https://bad.snowflake.com/test",
        allowed_domains=["snowflake.com"],
        blocked_domains=["bad.snowflake.com"],
    )


@pytest.mark.asyncio
async def test_web_search_mock_provider(monkeypatch):
    monkeypatch.setenv("SEARCH_PROVIDER", "mock")
    monkeypatch.delenv("ALLOWED_DOMAINS", raising=False)
    monkeypatch.delenv("BLOCKED_DOMAINS", raising=False)

    raw = await web_search("Snowflake MCP PrivateLink", max_results=2)
    data = json.loads(raw)

    assert data["provider"] == "mock"
    assert "untrusted_content_notice" in data
    assert len(data["results"]) == 2
    assert data["results"][0]["url"].startswith("https://")
