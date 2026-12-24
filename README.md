# Enterprise Agentic AI Automation Platform

AI agents that handle IT service requests: classify the ticket, check company policy, plan the actions, and execute them, with human approval for risky steps.

**Status:** in development. Company systems are simulated.

## Run locally
1. Copy `.env.example` to `.env`
2. `docker compose up -d`
3. `uv run uvicorn app.main:app --reload`
4. Open http://localhost:8000/health
