from pydantic_settings import BaseSettings
from pydantic import SecretStr


class Settings(BaseSettings):
    OPENAI_MODEL_ID: str = "gpt-6-luna"
    OPENAI_API_KEY: SecretStr = SecretStr("")
    AGENTOPS_API_KEY: SecretStr = SecretStr("")
    TAVILY_API_KEY: SecretStr = SecretStr("")
    SCRAPEGRAPHAI_API_KEY: SecretStr = SecretStr("")
    OUTPUT_PATH: str = "./ai-agent-output"
    NO_KEYWORDS: int =10
    
    class Config:
        env_file = ".env"


def get_settings() -> Settings:
    return Settings()
