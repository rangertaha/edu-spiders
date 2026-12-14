# Configuration

The settings live in `edu_spiders/settings.py`. Any of them can be changed for
one run with `-s NAME=value`:

```bash
edu-spiders crawl bu.edu -O bu.edu.csv -s DEPTH_LIMIT=2 -s AUTOTHROTTLE_START_DELAY=1
```

The spiders obey `robots.txt`, identify themselves as `edu-spiders` in the
user agent, and use AutoThrottle with a depth limit of 4.

## Elasticsearch

{py:class}`~edu_spiders.pipelines.ElasticsearchPipeline` indexes every course
into Elasticsearch, with an MD5 of the course id and title as the document id
so a re-crawl updates the same documents. It's off by default. Turn it on for
a run:

```bash
edu-spiders crawl bu.edu -s ITEM_PIPELINES='{"edu_spiders.pipelines.ElasticsearchPipeline": 300}'
```

| Setting | Default |
| ------- | ------- |
| `ELASTICSEARCH_URL` | `http://localhost:9200` |
| `ELASTICSEARCH_INDEX` | `edu` |

Both can also be set as environment variables, which is handy with Docker:

```bash
docker run --rm -e ELASTICSEARCH_URL=http://es:9200 rangertaha/edu-spiders \
  crawl bu.edu -s ITEM_PIPELINES='{"edu_spiders.pipelines.ElasticsearchPipeline": 300}'
```
