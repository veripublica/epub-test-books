# An `iframe` whose `allow` separates features with a comma

- Book: `iframe-allow-comma.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-allow-comma/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#861](https://github.com/veripublica/epub-test-books/issues/861)
- Other clauses: Permissions Policy `ascii-serialization`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has allow="camera, microphone". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Entries are separated by semicolons. With a comma this is one entry, and it begins with camera,, which is not a feature.

## Question

In `content.xhtml`, an `iframe` has `allow="camera, microphone"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-03):

> Its value must be a serialized permissions policy.

Permissions Policy, [`ascii-serialization`](https://www.w3.org/TR/permissions-policy/#ascii-serialization) (5.1. HTML attribute serialization):

> A serialized permissions policy is a string made of entries separated by U+003B (;). After stripping leading and trailing ASCII whitespace, each entry must be one of:

## Expected result

Invalid. Entries are separated by semicolons. With a comma this is one entry, and it begins with `camera,`, which is not a feature.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i iframe-allow-comma.epub -u --advisory` | ERROR RSC-005; INVALID | `iframe-allow-comma.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-allow-comma.epub -u` | no findings; VALID | `iframe-allow-comma.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><iframe src="about.xhtml" title="About this book" width="200" height="200" allow="camera, microphone"></iframe></p>`.

## History

- 2026-12-03: First version.
