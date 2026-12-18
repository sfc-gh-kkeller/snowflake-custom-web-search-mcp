# Plan: Custom Web Search MCP Server on Snowflake (SPCS + Outbound PrivateLink)

## Overview
Build a complete, production-patterned demo and private GitHub repository (`sfc-gh-kkeller/snowflake-custom-web-search-mcp`) demonstrating how a customer can implement their own Web Search MCP server on Snowpark Container Services (SPCS) with Outbound PrivateLink / External Access Integration (EAI), connect it to a Cortex Agent, and address Union's follow-up questions on effort, security/PrivateLink complications, and quality vs. Snowflake's built-in Web Search.

## Architecture
- **MCP Server (`src/mcp_web_search/`)**: Python `FastMCP` server exposing `web_search` (and optional `fetch_page`) over Streamable HTTP (`/mcp`) with a `/health` probe. Supports pluggable providers (Tavily, Brave Search, or a built-in Mock mode for zero-key demos) and security controls (domain allowlist/blocklist, HTML stripping, content-length caps, untrusted-content framing).
- **Container & Dependency Management**: `pixi.toml` for local Python environment; `Dockerfile` built via Rancher Desktop (`docker`) and pushed to a Snowflake Image Repository.
- **Snowflake & Outbound PrivateLink (`sql/`)**:
  - Network Rule + Secret + External Access Integration (EAI) with documented Outbound PrivateLink (`PRIVATE_HOST_PORT`) pattern.
  - SPCS Compute Pool, Image Repository, and `CREATE SERVICE` bound to the EAI.
  - `CREATE CUSTOM MCP SERVER` exposing the SPCS service endpoint.
  - `CREATE AGENT` wired to the custom MCP server for testing in Snowflake CoWork / Cortex Agents.
- **Documentation & Customer Response (`README.md`, `docs/union-followup-response.md`)**: Architecture overview, setup guide, and a ready-to-send German/English response to Nicole & Edwin addressing effort, setup complications, and quality comparison.

## Implementation Steps
1. **Initialize Git & Pixi Project**: Initialize git in `/Users/kevin/Devwork2/union`, create `pixi.toml`, `.gitignore`, `.env.example`, and create the private GitHub repo via `gh repo create`.
2. **Build Custom Web Search MCP Server**: Implement `FastMCP` server with `web_search` tool, provider abstraction (Brave/Tavily/Mock), prompt-injection/sanitization guardrails, `/health` endpoint, and `Dockerfile`.
3. **Add Local Tests**: Write `pytest` unit/integration tests for the MCP server and run them via `pixi run pytest`.
4. **Create Snowflake SQL & Deployment Scripts**: Write modular SQL scripts for Network Rule/EAI (including Outbound PrivateLink guidance), SPCS service, `CUSTOM MCP SERVER`, and `CORTEX AGENT`, plus a deployment script targeting `aws_demo_kevin`.
5. **Deploy & Verify on `aws_demo_kevin`**: Build and push the Docker image, run the SQL setup on `aws_demo_kevin`, and verify the SPCS service, Custom MCP Server, and Cortex Agent end-to-end.
6. **Write Documentation & Union Follow-up Response**: Author `README.md` and `docs/union-followup-response.md` with the technical comparison and draft reply to Nicole/Edwin, then commit and push to the private repo.