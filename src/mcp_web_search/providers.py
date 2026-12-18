from typing import Protocol
import httpx
from pydantic import BaseModel


class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str
    published_date: str | None = None


class SearchProvider(Protocol):
    async def search(self, query: str, max_results: int = 5) -> list[SearchResult]: ...


class MockSearchProvider:
    """Zero-dependency provider for local testing and PrivateLink/SPCS demos without an API key."""

    async def search(self, query: str, max_results: int = 5) -> list[SearchResult]:
        results = [
            SearchResult(
                title="Snowflake-managed MCP server documentation",
                url="https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp",
                snippet=(
                    f"Mock search result for '{query}'. Snowflake supports custom MCP servers "
                    "hosted on Snowpark Container Services (SPCS) with External Access Integrations."
                ),
                published_date="2026-10-01",
            ),
            SearchResult(
                title="Outbound PrivateLink for External Access Integrations",
                url="https://docs.snowflake.com/en/developer-guide/external-network-access/creating-using-external-network-access",
                snippet=(
                    "Configure Network Rules with PRIVATE_HOST_PORT and External Access Integrations "
                    "to route outbound API traffic over AWS PrivateLink or Azure Private Link."
                ),
                published_date="2026-09-15",
            ),
        ]
        return results[:max_results]


class BraveSearchProvider:
    def __init__(self, api_key: str, base_url: str = "https://api.search.brave.com/res/v1/web/search"):
        self.api_key = api_key
        self.base_url = base_url

    async def search(self, query: str, max_results: int = 5) -> list[SearchResult]:
        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": self.api_key,
        }
        params = {"q": query, "count": max_results}
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.get(self.base_url, headers=headers, params=params)
            resp.raise_for_status()
            data = resp.json()

        items = data.get("web", {}).get("results", [])
        return [
            SearchResult(
                title=item.get("title", ""),
                url=item.get("url", ""),
                snippet=item.get("description", ""),
                published_date=item.get("page_age"),
            )
            for item in items[:max_results]
        ]


class TavilySearchProvider:
    def __init__(self, api_key: str, base_url: str = "https://api.tavily.com/search"):
        self.api_key = api_key
        self.base_url = base_url

    async def search(self, query: str, max_results: int = 5) -> list[SearchResult]:
        payload = {
            "api_key": self.api_key,
            "query": query,
            "max_results": max_results,
            "include_raw_content": False,
        }
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(self.base_url, json=payload)
            resp.raise_for_status()
            data = resp.json()

        items = data.get("results", [])
        return [
            SearchResult(
                title=item.get("title", ""),
                url=item.get("url", ""),
                snippet=item.get("content", ""),
                published_date=item.get("published_date"),
            )
            for item in items[:max_results]
        ]


def build_provider(provider_name: str, api_key: str | None = None) -> SearchProvider:
    name = (provider_name or "mock").strip().lower()
    if name == "mock":
        return MockSearchProvider()
    if name == "brave":
        if not api_key:
            raise ValueError("SEARCH_API_KEY is required for brave provider")
        return BraveSearchProvider(api_key=api_key)
    if name == "tavily":
        if not api_key:
            raise ValueError("SEARCH_API_KEY is required for tavily provider")
        return TavilySearchProvider(api_key=api_key)
    raise ValueError(f"Unsupported SEARCH_PROVIDER: {provider_name}")
