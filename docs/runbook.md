# Deployment Runbook: Marketing Multi-Agent System

## Prerequisites
- Python 3.11+, virtualenv installed
- SQLite files created (memory.db)
- Required ports open: 8001 (MCP), 8025 (ESP), 8200 (CRM mock)

## Steps
1. Clone repo:
   git clone <repo-url>
2. Create virtual environment:
   python -m venv .venv
   .venv\Scripts\activate
3. Install requirements:
   pip install -r requirements.txt
4. Start services:
   uvicorn services.crm_mock:app --reload --port 8200
   uvicorn services.esp_mock:app --reload --port 8025
   uvicorn services.mcp_server:app --reload --port 8001
5. Verify logs and API health:
   - GET /resource/db://leads
   - POST /jsonrpc
