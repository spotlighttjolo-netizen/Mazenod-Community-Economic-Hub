BOT_NAME = "economic_scraper"
SPIDER_MODULES = ["economic_scraper.spiders"]
NEWSPIDER_MODULE = "economic_scraper.spiders"
ROBOTSTXT_OBEY = True
DOWNLOAD_DELAY = 2
CONCURRENT_REQUESTS_PER_DOMAIN = 2
ITEM_PIPELINES = {"economic_scraper.pipelines.ValidateOpportunityPipeline": 300}
USER_AGENT = "MCEHCommunityResearchBot/1.0 (+contact project administrator)"
