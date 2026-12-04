import scrapy
from economic_scraper.items import PublicOpportunityItem

class ExamplePublicSourceSpider(scrapy.Spider):
    name = "example_public_source"
    # Replace this placeholder only after reviewing the source's terms,
    # robots.txt, permissions and data protection implications.
    allowed_domains = ["example.org"]
    start_urls = ["https://example.org/public-opportunities/"]

    def parse(self, response):
        for row in response.css(".opportunity"):
            item = PublicOpportunityItem()
            item["title"] = row.css("h2::text").get(default="").strip()
            item["description"] = " ".join(row.css("p::text").getall()).strip()
            item["source_url"] = response.urljoin(row.css("a::attr(href)").get())
            item["source_name"] = "Example placeholder source"
            yield item
