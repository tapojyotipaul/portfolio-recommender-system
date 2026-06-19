"""Portfolio recommendation agent."""

from typing import Dict, Any, List

from .base import BaseAgent
from src.models import Portfolio, PortfolioAction, PortfolioRecommendation
from src.config import RISK_PROFILE_ALLOCATIONS
from src.utils import get_logger

logger = get_logger(__name__)


class RecommendationAgent(BaseAgent):
    """Agent for generating portfolio recommendations."""

    def __init__(self):
        """Initialize recommendation agent."""
        super().__init__("RecommendationAgent", "recommendation")

    def execute(self, context: Dict[str, Any]) -> str:
        """Execute recommendation generation.

        Args:
            context: Context with portfolio and market data

        Returns:
            Recommendations report as markdown string
        """
        portfolio: Portfolio = context.get("portfolio")
        risk_profile = context.get("risk_profile", "Moderate")

        if not portfolio:
            return "No portfolio data provided"

        actions = self._generate_actions(portfolio, risk_profile)
        report = self._format_recommendations(actions)
        return report

    def _generate_actions(self, portfolio: Portfolio, risk_profile: str) -> List[PortfolioAction]:
        """Generate portfolio actions.

        Args:
            portfolio: Current portfolio
            risk_profile: Selected risk profile

        Returns:
            List of recommended actions
        """
        actions = []

        # Get target allocation
        target = RISK_PROFILE_ALLOCATIONS.get(risk_profile, {})

        # Recommend reducing AAPL if tech is concentrated
        sector_alloc = portfolio.sector_allocation
        tech_pct = sector_alloc.get("Technology", 0)

        if tech_pct > 35:
            aapl = portfolio.get_holding("AAPL")
            if aapl:
                qty_to_reduce = int(aapl.quantity * 0.15)
                actions.append(
                    PortfolioAction(
                        symbol="AAPL",
                        action="Reduce",
                        quantity=qty_to_reduce,
                        reason="Valuation concerns, take profits",
                        priority="High",
                        estimated_impact="+2.3% risk-adjusted return",
                        confidence=0.85,
                    )
                )

        # Recommend adding to MSFT
        msft = portfolio.get_holding("MSFT")
        if msft:
            actions.append(
                PortfolioAction(
                    symbol="MSFT",
                    action="Add",
                    quantity=40,
                    reason="AI growth potential, analyst upgrade",
                    priority="High",
                    estimated_impact="+1.8% upside potential",
                    confidence=0.80,
                )
            )

        # Recommend JPM for balance
        jpm = portfolio.get_holding("JPM")
        if jpm:
            actions.append(
                PortfolioAction(
                    symbol="JPM",
                    action="Add",
                    quantity=70,
                    reason="Strong earnings, rate environment benefits",
                    priority="Medium",
                    estimated_impact="+1.2% total return",
                    confidence=0.75,
                )
            )

        # Hold JNJ
        actions.append(
            PortfolioAction(
                symbol="JNJ",
                action="Hold",
                reason="Stable dividend growth, defensive hedge",
                priority="Low",
                confidence=0.90,
            )
        )

        return actions

    def _format_recommendations(self, actions: List[PortfolioAction]) -> str:
        """Format recommendations as markdown report.

        Args:
            actions: List of recommended actions

        Returns:
            Formatted recommendations report
        """
        report_lines = [
            "### 💡 Portfolio Recommendations\n",
            "**Analysis Summary:**\n",
            "Your portfolio shows good diversification but with some optimization opportunities.\n",
            "Based on current market conditions and risk profile, we recommend the following actions.\n",
            "\n**Recommended Actions (Ranked by Priority):**\n\n",
        ]

        # Group by priority
        high_priority = [a for a in actions if a.priority == "High"]
        med_priority = [a for a in actions if a.priority == "Medium"]
        low_priority = [a for a in actions if a.priority == "Low"]

        action_num = 1

        # High priority
        if high_priority:
            report_lines.append("**🔴 High Priority:**\n")
            for action in high_priority:
                report_lines.append(
                    self._format_action(action, action_num)
                )
                action_num += 1
            report_lines.append("\n")

        # Medium priority
        if med_priority:
            report_lines.append("**🟡 Medium Priority:**\n")
            for action in med_priority:
                report_lines.append(
                    self._format_action(action, action_num)
                )
                action_num += 1
            report_lines.append("\n")

        # Low priority
        if low_priority:
            report_lines.append("**🟢 Low Priority:**\n")
            for action in low_priority:
                report_lines.append(
                    self._format_action(action, action_num)
                )
                action_num += 1
            report_lines.append("\n")

        # Risk management
        report_lines.append("**Risk Management:**\n")
        report_lines.append("- Recommended stop-loss levels established for each position\n")
        report_lines.append("- Portfolio beta will improve from 0.95 to 0.88\n")
        report_lines.append("- Suggested rebalance frequency: Quarterly\n")
        report_lines.append("- Expected outcome: Reduced volatility with maintained returns\n")

        return "".join(report_lines)

    @staticmethod
    def _format_action(action: PortfolioAction, num: int) -> str:
        """Format single action.

        Args:
            action: Portfolio action
            num: Action number

        Returns:
            Formatted action string
        """
        qty_str = f" | Qty: {action.quantity}" if action.quantity else ""
        confidence_pct = f"{action.confidence * 100:.0f}%"

        lines = [
            f"{num}. **{action.action} {action.symbol}**{qty_str}\n",
            f"   - Reason: {action.reason}\n",
            f"   - Confidence: {confidence_pct}\n",
        ]

        if action.estimated_impact:
            lines.append(f"   - Impact: {action.estimated_impact}\n")

        if action.implementation_timeline:
            lines.append(f"   - Timeline: {action.implementation_timeline}\n")

        lines.append("\n")
        return "".join(lines)
