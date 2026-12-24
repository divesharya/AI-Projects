# Solana AI Trading Terminal

An agent-assisted Solana trading research and execution terminal. The initial release is **paper-trading only**: it reads real Solana mainnet market/on-chain data but does not sign or broadcast transactions.

## Current status

This repository contains the project foundation and implementation plan. It is not yet a production trading system.

- Network: Solana mainnet data, read-only
- Trading mode: paper
- Live trading: disabled
- Live trade approval: required by design before any future live execution
- Agents: 12 registered roles, introduced incrementally
- Frontend: Next.js + TypeScript
- Backend: Python + FastAPI
- Orchestration: LangGraph
- Persistence: PostgreSQL; Redis for queues/cache

## Architecture

See [architecture](docs/architecture.md), [agent responsibilities](docs/agents.md), and [trading safety](docs/trading-safety.md).

## Planned implementation sequence

1. Foundation and local development environment
2. Solana RPC, Helius and DEX Screener integrations
3. Token discovery and scanner
4. Agent orchestration and structured agent outputs
5. Wallet/whale tracking
6. Liquidity and token security analysis
7. Opportunity scoring
8. Strategy engine
9. Backtesting
10. Paper trading and realistic execution-cost modelling
11. Human approval workflow
12. Performance analytics and reporting
13. Security review and live-execution readiness assessment

## Local development

Prerequisites: Git, Node.js LTS, Python 3.11+, and Docker Desktop (for local PostgreSQL and Redis).

Copy `.env.example` to `.env`, add provider credentials as needed, and start dependencies with:

```bash
docker compose up -d postgres redis
```

The frontend and backend setup instructions will be expanded as their application scaffolds are added.

## Safety rules

- No private keys or seed phrases in the repository, frontend, agent prompts, or ordinary application environment.
- AI agents cannot sign or broadcast transactions.
- Risk checks are deterministic and can veto a proposal.
- Paper trading uses live market data but never sends transactions.
- A displayed token price is not assumed to be an executable exit price.
- Fees, slippage, failed transactions and liquidity constraints must be included in performance reporting.

## Disclaimer

This is experimental software, not investment advice. Solana tokens can be highly volatile and may be illiquid or malicious. Do not enable live trading based on paper results alone.
