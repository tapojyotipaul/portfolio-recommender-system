"""Base agent class for multi-agent system."""

from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime

from src.utils import get_logger

logger = get_logger(__name__)


class BaseAgent(ABC):
    """Abstract base class for all agents."""

    def __init__(self, name: str, agent_type: str):
        """Initialize agent.

        Args:
            name: Agent name
            agent_type: Type of agent
        """
        self.name = name
        self.agent_type = agent_type
        self.created_at = datetime.now()
        self.last_run = None
        self.execution_count = 0

    @abstractmethod
    def execute(self, context: Dict[str, Any]) -> str:
        """Execute agent logic.

        Args:
            context: Context dictionary with data for agent

        Returns:
            Agent response as formatted string
        """
        pass

    def run(self, context: Dict[str, Any]) -> str:
        """Run agent with logging.

        Args:
            context: Context dictionary

        Returns:
            Agent response
        """
        try:
            logger.debug(f"Starting {self.name} execution")
            result = self.execute(context)
            self.last_run = datetime.now()
            self.execution_count += 1
            logger.debug(f"Completed {self.name} execution")
            return result
        except Exception as e:
            logger.error(f"Error in {self.name}: {str(e)}", exc_info=True)
            return f"Error in {self.name}: {str(e)}"

    def get_stats(self) -> Dict[str, Any]:
        """Get agent statistics.

        Returns:
            Statistics dictionary
        """
        return {
            "name": self.name,
            "type": self.agent_type,
            "created_at": self.created_at.isoformat(),
            "last_run": self.last_run.isoformat() if self.last_run else None,
            "execution_count": self.execution_count,
        }

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name}, type={self.agent_type})"
