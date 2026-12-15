import os
from crewai import Crew, Process
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource
import agentops
from config import get_settings
from agents import (
    SearchQueriesRecommenderAgent,
    SearchEngineAgent,
    ScrapingAgent,
    ProcurementReportAuthorAgent
)

settings = get_settings()

about_company = "Rankyx is a company that provides AI solutions to help websites refine their search and recommendation systems."
company_context = StringKnowledgeSource(content=about_company)


def run_rankyx_crew():
    agentops.init(
        api_key=settings.AGENTOPS_API_KEY.get_secret_value(),
        skip_auto_end_session=True
    )
    
    os.makedirs(settings.OUTPUT_PATH, exist_ok=True)
    
    search_queries_recommender_agent = SearchQueriesRecommenderAgent()
    search_engine_agent = SearchEngineAgent()
    scraping_agent = ScrapingAgent()
    procurement_report_author_agent = ProcurementReportAuthorAgent()
    
    rankyx_crew = Crew(
        agents = [
            search_queries_recommender_agent.get_agent(),
            search_engine_agent.get_agent(),
            scraping_agent.get_agent(),
            procurement_report_author_agent.get_agent()
        ],
        tasks = [
            search_queries_recommender_agent.get_task(),
            search_engine_agent.get_task(),
            scraping_agent.get_task(),
            procurement_report_author_agent.get_task()
        ],
        process= Process.sequential,
        knowledge_sources=[company_context]
    )
    
    crew_results = rankyx_crew.kickoff(
        inputs = {
            "product_name": "comfortable office chairs",
            "websites_list": ["www.amazon.eg", "www.jumia.com.eg", "www.noon.com/egypt-en"],
            "country_name": "Egypt",
            "no_keywords": settings.NO_KEYWORDS,
            "language": "Arabic",
            "score_th": 0.10,
            "top_recommendations_no": 10
        }
    )
    
    return crew_results

def main():
    print(run_rankyx_crew())
    


if __name__ == "__main__":
    main()
