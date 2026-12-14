import hashlib
from datetime import datetime

from elasticsearch import Elasticsearch


class ElasticsearchPipeline:
    """Index every scraped course into Elasticsearch.

    The node and index come from the ``ELASTICSEARCH_URL`` and
    ``ELASTICSEARCH_INDEX`` settings.
    """

    def __init__(self, url="http://localhost:9200", index="edu"):
        self.index = index
        self.es = Elasticsearch(url)

    @classmethod
    def from_crawler(cls, crawler):
        settings = crawler.settings
        return cls(
            url=settings.get("ELASTICSEARCH_URL", "http://localhost:9200"),
            index=settings.get("ELASTICSEARCH_INDEX", "edu"),
        )

    def get_id(self, item):
        title = item.get("title")
        course_id = item.get("id")
        if course_id and title:
            return hashlib.md5(f"{course_id}{title}".encode()).hexdigest()
        return None

    def process_item(self, item):
        item["timestamp"] = datetime.now()
        self.es.index(index=self.index, id=self.get_id(item), document=dict(item))
        return item

    def close_spider(self):
        self.es.close()
