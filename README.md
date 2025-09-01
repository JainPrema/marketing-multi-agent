# Marketing Multi-Agent System

This project is a 3-agent collaborative marketing system for Purple Merit’s client.

## Agents
- **Lead Triage Agent** → classifies leads (Campaign Qualified, Cold Lead, General Inquiry)
- **Engagement Agent** → personalizes outreach and manages campaigns
- **Campaign Optimization Agent** → monitors performance and adapts strategies

## Technical Features
- MCP (Model Context Protocol) server for secure data/resource access
- JSON-RPC 2.0 for agent communication
- WebSocket + HTTP support
- Persistent memory (short-term, episodic, long-term)

## Setup (Windows)

1. Clone or open the project
2. Create virtual env:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
