"""Market analysis agent."""

from typing import Dict, Any

from .base import BaseAgent
from src.models import MarketConditions
from src.utils import get_logger

logger = get_logger(__name__)


class MarketAnalysisAgent(BaseAgent):
    """Agent for analyzing market conditions and economic indicators."""

    def __init__(self):
        """Initialize market analysis agent."""
        super().__init__("MarketAnalysisAgent", "market")

    def execute(self, context: Dict[str, Any]) -> str:
        """Execute market analysis.

        Args:
            context: Context with market data

        Returns:
            Market analysis report as markdown string
        """
        market_conditions = context.get("market_conditions")
        sector_performance = context.get("sector_performance")

        if not market_conditions:
            return "No market data provided"

        report = self._generate_report(market_conditions, sector_performance or {})
        return report

    def _generate_report(self, conditions: Dict[str, Any], performance: Dict[str, float]) -> str:
        """Generate market analysis report.

        Args:
            conditions: Market conditions dictionary
            performance: Sector performance dictionary

        Returns:
            Formatted market analysis report
        """
        report_lines = ["### 🌍 Market Analysis Report\n"]

        # Economic conditions
        report_lines.append("**Current Economic Environment:**\n")
        report_lines.append(f"- Interest Rate: {conditions.get('interest_rate', 'N/A')}%\n")
        report_lines.append(f"- Inflation Rate: {conditions.get('inflation_rate', 'N/A')}%\n")
        report_lines.append(f"- Unemployment: {conditions.get('unemployment_rate', 'N/A')}%\n")
        report_lines.append(f"- VIX Index: {conditions.get('vix_index', 'N/A')}\n")

        # Volatility assessment
        vix = conditions.get("vix_index", 0)
        vix_assessment = self._assess_vix(vix)
        report_lines.append(f"- Market Volatility: {vix_assessment}\n")

        # Market trend
        report_lines.append(f"\n**Market Sentiment:**\n")
        report_lines.append(f"- Trend: {conditions.get('market_trend', 'N/A')}\n")
        report_lines.append(f"- Fed Sentiment: {conditions.get('fed_sentiment', 'N/A')}\n")

        # Sector performance
        if performance:
            report_lines.append("\n**Sector Performance (YTD):**\n")
            sorted_sectors = sorted(performance.items(), key=lambda x: x[1], reverse=True)
            for sector, perf in sorted_sectors:
                trend = "📈" if perf > 0 else "📉" if perf < 0 else "➡️"
                bar_length = int(abs(perf) / 2)
                if perf > 0:
                    bar = "█" * bar_length
                else:
                    bar = "▓" * bar_length
                report_lines.append(f"- {sector:20s}: {perf:>6.1f}% {trend} {bar}\n")

        # Market outlook
        report_lines.append("\n**Market Outlook:**\n")
        report_lines.extend(self._generate_outlook(conditions, performance))

        return "".join(report_lines)

    @staticmethod
    def _assess_vix(vix: float) -> str:
        """Assess market volatility based on VIX.

        Args:
            vix: VIX index value

        Returns:
            Volatility assessment
        """
        if vix < 12:
            return "Low - Complacency risk"
        elif vix < 20:
            return "Normal - Healthy levels"
        elif vix < 30:
            return "Elevated - Increased caution recommended"
        else:
            return "High - Extreme volatility, defensive positioning"

    @staticmethod
    def _generate_outlook(conditions: Dict[str, Any], performance: Dict[str, float]) -> list:
        """Generate market outlook insights.

        Args:
            conditions: Market conditions
            performance: Sector performance

        Returns:
            List of outlook insights
        """
        insights = []
        rate = conditions.get("interest_rate", 0)
        inflation = conditions.get("inflation_rate", 0)

        if rate > 5:
            insights.append("- Higher rates pressuring growth stocks\n")
        if inflation > 4:
            insights.append("- Elevated inflation may impact consumer demand\n")
        if len(performance) > 0:
            best_sector = max(performance.items(), key=lambda x: x[1])
            insights.append(f"- {best_sector[0]} showing strong momentum\n")

        if not insights:
            insights.append("- Market conditions stable, monitor for changes\n")

        return insights
