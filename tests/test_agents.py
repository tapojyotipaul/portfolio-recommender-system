"""Tests for agent modules."""

import pytest

from src.agents import (
    AnalysisAgent,
    MarketAnalysisAgent,
    DataIngestionAgent,
    RecommendationAgent,
)
from src.models import Portfolio, Holding
from src.services import PortfolioService, MarketService


@pytest.fixture
def sample_portfolio():
    """Create a sample portfolio for testing."""
    portfolio = Portfolio()
    portfolio.add_holding(Holding("AAPL", 50, 189.95, "Technology"))
    portfolio.add_holding(Holding("JPM", 25, 171.05, "Finance"))
    return portfolio


@pytest.fixture
def context(sample_portfolio):
    """Create test context."""
    return {
        "portfolio": sample_portfolio,
        "market_conditions": MarketService.get_market_conditions(),
        "sector_performance": MarketService.get_sector_performance(),
        "rating_changes": MarketService.get_rating_changes(),
        "risk_profile": "Moderate",
    }


class TestAnalysisAgent:
    """Test analysis agent."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        agent = AnalysisAgent()
        assert agent.name == "AnalysisAgent"
        assert agent.agent_type == "analysis"

    def test_agent_execution(self, context):
        """Test agent execution."""
        agent = AnalysisAgent()
        result = agent.execute(context)
        assert isinstance(result, str)
        assert "Portfolio Analysis" in result
        assert "Sector Allocation" in result

    def test_agent_run_with_logging(self, context):
        """Test agent run method with logging."""
        agent = AnalysisAgent()
        result = agent.run(context)
        assert isinstance(result, str)
        assert agent.execution_count == 1


class TestMarketAnalysisAgent:
    """Test market analysis agent."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        agent = MarketAnalysisAgent()
        assert agent.name == "MarketAnalysisAgent"
        assert agent.agent_type == "market"

    def test_agent_execution(self, context):
        """Test agent execution."""
        agent = MarketAnalysisAgent()
        result = agent.execute(context)
        assert isinstance(result, str)
        assert "Market Analysis" in result


class TestDataIngestionAgent:
    """Test data ingestion agent."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        agent = DataIngestionAgent()
        assert agent.name == "DataIngestionAgent"
        assert agent.agent_type == "ingestion"

    def test_agent_execution(self, context):
        """Test agent execution."""
        agent = DataIngestionAgent()
        result = agent.execute(context)
        assert isinstance(result, str)
        assert "Data Ingestion" in result


class TestRecommendationAgent:
    """Test recommendation agent."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        agent = RecommendationAgent()
        assert agent.name == "RecommendationAgent"
        assert agent.agent_type == "recommendation"

    def test_agent_execution(self, context):
        """Test agent execution."""
        agent = RecommendationAgent()
        result = agent.execute(context)
        assert isinstance(result, str)
        assert "Recommendations" in result
