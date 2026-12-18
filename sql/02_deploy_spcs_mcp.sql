-- 02_deploy_spcs_mcp.sql
-- Creates Image Repository, Compute Pool, SPCS Service, and Custom MCP Server.

USE ROLE ACCOUNTADMIN;
USE DATABASE UNION_MCP_DEMO;
USE SCHEMA MCP;

CREATE IMAGE REPOSITORY IF NOT EXISTS UNION_MCP_REPO;

CREATE COMPUTE POOL IF NOT EXISTS UNION_MCP_POOL
  MIN_NODES = 1
  MAX_NODES = 1
  INSTANCE_FAMILY = CPU_X64_XS
  AUTO_RESUME = TRUE
  AUTO_SUSPEND_SECS = 300;

-- Note: Push the Docker image to UNION_MCP_DEMO.MCP.UNION_MCP_REPO/custom-web-search-mcp:latest
-- before creating/resuming the service (see scripts/deploy.sh).

CREATE SERVICE IF NOT EXISTS UNION_WEB_SEARCH_SVC
  IN COMPUTE POOL UNION_MCP_POOL
  EXTERNAL_ACCESS_INTEGRATIONS = (UNION_WEB_SEARCH_EAI)
  FROM SPECIFICATION $$
spec:
  containers:
    - name: mcp-web-search
      image: /union_mcp_demo/mcp/union_mcp_repo/custom-web-search-mcp:latest
      env:
        SEARCH_PROVIDER: "mock"
        MAX_RESULTS: "5"
        MAX_SNIPPET_CHARS: "600"
      readinessProbe:
        port: 8081
        path: /health
  endpoints:
    - name: mcp-endpoint
      port: 8080
      public: false
$$;

-- Register the SPCS service endpoint as a Custom MCP Server
CREATE OR REPLACE CUSTOM MCP SERVER UNION_WEB_SEARCH_MCP
  SERVICE = UNION_MCP_DEMO.MCP.UNION_WEB_SEARCH_SVC
  ENDPOINT = 'mcp-endpoint'
  PATH = '/mcp';

SHOW CUSTOM MCP SERVERS IN SCHEMA UNION_MCP_DEMO.MCP;
DESC CUSTOM MCP SERVER UNION_MCP_DEMO.MCP.UNION_WEB_SEARCH_MCP;
