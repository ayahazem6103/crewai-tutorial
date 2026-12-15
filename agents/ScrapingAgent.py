from typing import List
import os
from crewai import Agent, Task
from .BaseLLM import BaseLLM
from pydantic import BaseModel
from tools import ScrapeGraphWebCrawlTool
from tools.ScrapeGraphWebCrawlTool import SingleExtractedProduct


class ScrapingAgent(BaseLLM):
    def __init__(self) -> None:
        super().__init__()
        self.tools = [ScrapeGraphWebCrawlTool()]


    def get_output_schema(self):
        class AllExtractedProducts(BaseModel):
            products: List[SingleExtractedProduct]

        return AllExtractedProducts


    def get_agent(self) -> Agent:
        agent = Agent(
            role="Web scraping agent",
            goal="To extract details from any website",
            backstory=(
                "The agent is designed to help in looking for required values from any website url. "
                "These details will be used to decide which best product to buy."
            ),
            llm=self.basic_llm,
            tools=self.tools,
            verbose=True
        )
        return agent


    def get_task(self) -> Task:
        task = Task(
            description="\n".join([
                "The task is to extract product details from any ecommerce store page url.",
                "The task has to collect results from multiple pages urls.",
                "Collect the best {top_recommendations_no} products from the search results.",
            ]),
            expected_output="A JSON object containing products details",
            output_json=self.get_output_schema(),
            output_file=os.path.join(
                self.settings.OUTPUT_PATH,
                "step_3_extracted_products.json"
            ),
            agent=self.get_agent()
        )
        return task
