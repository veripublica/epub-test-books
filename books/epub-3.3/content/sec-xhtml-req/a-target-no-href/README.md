# An `a` with `target` and no `href`

- Book: `a-target-no-href.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/a-target-no-href/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#837](https://github.com/veripublica/epub-test-books/issues/837)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a has target="_blank" and no href. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. target needs an href.

## Question

In `content.xhtml`, an `a` has `target="_blank"` and no `href`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-a-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element) (4.5.1 The a element; checked 2026-12-03):

> The target, download, ping, rel, hreflang, type, and referrerpolicy attributes must be omitted if the href attribute is not present.

## Expected result

Invalid. `target` needs an `href`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i a-target-no-href.epub -u --advisory` | ERROR RSC-005; INVALID | `a-target-no-href.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck a-target-no-href.epub -u` | ERROR RSC-005; INVALID | `a-target-no-href.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a target="_blank">About this book</a></p>`.

## History

- 2026-12-03: First version.
