"""Agent orchestrator for multi-agent coordination."""

from typing import Dict, List, Any, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed

from src.agents import (
    BaseAgent,
    AnalysisAgent,
    MarketAnalysisAgent,
    DataIngestionAgent,
    RecommendationAgent,
)
from src.services import PortfolioService, MarketService
from src.utils import get_logger

logger = get_logger(__name__)


class AgentOrchestrator:
    """Orchestrates multi-agent execution and coordination."""

    def __init__(self):
        """Initialize orchestrator with agents."""
        self.agents: Dict[str, BaseAgent] = {
            "analysis": AnalysisAgent(),
            "market": MarketAnalysisAgent(),
            "ingestion": DataIngestionAgent(),
            "recommendation": RecommendationAgent(),
        }
        self.results: Dict[str, str] = {}

    def execute_all_agents(self, risk_profile: str = "Moderate") -> Dict[str, str]:
        """Execute all agents in parallel.

        Args:
            risk_profile: Selected risk profile

        Returns:
            Dictionary of agent results
        """
        logger.info("Starting parallel agent execution")

        # Build context
        portfolio = PortfolioService.load_portfolio()
        market_data = MarketService.get_market_analysis()

        context = {
            "portfolio": portfolio,
            "market_conditions": market_data["conditions"],
            "sector_performance": market_data["sector_performance"],
            "rating_changes": market_data["rating_changes"],
            "economic_indicators": market_data["economic_indicators"],
            "risk_profile": risk_profile,
        }

        # Execute agents in parallel
        results = {}
        with ThreadPoolExecutor(max_workers=4) as executor:
            future_to_agent = {
                executor.submit(agent.run, context): name
                for name, agent in self.agents.items()
            }

            for future in as_completed(future_to_agent):
                agent_name = future_to_agent[future]
                try:
                    result = future.result()
                    results[agent_name] = result
                    logger.info(f"Completed {agent_name} agent")
                except Exception as e:
                    logger.error(f"Error in {agent_name} agent: {str(e)}")
                    results[agent_name] = f"Error: {str(e)}"

        self.results = results
        logger.info("Completed all agent executions")
        return results

    def execute_specific_agents(
        self, agent_names: List[str], risk_profile: str = "Moderate"
    ) -> Dict[str, str]:
        """Execute specific agents.

        Args:
            agent_names: List of agent names to execute
            risk_profile: Selected risk profile

        Returns:
            Dictionary of agent results
        """
        logger.info(f"Starting execution of agents: {agent_names}")

        # Build context
        portfolio = PortfolioService.load_portfolio()
        market_data = MarketService.get_market_analysis()

        context = {
            "portfolio": portfolio,
            "market_conditions": market_data["conditions"],
            "sector_performance": market_data["sector_performance"],
            "rating_changes": market_data["rating_changes"],
            "economic_indicators": market_data["economic_indicators"],
            "risk_profile": risk_profile,
        }

        results = {}
        for agent_name in agent_names:
            if agent_name in self.agents:
                agent = self.agents[agent_name]
                try:
                    result = agent.run(context)
                    results[agent_name] = result
                    logger.info(f"Completed {agent_name} agent")
                except Exception as e:
                    logger.error(f"Error in {agent_name} agent: {str(e)}")
                    results[agent_name] = f"Error: {str(e)}"
            else:
                logger.warning(f"Unknown agent: {agent_name}")

        self.results.update(results)
        return results

    def get_results(self, agent_name: Optional[str] = None) -> Dict[str, str]:
        """Get agent results.

        Args:
            agent_name: Optional specific agent name

        Returns:
            Agent results dictionary
        """
        if agent_name:
            return {agent_name: self.results.get(agent_name, "No result")}
        return self.results

    def get_agent_stats(self) -> Dict[str, Any]:
        """Get statistics for all agents.

        Returns:
            Agent statistics
        """
        stats = {}
        for name, agent in self.agents.items():
            stats[name] = agent.get_stats()
        return stats

    def clear_results(self) -> None:
        """Clear stored results."""
        self.results.clear()
        logger.debug("Cleared orchestrator results")


# Global orchestrator instance
orchestrator = AgentOrchestrator()
