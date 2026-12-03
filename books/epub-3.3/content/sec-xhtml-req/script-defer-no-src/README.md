# A `script` with `defer` and no `src`

- Book: `script-defer-no-src.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/script-defer-no-src/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#815](https://github.com/veripublica/epub-test-books/issues/815)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a script has defer="" and its code inside, with no src. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The table's column for defer has no “Yes” for an inline classic script.

## Question

In `content.xhtml`, a `script` has `defer=""` and its code inside, with no `src`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-script-element`](https://html.spec.whatwg.org/multipage/scripting.html#the-script-element) (4.12.1 The script element; checked 2026-12-03):

> Which other attributes may be specified on a given script element is determined by the following table:

> | Inline classic scripts | Yes | · | · | · | Yes* | Yes* | · | ·† |

## Expected result

Invalid. The table's column for `defer` has no “Yes” for an inline classic script.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i script-defer-no-src.epub -u --advisory` | ERROR RSC-005; INVALID | `script-defer-no-src.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck script-defer-no-src.epub -u` | no findings; VALID | `script-defer-no-src.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<script defer="">let a = 1;</script>`. Its manifest item has the `scripted` property.

## History

- 2026-12-03: First version.
