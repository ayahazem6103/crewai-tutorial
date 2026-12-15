from config import get_settings
from crewai import LLM

class BaseLLM():
    def __init__(self) -> None:
        self.settings = get_settings()
        # this model only accepts the default temperature (1); passing any other value returns a 400 error
        self.basic_llm = LLM(self.settings.OPENAI_MODEL_ID)