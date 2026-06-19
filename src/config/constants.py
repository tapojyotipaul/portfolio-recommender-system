"""Application constants and enumerations."""

from enum import Enum

# Application
APP_NAME = "Portfolio Intelligence System"
APP_VERSION = "1.0.0"
DESCRIPTION = "AI-Powered Portfolio Analysis & Recommendation Engine"

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# AI Configuration
MODEL_NAME = "gpt-4"
TEMPERATURE = 0.7
MAX_TOKENS = 1500

# Cache
CACHE_TTL_MINUTES = 5
CACHE_ENABLED = True

# Portfolio
DEFAULT_PORTFOLIO_VALUE = 500000.0
DEFAULT_CURRENCY = "USD"

# Risk Profiles
class RiskProfile(str, Enum):
    """Risk profile enumeration."""
    CONSERVATIVE = "Conservative"
    MODERATE = "Moderate"
    AGGRESSIVE = "Aggressive"

RISK_PROFILE_ALLOCATIONS = {
    RiskProfile.CONSERVATIVE: {"stocks": 40, "bonds": 40, "cash": 20},
    RiskProfile.MODERATE: {"stocks": 60, "bonds": 30, "cash": 10},
    RiskProfile.AGGRESSIVE: {"stocks": 80, "bonds": 15, "cash": 5},
}

# Agent Types
class AgentType(str, Enum):
    """Agent type enumeration."""
    ANALYSIS = "analysis"
    MARKET = "market"
    INGESTION = "ingestion"
    RECOMMENDATION = "recommendation"

# Sectors
class Sector(str, Enum):
    """Market sector enumeration."""
    TECHNOLOGY = "Technology"
    FINANCE = "Finance"
    HEALTHCARE = "Healthcare"
    CONSUMER_STAPLES = "Consumer Staples"
    ENERGY = "Energy"
    COMMODITIES = "Commodities"

# Recommendation Actions
class RecommendationAction(str, Enum):
    """Portfolio action enumeration."""
    BUY = "Buy"
    SELL = "Sell"
    HOLD = "Hold"
    REDUCE = "Reduce"
    ADD = "Add"

# Priority Levels
class Priority(str, Enum):
    """Priority level enumeration."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

# Rebalance Frequency
class RebalanceFrequency(str, Enum):
    """Rebalancing frequency enumeration."""
    MONTHLY = "Monthly"
    QUARTERLY = "Quarterly"
    SEMI_ANNUALLY = "Semi-Annually"
    ANNUALLY = "Annually"
