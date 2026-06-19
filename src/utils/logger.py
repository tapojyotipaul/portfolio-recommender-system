"""Logging configuration and utilities."""

import logging
import os
from typing import Optional

from src.config import settings


class Logger:
    """Custom logger with file and console handlers."""

    _instance: Optional["Logger"] = None
    _logger: Optional[logging.Logger] = None

    def __new__(cls) -> "Logger":
        """Implement singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self) -> None:
        """Initialize logger with handlers."""
        self._logger = logging.getLogger(__name__)
        self._logger.setLevel(logging.INFO)

        if not self._logger.handlers:
            # Console handler
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.DEBUG)

            # File handler
            log_file = settings.get_log_file_path()
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.DEBUG)

            # Formatter
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            console_handler.setFormatter(formatter)
            file_handler.setFormatter(formatter)

            self._logger.addHandler(console_handler)
            self._logger.addHandler(file_handler)

    def get_logger(self, name: str) -> logging.Logger:
        """Get logger for module."""
        return logging.getLogger(name)

    def info(self, message: str) -> None:
        """Log info message."""
        if self._logger:
            self._logger.info(message)

    def error(self, message: str, exc_info: bool = False) -> None:
        """Log error message."""
        if self._logger:
            self._logger.error(message, exc_info=exc_info)

    def debug(self, message: str) -> None:
        """Log debug message."""
        if self._logger:
            self._logger.debug(message)

    def warning(self, message: str) -> None:
        """Log warning message."""
        if self._logger:
            self._logger.warning(message)


# Global logger instance
logger = Logger()


def get_logger(name: str) -> logging.Logger:
    """Get logger for specific module."""
    return logger.get_logger(name)
