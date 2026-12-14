"""``edu-spiders`` command: the ``scrapy`` CLI bound to this project's settings."""

import os
import sys

from scrapy.cmdline import execute


def main(argv: list[str] | None = None) -> None:
    os.environ.setdefault("SCRAPY_SETTINGS_MODULE", "edu_spiders.settings")
    execute(["edu-spiders", *(sys.argv[1:] if argv is None else argv)])


if __name__ == "__main__":
    main()
