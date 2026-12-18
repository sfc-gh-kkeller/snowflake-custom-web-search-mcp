# Custom Web Search MCP Server on Snowflake (SPCS + Outbound PrivateLink)

A reference implementation and demo showing how to host a custom **Web Search MCP Server** on **Snowpark Container Services (SPCS)**, connect it to **Cortex Agents** via `CREATE CUSTOM MCP SERVER`, and route outbound traffic through **External Access Integrations (EAI)** / **Outbound PrivateLink**.

## Architecture

```
Cortex Agent (UNION_RESEARCH_AGENT)
   │
   ▼  (MCP Streamable HTTP /mcp)
Custom MCP Server (UNION_WEB_SEARCH_MCP)
   │
   ▼
SPCS Service (UNION_WEB_SEARCH_SVC)
   │  - Domain allowlist / blocklist
   │  - HTML stripping & length truncation
   │  - Untrusted-content framing
   ▼
External Access Integration (UNION_WEB_SEARCH_EAI)
   ├── Option A (Demo): HOST_PORT -> api.search.brave.com / api.tavily.com
   └── Option B (Prod): PRIVATE_HOST_PORT -> Customer Outbound PrivateLink Proxy
```

## Quick Start

### 1. Run & Test Locally (via Pixi)
```bash
PYTHONPATH=src pixi run test
PYTHONPATH=src pixi run serve
```

### 2. Deploy to Snowflake (`aws_demo_kevin`)
Ensure Docker (Rancher Desktop) is running, then run:
```bash
bash scripts/deploy.sh
```

### 3. Switch to Live Search Provider
Update `sql/01_setup_network_privatelink.sql` with your Brave or Tavily API key, and set `SEARCH_PROVIDER: "brave"` (or `"tavily"`) in `sql/02_deploy_spcs_mcp.sql`.
For **Outbound PrivateLink**, switch the Network Rule to `TYPE = PRIVATE_HOST_PORT` pointing to your internal PrivateLink proxy/API gateway.
