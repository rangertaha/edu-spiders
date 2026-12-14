# Contributing

Bug reports and pull requests are welcome.

## Development

You need Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/rangertaha/edu-spiders.git
cd edu-spiders
uv sync --group dev --extra docs
```

The tests run offline against saved HTML in `tests/fixtures/`. When a school
changes its catalog pages, save a trimmed copy of the new page there and
update the spider's XPath.

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest --cov --cov-fail-under=80
uv run sphinx-build -W -b html docs docs/_build/html
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
