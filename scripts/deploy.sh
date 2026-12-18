#!/usr/bin/env bash
set -euo pipefail

CONN="${SNOWFLAKE_CONNECTION:-aws_demo_kevin}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

echo "1. Setting up Network Rule, EAI, and Image Repository..."
snow sql -c "$CONN" -f "$ROOT_DIR/sql/01_setup_network_privatelink.sql"
snow sql -c "$CONN" -q "CREATE IMAGE REPOSITORY IF NOT EXISTS UNION_MCP_DEMO.MCP.UNION_MCP_REPO;"

REPO_URL=$(snow spcs image-repository url UNION_MCP_DEMO.MCP.UNION_MCP_REPO -c "$CONN" | tr -d '[:space:]')
echo "Image Repository URL: $REPO_URL"

echo "2. Logging into Snowflake Image Registry & building/pushing Docker image (linux/amd64)..."
snow spcs image-registry login -c "$CONN"
docker build --platform linux/amd64 -t "$REPO_URL/custom-web-search-mcp:latest" "$ROOT_DIR"
docker push "$REPO_URL/custom-web-search-mcp:latest"

echo "3. Deploying SPCS Service & Custom MCP Server..."
snow sql -c "$CONN" -f "$ROOT_DIR/sql/02_deploy_spcs_mcp.sql"

echo "4. Creating Cortex Agent..."
snow sql -c "$CONN" -f "$ROOT_DIR/sql/03_create_cortex_agent.sql"

echo "Deployment complete!"
