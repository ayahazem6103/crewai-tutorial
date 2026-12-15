from typing import List
import os
from crewai import Agent, Task
from .BaseLLM import BaseLLM
from pydantic import BaseModel, Field
from tools import TavilyWebSearchTool


class SearchEngineAgent(BaseLLM):
    def __init__(self) -> None:
        super().__init__()
        self.tools = [TavilyWebSearchTool()]


    def get_output_schema(self):
        class SingleSearchResult(BaseModel):
            title: str
            url: str = Field(..., title="the page url")
            content: str
            score: float
            search_query: str

        class AllSearchResults(BaseModel):
            results: List[SingleSearchResult]

        return AllSearchResults


    def get_agent(self) -> Agent:
        agent = Agent(
            role="Search Engine Agent",
            goal="To search for products based on the suggested search query",
            backstory=(
                "The agent is designed to help in looking for products "
                "by searching for products based on the suggested search queries."
            ),
            llm=self.basic_llm,
            verbose=True,
            tools=self.tools
        )
        return agent


    def get_task(self) -> Task:
        task = Task(
            description="\n".join([
                "The task is to search for products based on the suggested search queries.",
                "You have to collect results from multiple search queries.",
                "Ignore any suspicious links or not an ecommerce single product website link.",
                "Ignore any search results with confidence score less than ({score_th}) .",
                "The search results will be used to compare prices of products from different websites.",
            ]),
            expected_output="A JSON object containing the search results.",
            output_json=self.get_output_schema(),
            output_file=os.path.join(
                self.settings.OUTPUT_PATH,
                "step_2_search_results.json"
            ),
            agent=self.get_agent()
        )
        return task
