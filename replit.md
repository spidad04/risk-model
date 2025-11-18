# Informal Worker Credit Scoring API

## Overview
This is a REST API built with FastAPI that implements a comprehensive credit scoring system (0-850 points) for informal sector workers. The system accounts for sector-specific risk profiles and includes resilience multipliers.

## Recent Changes
**Date: November 13, 2025**
- Initial implementation of complete credit scoring API
- Implemented sector-specific weightings for Market Traders, Riders/Drivers, and Food Traders
- Created base score calculation engine with 7 core metrics
- Added resilience multiplier system (up to 60% bonus)
- Implemented Esusu/Ajo savings tracking and metrics
- Created 6 API endpoints for scoring and metrics calculations
- Added comprehensive input validation and error handling
- Set up API server workflow on port 5000

## Project Architecture

### Tech Stack
- **Framework**: FastAPI 0.121.1
- **Server**: Uvicorn 0.38.0
- **Validation**: Pydantic 2.12.4
- **Python**: 3.11

### Directory Structure
```
.
├── main.py                 # FastAPI app entry point
├── config.py              # Constants, thresholds, sector weights
├── models/
│   └── schemas.py         # Pydantic models for request/response
├── services/
│   └── scoring_engine.py  # Core scoring calculation logic
├── routers/
│   └── score.py          # API route handlers
├── test_api.py           # API test suite
└── README.md             # Complete API documentation
```

### Key Features
1. **Sector-Specific Scoring**: Different metric weightings for 3 worker types
2. **7 Core Metrics**: Cash flow volatility, survival buffer, obligation burden, income coverage, repayment character, savings discipline, social capital
3. **Resilience Multipliers**: Up to 60% bonus from 5 factors
4. **Esusu/Ajo Integration**: Tracks informal savings group participation
5. **Additional Metrics**: 5 supplementary financial metrics endpoints

### API Endpoints
- `POST /api/calculate-score` - Main credit score calculation
- `POST /api/metrics/payout-usage` - Esusu payout usage ratio
- `POST /api/metrics/savings-acceleration` - Savings growth index
- `POST /api/metrics/completion-rate` - Esusu cycle completion
- `POST /api/metrics/daily-savings-ratio` - Daily vs lump sum savings
- `POST /api/metrics/savings-consistency` - Contribution consistency

### Running the API
The API runs automatically via the configured workflow:
```bash
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

Access points:
- API: http://localhost:5000
- Interactive docs: http://localhost:5000/docs
- Health check: http://localhost:5000/health

### Testing
Run the test suite: `python test_api.py`

All endpoints have been tested and are working correctly.

