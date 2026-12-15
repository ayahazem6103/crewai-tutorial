from typing import Dict

from config import get_settings
from tavily import TavilyClient
from crewai.tools import BaseTool
from pydantic import PrivateAttr


class TavilyWebSearchTool(BaseTool):
    name: str = "search_query"
    description: str = "Useful for search-based queries. Use this to find current information about any query related pages using a search engine"
    _web_search_client: TavilyClient = PrivateAttr()

    def model_post_init(self, __context) -> None:
        super().model_post_init(__context)
        self._web_search_client = TavilyClient(
            api_key=get_settings().TAVILY_API_KEY.get_secret_value()
        )

    def _run(self, query: str) -> Dict:
        return self._web_search_client.search(query)
