"""Market and economic data models."""

from dataclasses import dataclass, field
from typing import Dict, Optional
from datetime import datetime


@dataclass
class MarketConditions:
    """Current market conditions."""

    interest_rate: float
    inflation_rate: float
    unemployment_rate: float
    vix_index: float
    market_trend: str
    fed_sentiment: str
    timestamp: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def __repr__(self) -> str:
        return (
            f"MarketConditions(rate={self.interest_rate}%, "
            f"inflation={self.inflation_rate}%, vix={self.vix_index})"
        )


@dataclass
class EconomicIndicators:
    """Economic indicators."""

    gdp_growth: str
    employment_status: str
    inflation_trend: str
    timestamp: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class SectorPerformance:
    """Sector performance metrics."""

    sector_returns: Dict[str, float] = field(default_factory=dict)
    timestamp: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def get_sector_return(self, sector: str) -> Optional[float]:
        """Get return for specific sector."""
        return self.sector_returns.get(sector)

    def best_performing_sector(self) -> Optional[tuple]:
        """Get best performing sector."""
        if not self.sector_returns:
            return None
        return max(self.sector_returns.items(), key=lambda x: x[1])

    def worst_performing_sector(self) -> Optional[tuple]:
        """Get worst performing sector."""
        if not self.sector_returns:
            return None
        return min(self.sector_returns.items(), key=lambda x: x[1])


@dataclass
class RatingChange:
    """Analyst rating change."""

    symbol: str
    old_rating: str
    new_rating: str
    reason: str
    analyst: Optional[str] = None
    date: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize date if not provided."""
        if self.date is None:
            self.date = datetime.now()

    @property
    def is_upgrade(self) -> bool:
        """Check if rating was upgraded."""
        ratings = ["Sell", "Underweight", "Hold", "Overweight", "Buy"]
        return ratings.index(self.new_rating) > ratings.index(self.old_rating)

    @property
    def is_downgrade(self) -> bool:
        """Check if rating was downgraded."""
        return not self.is_upgrade
