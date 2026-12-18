-- 01_setup_network_privatelink.sql
-- Sets up database, schema, network rule, and External Access Integration (EAI)
-- for the Custom Web Search MCP Server.

USE ROLE ACCOUNTADMIN;

CREATE DATABASE IF NOT EXISTS UNION_MCP_DEMO;
CREATE SCHEMA IF NOT EXISTS UNION_MCP_DEMO.MCP;
USE SCHEMA UNION_MCP_DEMO.MCP;

-- Option A (Demo / Public Egress): Allow outbound HTTPS to search provider APIs
CREATE OR REPLACE NETWORK RULE UNION_WEB_SEARCH_EGRESS_RULE
  MODE = EGRESS
  TYPE = HOST_PORT
  VALUE_LIST = (
    'api.search.brave.com:443',
    'api.tavily.com:443'
  );

-- Option B (Production / Outbound PrivateLink):
-- Route outbound traffic through a customer-managed VPC Endpoint / PrivateLink proxy
-- instead of public internet egress. Uncomment and replace with your PrivateLink endpoint:
--
-- CREATE OR REPLACE NETWORK RULE UNION_WEB_SEARCH_PRIVATELINK_RULE
--   MODE = EGRESS
--   TYPE = PRIVATE_HOST_PORT
--   VALUE_LIST = ('search-proxy.internal.company.com:443');

-- Optional: Store your search provider API key as a Snowflake Secret
CREATE OR REPLACE SECRET UNION_WEB_SEARCH_API_KEY
  TYPE = GENERIC_STRING
  SECRET_STRING = 'replace-with-real-api-key-or-use-mock-mode';

-- External Access Integration binding the network rule and secret
CREATE OR REPLACE EXTERNAL ACCESS INTEGRATION UNION_WEB_SEARCH_EAI
  ALLOWED_NETWORK_RULES = (UNION_WEB_SEARCH_EGRESS_RULE)
  ALLOWED_AUTHENTICATION_SECRETS = (UNION_WEB_SEARCH_API_KEY)
  ENABLED = TRUE;
