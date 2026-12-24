# Agent responsibilities

All agents implement a shared lifecycle: `initialize()`, `execute(context)`, `health_check()`, and `shutdown()`. Each run emits a structured result containing agent_id, run_id, token_address (when relevant), status, confidence, recommendation, observations and execution_time_ms.

| ID | Agent | Primary responsibility | Execution style |
|---|---|---|---|
| A01 | Token Discovery | Find newly created or newly active Solana token pairs | Deterministic Python |
| A02 | Volume Anomaly | Detect unusual volume and transaction activity | Deterministic Python |
| A03 | Momentum Detection | Calculate momentum and trend features | Deterministic Python |
| A04 | Whale Tracking | Track notable wallet activity and transfers | Python + analysis |
| A05 | Liquidity Analysis | Assess pool depth, liquidity changes and exit feasibility | Deterministic Python |
| A06 | Holder Distribution | Analyze concentration and holder distribution | Deterministic Python |
| A07 | Security Analysis | Run rule-based token and authority risk checks | Rules + optional AI explanation |
| A08 | Sentiment Analysis | Summarize relevant social/news sentiment | LLM-assisted |
| A09 | Quantitative Research | Evaluate features, hypotheses and strategy evidence | Python + LLM assistance |
| A10 | Strategy Selection | Select an eligible configured strategy | Rules + optional LLM rationale |
| A11 | Execution Management | Manage paper orders, fills and order state | Deterministic Python |
| A12 | Risk Management | Enforce portfolio, token, liquidity and loss limits | Deterministic Python; veto authority |

## Common rules

- Agents do not hold wallet secrets or sign transactions.
- LLM confidence is not a probability of profit.
- Every recommendation must include supporting observations and timestamps.
- Missing or stale data must produce an explicit unavailable/indeterminate status, not an invented value.
- Risk limits are configuration-backed deterministic checks.
- Agent failures, timeouts and provider errors are observable and auditable.
