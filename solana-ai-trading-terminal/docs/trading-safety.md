# Trading safety policy

## Initial operating mode

The initial application is strictly paper-trading only.

- `TRADING_MODE=paper`
- `LIVE_TRADING_ENABLED=false`
- Solana mainnet endpoints are read-only data sources.
- No wallet signing, transaction submission or live order placement is implemented in the foundation.

## Future live-trading gate

Live execution is a separate, later milestone and must remain disabled until a security review and explicit configuration change. Before any live order can be sent:

1. A deterministic risk check must approve it.
2. A human must approve the exact proposal, token, side, amount, slippage and expiry.
3. The transaction must be built from a fresh quote and revalidated.
4. Signing must occur in an isolated signer service; agents and LLMs must never access keys.
5. The system must record approval, transaction signature, confirmation and reconciliation results.
6. Limits, kill switch, stale-quote checks and duplicate-order protection must be active.

## Paper trading realism

Paper fills must not assume every order executes at the displayed spot price. Model quote impact, pool liquidity, slippage, fees, priority fees where applicable, latency, partial fills and failed/rejected orders. Use executable exit quotes when valuing positions. Keep realized and unrealized P&L separate.

## Secrets

- Never commit `.env`, API keys, seed phrases or private keys.
- Use managed secrets in production.
- Rotate exposed credentials immediately.
- Restrict RPC/API credentials by environment and minimum required permissions.
