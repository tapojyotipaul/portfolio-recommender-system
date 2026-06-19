"""Market service for managing market data and analysis."""

from typing import Dict, Any

from src.models import MarketConditions, EconomicIndicators, SectorPerformance
from src.config import (
    MOCK_MARKET_CONDITIONS,
    MOCK_ECONOMIC_INDICATORS,
    MOCK_SECTOR_PERFORMANCE,
    MOCK_RATING_CHANGES,
)
from src.utils import get_logger, cached

logger = get_logger(__name__)


class MarketService:
    """Service for market data operations."""

    @staticmethod
    @cached(ttl_seconds=60)
    def get_market_conditions() -> Dict[str, Any]:
        """Get current market conditions.

        Returns:
            Market conditions dictionary
        """
        conditions = {
            "interest_rate": MOCK_MARKET_CONDITIONS["interest_rate"],
            "inflation_rate": MOCK_MARKET_CONDITIONS["inflation_rate"],
            "unemployment_rate": MOCK_MARKET_CONDITIONS["unemployment_rate"],
            "vix_index": MOCK_MARKET_CONDITIONS["vix_index"],
            "market_trend": MOCK_MARKET_CONDITIONS["market_trend"],
            "fed_sentiment": MOCK_MARKET_CONDITIONS["fed_sentiment"],
        }
        logger.debug("Retrieved market conditions")
        return conditions

    @staticmethod
    @cached(ttl_seconds=60)
    def get_economic_indicators() -> Dict[str, Any]:
        """Get economic indicators.

        Returns:
            Economic indicators dictionary
        """
        return MOCK_ECONOMIC_INDICATORS.copy()

    @staticmethod
    @cached(ttl_seconds=60)
    def get_sector_performance() -> Dict[str, float]:
        """Get sector performance.

        Returns:
            Sector performance dictionary
        """
        return MOCK_SECTOR_PERFORMANCE.copy()

    @staticmethod
    @cached(ttl_seconds=300)
    def get_rating_changes() -> Dict[str, Dict[str, str]]:
        """Get rating changes.

        Returns:
            Rating changes dictionary
        """
        return MOCK_RATING_CHANGES.copy()

    @staticmethod
    def get_market_analysis() -> Dict[str, Any]:
        """Get complete market analysis.

        Returns:
            Market analysis dictionary
        """
        return {
            "conditions": MarketService.get_market_conditions(),
            "economic_indicators": MarketService.get_economic_indicators(),
            "sector_performance": MarketService.get_sector_performance(),
            "rating_changes": MarketService.get_rating_changes(),
        }

    @staticmethod
    def assess_market_sentiment() -> str:
        """Assess market sentiment.

        Returns:
            Sentiment assessment string
        """
        conditions = MarketService.get_market_conditions()
        vix = conditions.get("vix_index", 0)
        rate = conditions.get("interest_rate", 0)

        if vix < 15 and rate < 4:
            return "Bullish - Favorable conditions"
        elif vix < 20 and 4 <= rate < 6:
            return "Neutral - Balanced environment"
        elif vix >= 20 or rate >= 6:
            return "Bearish - Elevated caution recommended"
        else:
            return "Mixed - Monitor for changes"

    @staticmethod
    def get_sector_recommendation(performance: Dict[str, float]) -> Dict[str, str]:
        """Get sector recommendations based on performance.

        Args:
            performance: Sector performance dictionary

        Returns:
            Sector recommendations
        """
        if not performance:
            return {}

        sorted_sectors = sorted(performance.items(), key=lambda x: x[1], reverse=True)
        best = sorted_sectors[0] if sorted_sectors else None
        worst = sorted_sectors[-1] if sorted_sectors else None

        recommendations = {}
        if best:
            recommendations[best[0]] = "Overweight - Strong momentum"
        if worst:
            recommendations[worst[0]] = "Underweight - Weak performance"

        return recommendations
