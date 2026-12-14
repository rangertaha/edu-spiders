# edu-spiders

[![CI](https://github.com/rangertaha/edu-spiders/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/edu-spiders/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/edu-spiders/coverage.json)](https://github.com/rangertaha/edu-spiders/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/edu-spiders)](https://pypi.org/project/edu-spiders/)
[![Python](https://img.shields.io/pypi/pyversions/edu-spiders)](https://pypi.org/project/edu-spiders/)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/edu-spiders/)
[![Docker](https://img.shields.io/docker/v/rangertaha/edu-spiders?label=docker&sort=semver)](https://hub.docker.com/r/rangertaha/edu-spiders)
[![License](https://img.shields.io/github/license/rangertaha/edu-spiders)](LICENSE)

Scrapy spiders for crawling the course catalogs of Boston-area schools.

Each spider collects the course id, title, description, credits and category
from a school's catalog and writes them to a CSV or JSON feed, or indexes them
into Elasticsearch.

* Bunker Hill Community College (`bhcc.mass.edu`)
* Boston University (`bu.edu`)
* Emerson College (`emerson.edu`)
* Harvard Extension School (`extension.harvard.edu`)
* Suffolk University (`suffolk.edu`)
* UMass Boston (`umb.edu`)

The spiders were written against the 2016 catalog pages, and some of these
sites have been redesigned since. Check the `item_scraped_count` stat at the
end of a crawl.

## Installation

```bash
pip install edu-spiders
```

Or with Docker:

```bash
docker pull rangertaha/edu-spiders
```

## Usage

List the spiders:

```bash
edu-spiders list
```

Run a spider and write the courses to a CSV file. The file extension picks the
format (`.csv`, `.json`, `.jsonl`):

```bash
edu-spiders crawl bu.edu -O bu.edu.csv
```

`edu-spiders` is the `scrapy` command with the project settings loaded, so any
Scrapy option works. For example, stop after 50 courses:

```bash
edu-spiders crawl bu.edu -O bu.edu.csv -s CLOSESPIDER_ITEMCOUNT=50
```

With Docker, mount a directory on `/data` for the output:

```bash
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/data" rangertaha/edu-spiders crawl bu.edu -O bu.edu.csv
```

## Configuration

The settings are in [`edu_spiders/settings.py`](edu_spiders/settings.py). The
spiders obey `robots.txt` and use AutoThrottle. Change any setting for a run
with `-s NAME=value`.

To index the courses into Elasticsearch, turn on the pipeline:

```bash
export ELASTICSEARCH_URL=http://localhost:9200
edu-spiders crawl bu.edu -s ITEM_PIPELINES='{"edu_spiders.pipelines.ElasticsearchPipeline": 300}'
```

Courses go into the `edu` index (`ELASTICSEARCH_INDEX`). See the
[docs](https://rangertaha.github.io/edu-spiders/configuration.html) for more.

## Development

```bash
git clone https://github.com/rangertaha/edu-spiders.git
cd edu-spiders
uv sync --group dev --extra docs
uv run pytest --cov
```

The tests run offline against saved pages in `tests/fixtures/`. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the full set of checks.

## TODO

* Update the spiders for the redesigned catalog sites
* Add more schools
