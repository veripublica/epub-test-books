# An `iframe` whose `allow` has two features (valid)

- Book: `iframe-allow-semicolon.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-allow-semicolon/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#862](https://github.com/veripublica/epub-test-books/issues/862)
- Other clauses: Permissions Policy `ascii-serialization`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has allow="camera; microphone 'self'". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A semicolon separates the entries, and each is a feature, the second with an allowlist. This is the valid twin of iframe-allow-comma.

## Question

In `content.xhtml`, an `iframe` has `allow="camera; microphone 'self'"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-03):

> Its value must be a serialized permissions policy.

Permissions Policy, [`ascii-serialization`](https://www.w3.org/TR/permissions-policy/#ascii-serialization) (5.1. HTML attribute serialization):

> A serialized permissions policy is a string made of entries separated by U+003B (;). After stripping leading and trailing ASCII whitespace, each entry must be one of:

## Expected result

Valid. A semicolon separates the entries, and each is a feature, the second with an allowlist. This is the valid twin of `iframe-allow-comma`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i iframe-allow-semicolon.epub -u --advisory` | no findings; VALID | `iframe-allow-semicolon.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-allow-semicolon.epub -u` | no findings; VALID | `iframe-allow-semicolon.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><iframe src="about.xhtml" title="About this book" width="200" height="200" allow="camera; microphone 'self'"></iframe></p>`.

## History

- 2026-12-03: First version.
