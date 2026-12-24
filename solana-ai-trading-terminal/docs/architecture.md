# System architecture

## High-level components

```text
Browser
  |
  v
Next.js dashboard
  | REST / WebSocket
  v
FastAPI backend
  |-- Market data service
  |-- Agent orchestrator (LangGraph)
  |-- Research / backtesting service
  |-- Paper trading engine
  |-- Deterministic risk engine
  |
  +--> PostgreSQL (durable application data)
  +--> Redis (cache, queue, transient state)
  +--> Solana RPC / Helius (read-only chain data)
  +--> DEX Screener (pair discovery and market snapshots)
  +--> Jupiter Swap API (future quote construction; no signing in paper mode)
```

## Agent pipeline

```text
DISCOVERED
  -> INITIAL_FILTER
  -> AGENT_ANALYSIS
  -> OPPORTUNITY_SCORING
  -> RISK_VALIDATION
       -> REJECTED
       -> TRADE_PROPOSAL
            -> PAPER_EXECUTION
            -> LIVE_APPROVAL (future, disabled by default)
```

The risk engine is deterministic and independent of LLM output. It has veto authority. LLMs are used only where language reasoning adds value; market polling, calculations, limits, order state and portfolio accounting remain deterministic code.

## Data and service boundaries

- The browser talks only to the backend; provider credentials are never exposed to it.
- Provider adapters normalize external responses into internal typed models.
- Agents exchange versioned structured messages, not free-form agent-to-agent chat.
- Every opportunity, recommendation, risk decision and simulated fill must be traceable to its source observations.
- Use UTC timestamps and decimal/numeric types for financial values.
- Persist raw provider payload references or selected raw fields where needed for audit and reproducibility.

## Environments

- Local: Docker Compose for PostgreSQL and Redis; run web/API processes locally.
- Production: deploy web, API, long-running workers and managed data stores as separate services.
- Paper mode reads real mainnet data but never signs or broadcasts a transaction.
