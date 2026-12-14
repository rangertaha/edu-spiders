# Usage

## Installation

```bash
pip install edu-spiders
```

This installs the `edu-spiders` command. It's the `scrapy` command with the
project settings already loaded, so it works from any directory.

To work from a checkout instead, use [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/rangertaha/edu-spiders.git
cd edu-spiders
uv sync
```

Inside the checkout, `uv run scrapy ...` and `uv run edu-spiders ...` do the
same thing.

## Listing spiders

```console
$ edu-spiders list
bhcc.mass.edu
bu.edu
emerson.edu
extension.harvard.edu
suffolk.edu
umb.edu
```

## Crawling

Run a spider and write its items to a feed. `-O` overwrites the file and the
extension picks the format (`.csv`, `.json`, `.jsonl`):

```bash
edu-spiders crawl bu.edu -O bu.edu.csv
```

Each row has the fields of the {py:class}`~edu_spiders.items.Course` item:
`site`, `institute`, `id`, `title`, `description`, `credits`, `category` and
`timestamp` (set only by the Elasticsearch pipeline).

Stop a crawl early with Scrapy's close-spider settings, for example after 50
items:

```bash
edu-spiders crawl bu.edu -O bu.edu.csv -s CLOSESPIDER_ITEMCOUNT=50
```

## Docker

The image runs the `edu-spiders` command, with `/data` as the working
directory:

```bash
docker run --rm rangertaha/edu-spiders list
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/data" rangertaha/edu-spiders crawl bu.edu -O bu.edu.csv
```
