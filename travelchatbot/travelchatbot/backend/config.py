import os
from dotenv import load_dotenv


load_dotenv()

class Settings:
    """
    Central configuration class for the Travel Chatbot backend.
    Handles API keys, model configs, and default values.
    """

    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Server Configuration
    APP_NAME: str = "Travel AI Chatbot"
    VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Travel Defaults
    DEFAULT_BUDGET: int = 50000
    DEFAULT_DAYS: int = 3
    DEFAULT_CURRENCY: str = "INR"

    # Wikipedia Config
    WIKI_LANG: str = "en"

    # Chat Settings
    MAX_TOKENS: int = 800
    TEMPERATURE: float = 0.7

    # Validation checks
    @classmethod
    def validate(cls):
        if not cls.OPENAI_API_KEY:
            raise ValueError("❌ OPENAI_API_KEY is missing in .env")

        if cls.MAX_TOKENS > 2000:
            raise ValueError("⚠️ MAX_TOKENS too high")

        return True


# Initialize settings
settings = Settings()

# Validate on
try:
    settings.validate()
except Exception as e:
    print(str(e))


def print_config():
    """
    Debug helper to print current config
    """
    print("=== CONFIGURATION ===")
    print(f"App: {settings.APP_NAME}")
    print(f"Model: {settings.OPENAI_MODEL}")
    print(f"Debug: {settings.DEBUG}")
    print("=====================")


if __name__ == "__main__":
    print_config()