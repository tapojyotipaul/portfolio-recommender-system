"""Application settings and configuration management."""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Application settings."""

    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "mock-api-key-for-testing")
    MODEL: str = os.getenv("MODEL", "gpt-4")

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.path.join(os.path.dirname(__file__), "../../logs/app.log")

    # Streamlit
    STREAMLIT_THEME_PRIMARY: str = "#0066cc"
    STREAMLIT_THEME_BACKGROUND: str = "#ffffff"
    STREAMLIT_PAGE_ICON: str = "📊"

    # Cache
    CACHE_ENABLED: bool = True
    CACHE_TTL_SECONDS: int = 300  # 5 minutes

    # Database (future use)
    DATABASE_URL: Optional[str] = os.getenv("DATABASE_URL")

    # API Keys (future use)
    SLACK_TOKEN: Optional[str] = os.getenv("SLACK_TOKEN")
    ALPHA_VANTAGE_KEY: Optional[str] = os.getenv("ALPHA_VANTAGE_KEY")

    # Feature Flags
    USE_MOCK_DATA: bool = True  # Set to False to use real APIs
    ENABLE_REAL_MARKET_DATA: bool = False
    ENABLE_DATABASE: bool = False

    @classmethod
    def is_production(cls) -> bool:
        """Check if running in production."""
        return os.getenv("ENVIRONMENT") == "production"

    @classmethod
    def is_development(cls) -> bool:
        """Check if running in development."""
        return os.getenv("ENVIRONMENT", "development") == "development"

    @classmethod
    def get_log_file_path(cls) -> str:
        """Get log file path."""
        os.makedirs(os.path.dirname(cls.LOG_FILE), exist_ok=True)
        return cls.LOG_FILE


# Create global settings instance
settings = Settings()
