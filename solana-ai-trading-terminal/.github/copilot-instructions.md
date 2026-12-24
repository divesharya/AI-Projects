# GitHub Copilot instructions

## Project intent
Build a Solana AI-assisted trading research terminal. Start with realistic paper trading using live Solana mainnet data. This is not a production trading system yet.

## Non-negotiable safety constraints
- Default to `TRADING_MODE=paper` and `LIVE_TRADING_ENABLED=false`.
- Do not implement transaction signing or broadcasting unless a later, explicit task requests the isolated live-execution subsystem.
- Never place private keys, seed phrases, or wallet secrets in source code, prompts, frontend code, logs, fixtures, or ordinary environment files.
- AI agents must never access signing keys or directly sign/broadcast transactions.
- Risk checks must be deterministic, independently testable, and able to veto any trade proposal.
- Human approval is mandatory before any future live order.
- Never invent market prices, wallet activity, agent results, provider responses, or performance metrics. Label demo fixtures clearly.

## Engineering standards
- Prefer small, typed, modular components with clear interfaces.
- Validate external provider payloads at the boundary using Pydantic models.
- Use Decimal / database NUMERIC for money, token quantities and prices; do not use binary floating point for accounting.
- Store timestamps in UTC.
- Make provider integrations replaceable through adapters.
- Add structured logs, timeouts, retries with bounded backoff, rate-limit handling and idempotency where appropriate.
- Persist auditable evidence for opportunities, agent outputs, risk decisions and simulated fills.
- Add unit tests for business logic and integration tests for service boundaries.
- Never silently swallow exceptions or turn missing data into zero.
- Avoid unnecessary abstractions and do not add dependencies without a reason.

## Architecture boundaries
- Next.js frontend communicates with the backend API; it must not call private provider APIs directly.
- FastAPI owns API contracts and application services.
- Market-data services normalize provider responses.
- LangGraph coordinates workflows; deterministic workers handle polling, calculations, order state and risk checks.
- PostgreSQL is the durable source of truth. Redis is for cache/queues/transient state, not the only copy of important trading records.
- Paper execution must model executable quotes, liquidity, slippage, fees, latency and failed/rejected orders.

## Workflow
Before coding, inspect the existing repository and relevant files. Implement only the scope of the current task. Do not rewrite unrelated files. Explain assumptions, run relevant tests, and report tests that could not be run. Update documentation and environment examples when configuration changes.
