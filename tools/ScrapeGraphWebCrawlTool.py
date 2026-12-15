from typing import Any, Dict, List, Optional
import json
from pydantic import BaseModel, Field, PrivateAttr
from scrapegraph_py import ScrapeGraphAI
from crewai.tools import BaseTool
from config import get_settings


class ProductSpec(BaseModel):
    specification_name: str
    specification_value: str


class SingleExtractedProduct(BaseModel):
    page_url: str = Field(..., title="The original url of the product page")
    product_title: str = Field(..., title="The title of the product")
    product_image_url: str = Field(..., title="The url of the product image")
    product_url: str = Field(..., title="The url of the product")
    product_current_price: float = Field(..., title="The current price of the product")
    product_original_price: Optional[float] = Field(title="The original price of the product before discount. Set to None if no discount", default=None)
    product_discount_percentage: Optional[float] = Field(title="The discount percentage of the product. Set to None if no discount", default=None)

    product_specs: List[ProductSpec] = Field(
        ..., title="The specifications of the product. Focus on the most important specs to compare.",
        min_length=1, max_length=5
    )

    agent_recommendation_rank: int = Field(..., title="The rank of the product to be considered in the final procurement report. (out of 5, Higher is Better) in the recommendation list ordering from the best to the worst")
    agent_recommendation_notes: List[str] = Field(..., title="A set of notes why would you recommend or not recommend this product to the company, compared to other products.")


class ScrapeGraphWebCrawlTool(BaseTool):
    name: str = "web_scraping_tool"
    description: str = (
        "An AI tool that scrapes a single ecommerce product page and extracts the requested product details. "
        "Pass the product page url and the list of fields to extract.\n"
        "Example:\n"
        "web_scraping_tool(\n"
        "    page_url='https://www.noon.com/egypt-en/15-bar-fully-automatic-espresso-machine-1-8-l-1500',\n"
        "    required_fields=['product_title', 'product_current_price', 'product_original_price', 'product_specs']\n"
        ")"
    )

    _client: ScrapeGraphAI = PrivateAttr()

    def model_post_init(self, __context: Any) -> None:
        super().model_post_init(__context)
        self._client = ScrapeGraphAI(
            api_key=get_settings().SCRAPEGRAPHAI_API_KEY.get_secret_value()
        )

    def _run(self, page_url: str, required_fields: List[str]) -> Dict:
        details = self._client.extract(
            f"Extract {json.dumps(required_fields, ensure_ascii=True)} from the web page",
            url=page_url,
            schema=SingleExtractedProduct.model_json_schema(),
        )
        return {
            "page_url": page_url,
            "required_fields": required_fields,
            "details": details
        }
