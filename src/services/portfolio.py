"""Portfolio service for managing portfolio data and operations."""

from typing import Dict, List, Optional

from src.models import Portfolio, Holding
from src.config import MOCK_HOLDINGS, MOCK_SECTOR_PERFORMANCE
from src.utils import get_logger, cached

logger = get_logger(__name__)


class PortfolioService:
    """Service for portfolio operations."""

    @staticmethod
    @cached(ttl_seconds=300)
    def load_portfolio() -> Portfolio:
        """Load portfolio from mock data.

        Returns:
            Portfolio object
        """
        portfolio = Portfolio()

        for symbol, data in MOCK_HOLDINGS.items():
            holding = Holding(
                symbol=symbol,
                quantity=data["qty"],
                price=data["price"],
                sector=data["sector"],
            )
            portfolio.add_holding(holding)

        logger.info(f"Loaded portfolio with {portfolio.total_holdings} holdings")
        return portfolio

    @staticmethod
    def get_sector_allocation(portfolio: Portfolio) -> Dict[str, float]:
        """Get sector allocation.

        Args:
            portfolio: Portfolio object

        Returns:
            Sector allocation dictionary
        """
        return portfolio.sector_allocation

    @staticmethod
    def get_portfolio_summary(portfolio: Portfolio) -> Dict:
        """Get portfolio summary.

        Args:
            portfolio: Portfolio object

        Returns:
            Summary dictionary
        """
        largest = portfolio.largest_position
        largest_symbol, largest_value = largest if largest else ("N/A", 0)

        return {
            "total_value": portfolio.total_value,
            "holdings_count": portfolio.total_holdings,
            "sector_allocation": portfolio.sector_allocation,
            "largest_position": {
                "symbol": largest_symbol,
                "value": largest_value,
            },
            "cash_position": portfolio.cash_position,
        }

    @staticmethod
    def rebalance_portfolio(portfolio: Portfolio, target_allocation: Dict[str, float]) -> Dict:
        """Calculate rebalancing needs.

        Args:
            portfolio: Current portfolio
            target_allocation: Target allocation percentages

        Returns:
            Rebalancing instructions
        """
        current = portfolio.sector_allocation
        instructions = {}

        for sector, target_pct in target_allocation.items():
            current_pct = current.get(sector, 0)
            diff = target_pct - current_pct

            if abs(diff) > 0.5:  # Only rebalance if difference > 0.5%
                instructions[sector] = {
                    "current": current_pct,
                    "target": target_pct,
                    "action": "increase" if diff > 0 else "decrease",
                    "amount": abs(diff),
                }

        logger.info(f"Generated rebalancing instructions for {len(instructions)} sectors")
        return instructions

    @staticmethod
    def calculate_risk_metrics(portfolio: Portfolio) -> Dict:
        """Calculate portfolio risk metrics.

        Args:
            portfolio: Portfolio object

        Returns:
            Risk metrics dictionary
        """
        # Simplified risk metrics calculation
        tech_pct = portfolio.sector_allocation.get("Technology", 0)
        finance_pct = portfolio.sector_allocation.get("Finance", 0)
        healthcare_pct = portfolio.sector_allocation.get("Healthcare", 0)

        # Beta estimation (simplified)
        beta = 0.85 + (tech_pct * 0.003)

        # Volatility estimation (simplified)
        volatility = 10 + (tech_pct * 0.15)

        # Sharpe ratio estimation (simplified)
        sharpe = 1.4 + (healthcare_pct * 0.01)

        return {
            "beta": round(beta, 2),
            "volatility": round(volatility, 2),
            "sharpe_ratio": round(sharpe, 2),
            "max_drawdown": -18.5,
            "risk_level": "Medium" if beta < 1 else "High",
        }
