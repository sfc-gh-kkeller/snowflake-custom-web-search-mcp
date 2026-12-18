# Union Follow-up: Custom Web Search via MCP

## Draft Reply (German)

Hallo Nicole, hallo Edwin,

danke für die Rückfrage! Gerne eine kurze Einschätzung zu den drei Punkten:

1. **Aufwand (Effort):**
   Der initiale Aufbau ist überschaubar (ca. 1–2 Tage für ein MVP): Ein schlanker Python-MCP-Server (z. B. mit `FastMCP`) auf **Snowpark Container Services (SPCS)**, angebunden über `CREATE CUSTOM MCP SERVER` und eine **External Access Integration (EAI)** an eine Such-API (z. B. Brave Search, Tavily oder Bing). Der laufende Aufwand liegt vor allem im Betrieb (API-Keys, Rate-Limits, Monitoring).

2. **Komplikationen mit dem aktuellen Setup (PrivateLink & Prompt Injection):**
   - **Outbound PrivateLink:** Da Suchanbieter selbst meist keinen direkten PrivateLink-Endpoint anbieten, läuft der Traffic bei striktem Outbound-PrivateLink typischerweise über einen **kundenbetriebenen Proxy / API-Gateway im eigenen VPC/VNet** (über `TYPE = PRIVATE_HOST_PORT` in der Snowflake Network Rule).
   - **Prompt Injection:** Das Risiko verschwindet durch einen Custom MCP Server nicht automatisch, da externe Web-Inhalte weiterhin in den LLM-Kontext gelangen. Der große Vorteil der Eigenentwicklung ist jedoch, dass man **Domain-Allowlists**, **HTML-/Script-Stripping**, **Längenbegrenzungen** und klare **Untrusted-Content-Delimiter** direkt im MCP-Server erzwingen kann.

3. **Qualität vs. Standard Web Search:**
   Snowflakes Standard Web Search ist tief in die Cortex-Orchestrierung (inkl. Query-Rewriting, Reranking und Page-Fetching) integriert. Eine Custom Web Search ist technisch so stark wie der gewählte Provider (z. B. Tavily/Brave) und ob man neben Snippets auch ein kontrolliertes Page-Fetching implementiert. Für fokussierte, regulierte Anwendungsfälle (z. B. nur bestimmte Fachdomains) ist sie oft sogar besser steuerbar.

Wenn ihr möchtet, können wir das Ganze gerne in einem kurzen Call anhand unseres Demo-Repos durchgehen.

Viele Grüße
Kevin
