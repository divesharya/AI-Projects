from fastapi import FastAPI

app = FastAPI(
    title="Solana AI Trading Terminal API",
    version="0.1.0",
    description="Paper-trading-first Solana research and agent terminal.",
)


@app.get("/api/v1/health", tags=["system"])
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "trading_mode": "paper",
        "live_trading_enabled": "false",
    }
