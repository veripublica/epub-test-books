# An `iframe` whose `allow` names the same feature twice, `camera; camera`

- Book: `iframe-allow-duplicate.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-allow-duplicate/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1005
- Issue: [#1005](https://github.com/veripublica/epub-test-books/issues/1005)
- Other clauses: Permissions Policy `ascii-serialization`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has allow="camera; camera". It is iframe-allow-semicolon with the second entry changed. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Each entry on its own is a feature token, but camera appears in two entries. The library quotes the same section for iframe-allow-comma and iframe-allow-semicolon; neither has a repeated token.

## Question

In `content.xhtml`, an `iframe` has `allow="camera; camera"`. It is `iframe-allow-semicolon` with the second entry changed. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-19):

> Its value must be a serialized permissions policy.

Permissions Policy, [`ascii-serialization`](https://www.w3.org/TR/permissions-policy/#ascii-serialization) (5.1. HTML attribute serialization; Working Draft, 26 October 2026):

> The same token must not appear in more than one entry.

## Expected result

Invalid. Each entry on its own is a feature token, but `camera` appears in two entries. The library quotes the same section for `iframe-allow-comma` and `iframe-allow-semicolon`; neither has a repeated token.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i iframe-allow-duplicate.epub -u --advisory` | ERROR RSC-005; INVALID | `iframe-allow-duplicate.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-allow-duplicate.epub -u` | no findings; VALID | `iframe-allow-duplicate.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`iframe-allow-semicolon` with `allow="camera; microphone 'self'"` changed to `allow="camera; camera"`.

## History

- 2026-12-19: First version.
