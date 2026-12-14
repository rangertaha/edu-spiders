# Spiders

| Spider | School | Start page |
| ------ | ------ | ---------- |
| `bhcc.mass.edu` | Bunker Hill Community College | `www.bhcc.mass.edu/catalog/courses/` |
| `bu.edu` | Boston University | `www.bu.edu/academics/` |
| `emerson.edu` | Emerson College | `www.emerson.edu/academics/courses/descriptions` |
| `extension.harvard.edu` | Harvard University Extension School | `www.extension.harvard.edu/academics/courses/course-catalog` |
| `suffolk.edu` | Suffolk University | `www.suffolk.edu/college/departments.php` |
| `umb.edu` | University of Massachusetts Boston | `www.umb.edu/academics/course_catalog` |

The spiders were written against the catalog pages as they were in 2016.
Schools redesign these sites, so a spider can stop finding courses without
any error; check the `item_scraped_count` stat at the end of a crawl.

The parsing code is tested offline against saved pages in `tests/fixtures/`.
