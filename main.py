from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import score

app = FastAPI(
    title="Informal Worker Credit Scoring API",
    description="Credit scoring system for informal workers (market traders, riders/drivers, food traders) with sector-specific weightings and resilience multipliers",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(score.router)

@app.get("/")
async def root():
    return {
        "message": "Informal Worker Credit Scoring API",
        "version": "1.0.0",
        "documentation": "/docs",
        "endpoints": {
            "calculate_score": "/api/calculate-score",
            "payout_usage": "/api/metrics/payout-usage",
            "savings_acceleration": "/api/metrics/savings-acceleration",
            "completion_rate": "/api/metrics/completion-rate",
            "daily_savings_ratio": "/api/metrics/daily-savings-ratio",
            "savings_consistency": "/api/metrics/savings-consistency"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
