# Scrapy settings for the edu-spiders project.
# https://docs.scrapy.org/en/latest/topics/settings.html
#
# Any of these can be overridden per run with -s NAME=value.

import os

BOT_NAME = "edu_spiders"

SPIDER_MODULES = ["edu_spiders.spiders"]
NEWSPIDER_MODULE = "edu_spiders.spiders"

USER_AGENT = "edu-spiders (+https://github.com/rangertaha/edu-spiders)"
ROBOTSTXT_OBEY = True

DOWNLOAD_DELAY = 0
CONCURRENT_REQUESTS_PER_DOMAIN = 5
COOKIES_ENABLED = False

DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en",
}

# Disabled by default; see the README.
# ITEM_PIPELINES = {
#     "edu_spiders.pipelines.ElasticsearchPipeline": 300,
# }
ELASTICSEARCH_URL = os.environ.get("ELASTICSEARCH_URL", "http://localhost:9200")
ELASTICSEARCH_INDEX = os.environ.get("ELASTICSEARCH_INDEX", "edu")

FEED_EXPORT_ENCODING = "utf-8"

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 5
AUTOTHROTTLE_MAX_DELAY = 60
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
AUTOTHROTTLE_DEBUG = False

HTTPCACHE_ENABLED = False
HTTPCACHE_EXPIRATION_SECS = 0
HTTPCACHE_DIR = "httpcache"
HTTPCACHE_IGNORE_HTTP_CODES: list[int] = []
HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

DEPTH_LIMIT = 4
REACTOR_THREADPOOL_MAXSIZE = 20
RETRY_ENABLED = True
DOWNLOAD_TIMEOUT = 15
REDIRECT_ENABLED = True
