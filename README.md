# Rankyx procurement crew

A CrewAI crew that searches online stores for a product, extracts the product details and writes an HTML procurement report.

Based on the course [AI Agents using CrewAI](https://www.youtube.com/watch?v=DDR4A8-MLQs).

## The four agents

The agents run in order, and each one passes its result to the next.

| Step | Agent | Tool | What it writes |
|------|-------|------|----------------|
| 1 | `SearchQueriesRecommenderAgent` suggests search queries | none | `step_1_suggest_search_queries.json` |
| 2 | `SearchEngineAgent` runs the queries and keeps product pages | `TavilyWebSearchTool` | `step_2_search_results.json` |
| 3 | `ScrapingAgent` extracts the details of the best products | `ScrapeGraphWebCrawlTool` | `step_3_extracted_products.json` |
| 4 | `ProcurementReportAuthorAgent` writes the report | none | `step_4_procurement_report.html` |

The output files go in `OUTPUT_PATH` (`./ai-agent-output` by default).

## Setup

```bash
uv sync
cp .env.example .env
```

Put your API keys for OpenAI, Tavily, ScrapeGraphAI and AgentOps in `.env`.

## Run

```bash
uv run python main.py
```

To search for a different product, change the `inputs` passed to `kickoff` in `main.py`: `product_name`, `websites_list`, `country_name`, `language`, `score_th` and `top_recommendations_no`.

# Notes
- some products in final reports are missing prices, and some urls redircts to to catalog pages not a single product