# A `base` with neither `href` nor `target`

- Book: `base-no-attributes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/base-no-attributes/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1248](https://github.com/veripublica/epub-test-books/issues/1248)
- Other clauses: HTML Living Standard `the-base-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The head of content.xhtml has a base with no attributes. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. HTML asks for at least one of the two attributes. base-target-only is the near miss.

## Question

The `head` of `content.xhtml` has a `base` with no attributes. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-base-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-base-element) (checked 2027-01-01):

> A base element must have either an href attribute, a target attribute, or both.

## Expected result

Invalid. HTML asks for at least one of the two attributes. `base-target-only` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i base-no-attributes.epub -u --advisory` | USAGE HTM_055; VALID | `base-no-attributes.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck base-no-attributes.epub -u` | USAGE HTM_055, ERROR RSC-005; INVALID | `base-no-attributes.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports no error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.

USAGE HTM_055 says that the element is discouraged. It does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, `<base/>` is added to `head`.

## History

- 2027-01-01: First version.
