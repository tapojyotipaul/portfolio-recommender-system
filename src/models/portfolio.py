"""Portfolio data models."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from decimal import Decimal


@dataclass
class Holding:
    """Represents a single portfolio holding."""

    symbol: str
    quantity: int
    price: float
    sector: str
    purchase_price: Optional[float] = None
    purchase_date: Optional[str] = None

    @property
    def value(self) -> float:
        """Calculate holding value."""
        return self.quantity * self.price

    @property
    def gain_loss_pct(self) -> Optional[float]:
        """Calculate gain/loss percentage."""
        if self.purchase_price is None:
            return None
        return ((self.price - self.purchase_price) / self.purchase_price) * 100

    def __repr__(self) -> str:
        return f"Holding(symbol={self.symbol}, qty={self.quantity}, value=${self.value:,.2f})"


@dataclass
class Portfolio:
    """Represents the entire portfolio."""

    holdings: Dict[str, Holding] = field(default_factory=dict)
    cash_position: float = 0.0
    currency: str = "USD"

    @property
    def total_value(self) -> float:
        """Calculate total portfolio value."""
        return sum(h.value for h in self.holdings.values()) + self.cash_position

    @property
    def total_holdings(self) -> int:
        """Get number of holdings."""
        return len(self.holdings)

    @property
    def sector_allocation(self) -> Dict[str, float]:
        """Get sector allocation percentages."""
        if self.total_value == 0:
            return {}

        sector_values: Dict[str, float] = {}
        for holding in self.holdings.values():
            sector_values[holding.sector] = sector_values.get(holding.sector, 0) + holding.value

        return {
            sector: round((value / self.total_value) * 100, 2)
            for sector, value in sector_values.items()
        }

    @property
    def largest_position(self) -> Optional[tuple]:
        """Get largest holding by value."""
        if not self.holdings:
            return None
        largest = max(self.holdings.items(), key=lambda x: x[1].value)
        return (largest[0], largest[1].value)

    def add_holding(self, holding: Holding) -> None:
        """Add holding to portfolio."""
        self.holdings[holding.symbol] = holding

    def remove_holding(self, symbol: str) -> None:
        """Remove holding from portfolio."""
        if symbol in self.holdings:
            del self.holdings[symbol]

    def get_holding(self, symbol: str) -> Optional[Holding]:
        """Get specific holding."""
        return self.holdings.get(symbol)

    def __repr__(self) -> str:
        return f"Portfolio(total_value=${self.total_value:,.2f}, holdings={self.total_holdings})"
