# A `base` with `target` and no `href` (valid)

- Book: `base-target-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/base-target-only/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1240](https://github.com/veripublica/epub-test-books/issues/1240)
- Other clauses: HTML Living Standard `the-base-element`, EPUB 3.3 `sec-xhtml-deviations-discouraged`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The head of content.xhtml has <base target="_self"/>, with no href. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML asks for one of the two attributes, and target is there. EPUB 3.3 discourages the element in a section that is not normative, so a usage note would fit, as in discouraged-base.

## Question

The `head` of `content.xhtml` has `<base target="_self"/>`, with no `href`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-base-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-base-element) (checked 2027-01-01):

> A base element must have either an href attribute, a target attribute, or both.

EPUB 3.3, [`sec-xhtml-deviations-discouraged`](https://www.w3.org/TR/epub-33/#sec-xhtml-deviations-discouraged):

> EPUB creators should not use the base element.

## Expected result

Valid. HTML asks for one of the two attributes, and `target` is there. EPUB 3.3 discourages the element in a section that is not normative, so a usage note would fit, as in `discouraged-base`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i base-target-only.epub -u --advisory` | ERROR RSC-005, USAGE HTM_055; INVALID | `base-target-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck base-target-only.epub -u` | USAGE HTM_055; VALID | `base-target-only.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

USAGE HTM_055 says that the element is discouraged. It does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, `<base target="_self"/>` is added to `head`.

## History

- 2027-01-01: First version.
