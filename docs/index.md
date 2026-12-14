# edu-spiders

Scrapy spiders that crawl the course catalogs of Boston-area schools. Each
spider collects the course id, title, description, credits and category, and
writes them to a CSV or JSON feed or indexes them into Elasticsearch.

```bash
pip install edu-spiders
edu-spiders list
```

```{toctree}
:maxdepth: 2

usage
spiders
configuration
api
changelog
```
