from typing import List
import os
from crewai import Agent, Task
from .BaseLLM import BaseLLM
from pydantic import BaseModel, Field






class SearchQueriesRecommenderAgent(BaseLLM):
    def __init__(self) -> None:
        super().__init__()
        
        
    def get_output_schema(self):
        class SuggestedSearchQueries(BaseModel):
            queries: List[str] = Field(
                ..., title="Suggested search queries to be passed to the search engine",
                min_length=1, max_length=self.settings.NO_KEYWORDS
            )
            
        return SuggestedSearchQueries
        
        
    def get_agent(self) -> Agent:
        agent = Agent(
            role="Search queries recommendation agents",
            goal=(
                "To provide a list of suggest search queries "
                "to be passed to the search engine "
                "the queries must be varied and looking for a specific items"
            ),
            backstory=(
                "the agent is designed to help in looking for products "
                "by providing a list of suggest search queries "
                "to be passed to the search engine based on the context provided."
            ),
            llm = self.basic_llm,
            verbose=True
        )
        return agent
    
    
    def get_task(self) -> Task:
        task = Task(
            description="\n".join([
                "Rankyx is looking to buy {product_name} at the best prices (value for a price strategy)",
                "The campany target any of these websites to buy from: {websites_list}",
                "The company wants to reach all available proucts on the internet to be compared later in another stage.",
                "The stores must sell the product in {country_name}",
                "Generate at maximum {no_keywords} queries.",
                "The search keywords must be in {language} language.",
                "Search keywords must contains specific brands, types or technologies. Avoid general keywords.",
                "The search query must reach an ecommerce webpage for product, and not a blog or listing page."
            ]),
            expected_output="A JSON object containing a list of suggested search queries.",
            output_json= self.get_output_schema(),
            output_file= os.path.join(
                self.settings.OUTPUT_PATH,
                "step_1_suggest_search_queries.json"
            ),
            agent = self.get_agent()
        )
        return task