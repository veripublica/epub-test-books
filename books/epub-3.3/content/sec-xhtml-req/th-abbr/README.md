# A `th` with `abbr` (valid)

- Book: `th-abbr.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/th-abbr/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#823](https://github.com/veripublica/epub-test-books/issues/823)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a th has abbr="Pop.". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines abbr on th. Only abbr on td is obsolete.

## Question

In `content.xhtml`, a `th` has `abbr="Pop."`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-th-element`](https://html.spec.whatwg.org/multipage/tables.html#the-th-element) (4.9.10 The th element; checked 2026-12-03):

> The th element may have an abbr content attribute specified. Its value must be an alternative label for the header cell, to be used when referencing the cell in other contexts (e.g. when describing the header cells that apply to a data cell).

## Expected result

Valid. HTML defines `abbr` on `th`. Only `abbr` on `td` is obsolete.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i th-abbr.epub -u --advisory` | no findings; VALID | `th-abbr.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck th-abbr.epub -u` | ERROR RSC-005; INVALID | `th-abbr.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<table> <tr><th scope="col">City</th><th scope="col" abbr="Pop.">Population</th></tr> <tr><td>Example</td><td>1000</td></tr> </table>`.

## History

- 2026-12-03: First version.
