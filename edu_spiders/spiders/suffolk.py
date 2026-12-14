from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule

from edu_spiders.items import Course


class EduSpider(CrawlSpider):
    name = "suffolk.edu"
    allowed_domains = ["suffolk.edu"]
    start_urls = ["http://www.suffolk.edu/college/departments.php"]

    rules = (
        Rule(
            LinkExtractor(
                allow=(r".*/college/departments/[0-9][0-9][0-9][0-9][0-9]\.php",),
            ),
            callback="parse_item",
        ),
        Rule(
            LinkExtractor(
                allow=(".*/college/departments/.*",),
            )
        ),
    )

    @staticmethod
    def parse_credits(text):
        return text.strip() if text else None

    def parse_item(self, response):
        container = response.xpath('//ul[@id="a_course_0"]/li')
        for li in container:
            item = Course()
            item["institute"] = "Suffolk University"
            item["site"] = "www.suffolk.edu"

            item["title"] = li.xpath("h2/text()").get()
            item["id"] = li.xpath("h2/text()").re_first(r"^([A-Z]+-[0-9]+).*")

            fields = li.xpath('div[@class="item"]/*')
            for h, p in zip(fields[::2], fields[1::2], strict=False):
                header = h.xpath("text()").get() or ""
                para = p.xpath("text()").get()
                if "Credits" in header:
                    item["credits"] = self.parse_credits(para)
                elif "Description" in header:
                    item["description"] = para
                elif "Type" in header:
                    item["category"] = para
            yield item
