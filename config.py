from enum import Enum
from typing import Dict

class WorkerSector(str, Enum):
    MARKET_TRADER = "market_trader"
    RIDER_DRIVER = "rider_driver"
    FOOD_TRADER = "food_trader"

SECTOR_WEIGHTS: Dict[WorkerSector, Dict[str, float]] = {
    WorkerSector.MARKET_TRADER: {
        "cash_flow_volatility": 0.15,
        "survival_buffer": 0.10,
        "obligation_burden": 0.20,
        "income_coverage": 0.15,
        "repayment_character": 0.25,
        "savings_discipline": 0.10,
        "social_capital": 0.05
    },
    WorkerSector.RIDER_DRIVER: {
        "cash_flow_volatility": 0.25,
        "survival_buffer": 0.10,
        "obligation_burden": 0.25,
        "income_coverage": 0.15,
        "repayment_character": 0.10,
        "savings_discipline": 0.10,
        "social_capital": 0.05
    },
    WorkerSector.FOOD_TRADER: {
        "cash_flow_volatility": 0.15,
        "survival_buffer": 0.20,
        "obligation_burden": 0.15,
        "income_coverage": 0.15,
        "repayment_character": 0.15,
        "savings_discipline": 0.15,
        "social_capital": 0.05
    }
}

RESILIENCE_FACTORS = {
    "multiple_income_streams": 0.10,
    "asset_ownership": 0.20,
    "work_tenure_6plus_months": 0.10,
    "active_savings_habit": 0.10,
    "strong_informal_credit_history": 0.10
}

MAX_RESILIENCE_BONUS = 0.60

MIN_SCORE = 0
MAX_SCORE = 850
BASE_SCORE_MAX = 100

SCORE_THRESHOLDS = {
    "excellent": (100, 100),
    "good": (70, 99),
    "moderate": (40, 69),
    "poor": (0, 39)
}

SAVINGS_CONSISTENCY_THRESHOLDS = {
    "excellent": (85, 100),
    "good": (70, 84),
    "moderate": (50, 69),
    "poor": (0, 49)
}

SOCIAL_CAPITAL_THRESHOLDS = {
    "strong": (7, 10),
    "moderate": (5, 6),
    "weak": (3, 4),
    "isolated": (0, 2)
}

PAYOUT_USAGE_THRESHOLDS = {
    "excellent": 60,
    "good": 40
}

COMPLETION_RATE_THRESHOLDS = {
    "excellent": 100,
    "good": 80
}

DAILY_SAVINGS_RATIO_THRESHOLDS = {
    "excellent": 70,
    "mixed": 40
}
