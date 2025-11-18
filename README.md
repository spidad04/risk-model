# Informal Worker Credit Scoring API

A comprehensive REST API for calculating credit scores for informal workers (market traders, riders/drivers, food traders) with sector-specific weightings and resilience multipliers.

## Overview

This API implements a 0-850 point credit scoring system designed specifically for informal sector workers. It takes into account:

- **7 Core Metrics** (weighted by worker sector)
- **Resilience Multipliers** (up to 60% bonus)
- **Savings Discipline** through Esusu/Ajo participation
- **Social Capital** strength
- **Additional Financial Metrics**

## Features

- ✅ Sector-specific scoring for Market Traders, Riders/Drivers, and Food Traders
- ✅ Base score calculation using 7 weighted core metrics
- ✅ Resilience bonus system (up to 60% additional points)
- ✅ Esusu/Ajo savings tracking and analysis
- ✅ Social capital evaluation
- ✅ Multiple financial metric endpoints
- ✅ Comprehensive input validation
- ✅ Detailed score breakdowns and explanations

## API Endpoints

### Core Endpoint

#### `POST /api/calculate-score`
Calculate the complete credit score for a worker.

**Request Body:**
```json
{
  "sector": "market_trader",
  "core_metrics": {
    "cash_flow_volatility_score": 85,
    "survival_buffer_score": 70,
    "obligation_burden_score": 90,
    "income_coverage_score": 75,
    "repayment_character_score": 95,
    "savings_discipline_score": 80,
    "social_capital_score": 65
  },
  "resilience_factors": {
    "multiple_income_streams": true,
    "asset_ownership": true,
    "work_tenure_6plus_months": true,
    "active_savings_habit": true,
    "strong_informal_credit_history": false
  }
}
```

**Response:**
```json
{
  "final_score": 850,
  "base_score": 84.0,
  "resilience_multiplier": 0.45,
  "bonus_points": 37.8,
  "sector": "market_trader",
  "rating": "Excellent",
  "score_breakdown": [...],
  "resilience_breakdown": [...]
}
```

### Additional Metrics Endpoints

#### `POST /api/metrics/payout-usage`
Calculate Esusu payout usage ratio (business investment vs consumption).

#### `POST /api/metrics/savings-acceleration`
Calculate savings acceleration index (growth over 6 months).

#### `POST /api/metrics/completion-rate`
Calculate Esusu cycle completion rate.

#### `POST /api/metrics/daily-savings-ratio`
Calculate daily/weekly savings vs lump sum ratio.

#### `POST /api/metrics/savings-consistency`
Calculate contribution consistency percentage.

## Worker Sectors

### Market Trader
- Higher weight on repayment character (25%)
- Higher weight on obligation burden (20%)
- Focus on inventory management and supplier relationships

### Rider/Driver
- Higher weight on cash flow volatility (25%)
- Higher weight on obligation burden (25%)
- Focus on vehicle costs and fuel price stability

### Food Trader
- Higher weight on survival buffer (20%)
- Focus on perishable inventory liquidity

## Score Ratings

| Score Range | Rating |
|-------------|--------|
| 700-850 | Excellent |
| 600-699 | Good |
| 500-599 | Fair |
| 400-499 | Poor |
| <400    | Very Poor |

## Resilience Factors

Each active resilience factor adds a bonus percentage:

- Multiple income streams: +10%
- Asset ownership (vehicle/shop): +20%
- 6+ months work tenure: +10%
- Active savings habit: +10%
- Strong informal credit history: +10%

Maximum total bonus: 60%

## Getting Started

### Prerequisites
- Python 3.11+
- FastAPI
- Uvicorn

### Installation

1. Install dependencies:
```bash
pip install fastapi uvicorn requests
```

2. Run the API:
```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

3. Access the interactive documentation:
   - Swagger UI: http://localhost:5000/docs
   - ReDoc: http://localhost:5000/redoc

### Testing

Run the test suite:
```bash
python test_api.py
```

## Project Structure

```
.
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration and constants
├── models/
│   └── schemas.py         # Pydantic data models
├── services/
│   └── scoring_engine.py  # Core scoring logic
├── routers/
│   └── score.py          # API route handlers
└── test_api.py           # API tests
```

## API Documentation

Once the server is running, visit:
- **Interactive API docs**: http://localhost:5000/docs
- **API endpoints list**: http://localhost:5000/

## Example Usage

```python
import requests

response = requests.post("http://localhost:5000/api/calculate-score", json={
    "sector": "market_trader",
    "core_metrics": {
        "cash_flow_volatility_score": 85,
        "survival_buffer_score": 70,
        "obligation_burden_score": 90,
        "income_coverage_score": 75,
        "repayment_character_score": 95,
        "savings_discipline_score": 80,
        "social_capital_score": 65
    },
    "resilience_factors": {
        "multiple_income_streams": True,
        "asset_ownership": True,
        "work_tenure_6plus_months": True,
        "active_savings_habit": True,
        "strong_informal_credit_history": False
    }
})

print(response.json())
```

## Version

1.0.0
