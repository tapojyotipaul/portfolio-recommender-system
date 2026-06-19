"""Recommendation and action models."""

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum
from datetime import datetime


@dataclass
class PortfolioAction:
    """Represents a recommended portfolio action."""

    symbol: str
    action: str  # Buy, Sell, Hold, Reduce, Add
    quantity: Optional[int] = None
    target_price: Optional[float] = None
    reason: str = ""
    priority: str = "Medium"  # High, Medium, Low
    estimated_impact: Optional[str] = None
    confidence: float = 0.75
    implementation_timeline: str = "Immediate"
    date_created: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        qty_str = f", qty={self.quantity}" if self.quantity else ""
        return (
            f"PortfolioAction({self.symbol} {self.action}{qty_str}, "
            f"priority={self.priority}, confidence={self.confidence:.1%})"
        )


@dataclass
class PortfolioRecommendation:
    """Complete portfolio recommendation."""

    actions: list[PortfolioAction] = field(default_factory=list)
    summary: str = ""
    risk_assessment: Optional[str] = None
    expected_impact: Optional[str] = None
    implementation_cost: Optional[float] = None
    generated_at: datetime = field(default_factory=datetime.now)
    agent_name: str = "recommendation-agent"

    @property
    def high_priority_actions(self) -> list[PortfolioAction]:
        """Get high priority actions."""
        return [a for a in self.actions if a.priority == "High"]

    @property
    def medium_priority_actions(self) -> list[PortfolioAction]:
        """Get medium priority actions."""
        return [a for a in self.actions if a.priority == "Medium"]

    @property
    def low_priority_actions(self) -> list[PortfolioAction]:
        """Get low priority actions."""
        return [a for a in self.actions if a.priority == "Low"]

    def add_action(self, action: PortfolioAction) -> None:
        """Add action to recommendation."""
        self.actions.append(action)

    def __repr__(self) -> str:
        return (
            f"PortfolioRecommendation({len(self.actions)} actions, "
            f"high={len(self.high_priority_actions)})"
        )


@dataclass
class RiskMetrics:
    """Portfolio risk metrics."""

    beta: float = 0.0
    volatility: float = 0.0
    sharpe_ratio: float = 0.0
    max_drawdown: float = 0.0
    value_at_risk_95: Optional[float] = None
    correlation_with_market: float = 0.0

    @property
    def risk_level(self) -> str:
        """Determine risk level based on metrics."""
        if self.volatility < 10:
            return "Low"
        elif self.volatility < 15:
            return "Medium"
        elif self.volatility < 20:
            return "High"
        else:
            return "Very High"

    def __repr__(self) -> str:
        return (
            f"RiskMetrics(beta={self.beta:.2f}, volatility={self.volatility:.2f}%, "
            f"sharpe={self.sharpe_ratio:.2f})"
        )


@dataclass
class RiskComparison:
    """Comparison of current vs recommended portfolio risk."""

    current: RiskMetrics
    recommended: RiskMetrics
    improvement_pct: float = 0.0

    @property
    def risk_reduced(self) -> bool:
        """Check if risk is reduced."""
        return self.recommended.volatility < self.current.volatility

    @property
    def returns_maintained(self) -> bool:
        """Check if returns are maintained or improved."""
        return self.recommended.sharpe_ratio >= self.current.sharpe_ratio

    def __repr__(self) -> str:
        direction = "↓" if self.risk_reduced else "↑"
        return f"RiskComparison({self.current.volatility:.1f}% {direction} {self.recommended.volatility:.1f}%)"
