# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-13

### Breaking

- The `courses` package is now `edu_spiders`. Update `ITEM_PIPELINES` entries
  and imports (`edu_spiders.pipelines.ElasticsearchPipeline`).
- The spiders obey `robots.txt` and send an `edu-spiders` user agent instead
  of posing as a browser. Use `-s ROBOTSTXT_OBEY=False` or `-s USER_AGENT=...`
  for the old behavior.
- `emerson.edu` items have a plain-text `description` and string `id` and
  `category` (they were raw HTML and one-element lists).
- Python 3.12 or later is required.

### Added

- Published to PyPI as `edu-spiders`, with an `edu-spiders` command that runs
  Scrapy with the project settings from any directory.
- Docker image `rangertaha/edu-spiders` for linux/amd64 and linux/arm64.
- `ELASTICSEARCH_URL` and `ELASTICSEARCH_INDEX` settings, also read from the
  environment.
- Offline test suite against saved HTML pages, with an 80% coverage floor.
- Sphinx docs on GitHub Pages, CI on Python 3.12-3.14, CodeQL, Dependabot and
  pip-audit.

### Fixed

- `bhcc.mass.edu` and `extension.harvard.edu` kept only the first character
  of the credits, so "12 Credits" came out as "1".
- `suffolk.edu` never read the first field of a course, and crashed on credit
  ranges like "1-4". Its `credits` is now a string, like the other spiders.
- `bhcc.mass.edu` and `extension.harvard.edu` raised `TypeError` when a course
  had no credits; `umb.edu` raised `AttributeError` when the breadcrumb was
  missing.
- The Elasticsearch pipeline used the `spider` argument that Scrapy 2.20
  deprecates, and never closed its client.

### Changed

- Scrapy 2.20 and elasticsearch 9.6 are the minimum versions.
- Built with hatchling; `uv.lock` replaces `requirements.txt`.

### Removed

- The obsolete `AJAXCRAWL_ENABLED` setting.

## [0.1.0] - 2026-06-06

First versioned state of the project. `pyproject.toml` was introduced with
version 0.1.0 in this release; everything before it was unversioned
development (2016-08-19 through 2016-10-21), which is folded in below.

### Added

- Scrapy project skeleton: `scrapy.cfg`, `courses` package with `settings.py`,
  `items.py` (the `Course` item: site, institute, id, title, description,
  credits, category, timestamp), and `pipelines.py` (2016-08-19).
- `bu.edu` spider for the Boston University academics catalog and
  `bhcc.mass.edu` spider for the Bunker Hill Community College course catalog
  (2016-08-19).
- `ElasticsearchPipeline` that indexes scraped courses into a local
  Elasticsearch `edu` index with an MD5 document id derived from the course
  id and title (2016-08-19).
- `suffolk.edu` spider for the Suffolk University course listings (2016-09-05).
- `umb.edu` spider for the University of Massachusetts Boston course catalog
  and `extension.harvard.edu` spider for the Harvard Extension School catalog
  (2016-09-18).
- `emerson.edu` spider for the Emerson College course descriptions page
  (2016-10-17).
- Sample CSV crawl output in `data/` and MIT license.
- `pyproject.toml` with project metadata, dependency floors
  (`Scrapy>=2.16,<3`, `elasticsearch>=9,<10`, `requires-python >= 3.10`), and
  Ruff lint/format configuration (2026-06-06).

### Changed

- Modernized the codebase for current Python and Scrapy (2026-06-06): removed
  Python 2 idioms (`object` base classes, coding cookies), switched selector
  calls to the `.get()`/`.getall()` API, and reorganized imports.
- Updated the Elasticsearch pipeline to the modern client API (2026-06-06):
  explicit `http://localhost:9200` endpoint, `document=` instead of the
  removed `doc_type`/`body` arguments, and a guarded `get_id()` that returns
  `None` when the course id or title is missing.
- Cleaned up `settings.py` and made the Elasticsearch pipeline opt-in
  (commented out in `ITEM_PIPELINES`) (2026-06-06).

[Unreleased]: https://github.com/rangertaha/edu-spiders/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/rangertaha/edu-spiders/compare/c6949c8...v0.2.0
[0.1.0]: https://github.com/rangertaha/edu-spiders/commits/c6949c8
