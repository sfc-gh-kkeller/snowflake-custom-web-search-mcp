FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir "mcp>=1.9.0,<2.0.0" "httpx>=0.28.0" "pydantic>=2.10.0"

COPY src/ /app/src/

ENV PYTHONPATH=/app/src
ENV MCP_HOST=0.0.0.0
ENV MCP_PORT=8080
ENV HEALTH_PORT=8081
ENV SEARCH_PROVIDER=mock

EXPOSE 8080 8081

CMD ["python", "-m", "mcp_web_search.server"]
