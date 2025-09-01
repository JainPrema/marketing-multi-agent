Handling 10x load increase:

Database:

Move from SQLite → PostgreSQL or distributed DB

Agents:

Run multiple MCP instances behind load balancer

Use async WebSockets for event streaming

Memory:

Use Redis for short-term memory cache

Shard long-term memory if needed

Observability:

Add Prometheus/Grafana dashboards

Monitor CPU/memory and request latency