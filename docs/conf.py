from importlib.metadata import version as _version

project = "edu-spiders"
author = "Rangertaha"
copyright = "2016, Rangertaha"
release = _version("edu-spiders")
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
exclude_patterns = ["_build"]
myst_heading_anchors = 3

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "scrapy": ("https://docs.scrapy.org/en/latest", None),
}

autodoc_member_order = "bysource"

html_theme = "furo"
html_title = f"edu-spiders {release}"
