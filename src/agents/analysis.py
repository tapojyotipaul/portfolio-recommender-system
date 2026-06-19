"""Portfolio analysis agent."""

from typing import Dict, Any

from .base import BaseAgent
from src.models import Portfolio
from src.utils import get_logger

logger = get_logger(__name__)


class AnalysisAgent(BaseAgent):
    """Agent for analyzing portfolio holdings and structure."""

    def __init__(self):
        """Initialize analysis agent."""
        super().__init__("AnalysisAgent", "analysis")

    def execute(self, context: Dict[str, Any]) -> str:
        """Execute portfolio analysis.

        Args:
            context: Context with portfolio data

        Returns:
            Analysis report as markdown string
        """
        portfolio: Portfolio = context.get("portfolio")
        if not portfolio:
            return "No portfolio data provided"

        report = self._generate_report(portfolio)
        return report

    def _generate_report(self, portfolio: Portfolio) -> str:
        """Generate portfolio analysis report.

        Args:
            portfolio: Portfolio to analyze

        Returns:
            Formatted analysis report
        """
        report_lines = [
            "### 📈 Portfolio Analysis Report\n",
            f"**Total Portfolio Value:** ${portfolio.total_value:,.2f}\n",
            f"**Number of Holdings:** {portfolio.total_holdings}\n",
        ]

        # Sector allocation
        sector_alloc = portfolio.sector_allocation
        if sector_alloc:
            report_lines.append("\n**Sector Allocation:**\n")
            for sector, pct in sorted(sector_alloc.items(), key=lambda x: x[1], reverse=True):
                bar = "█" * int(pct / 5) + "░" * (20 - int(pct / 5))
                report_lines.append(f"- {sector}: {pct:>5.1f}% {bar}\n")

        # Risk assessment
        report_lines.append("\n**Risk Assessment:**\n")

        tech_allocation = sector_alloc.get("Technology", 0)
        if tech_allocation > 40:
            report_lines.append(f"- ⚠️ High concentration in Technology ({tech_allocation:.1f}%)\n")
        else:
            report_lines.append(f"- ✅ Moderate Technology allocation ({tech_allocation:.1f}%)\n")

        # Diversification
        num_sectors = len(sector_alloc)
        num_holdings = portfolio.total_holdings
        report_lines.append(f"- Diversification: {num_holdings} holdings across {num_sectors} sectors\n")

        # Largest position
        if portfolio.largest_position:
            symbol, value = portfolio.largest_position
            pct = (value / portfolio.total_value) * 100
            report_lines.append(f"- Largest position: {symbol} (${value:,.2f}, {pct:.1f}%)\n")

        # Diversification score
        diversification_score = self._calculate_diversification_score(sector_alloc)
        report_lines.append(f"- Diversification Score: {diversification_score:.1f}/10\n")

        report_lines.append("\n**Key Insights:**\n")
        report_lines.append("- Portfolio mix includes growth and defensive holdings\n")
        report_lines.append("- Consider rebalancing if concentration exceeds comfort level\n")

        return "".join(report_lines)

    @staticmethod
    def _calculate_diversification_score(sector_alloc: Dict[str, float]) -> float:
        """Calculate diversification score.

        Args:
            sector_alloc: Sector allocation dictionary

        Returns:
            Diversification score (0-10)
        """
        if not sector_alloc:
            return 0.0

        # Calculate Herfindahl index
        herfindahl = sum(pct**2 for pct in sector_alloc.values()) / 10000
        # Convert to score (0-10)
        score = max(0, 10 * (1 - herfindahl))
        return score
