import scrapy
class PublicOpportunityItem(scrapy.Item):
    title = scrapy.Field()
    description = scrapy.Field()
    source_url = scrapy.Field()
    source_name = scrapy.Field()
    published_date = scrapy.Field()
