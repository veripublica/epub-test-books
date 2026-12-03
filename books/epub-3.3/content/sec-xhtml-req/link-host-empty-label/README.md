# A link whose host has two dots in a row

- Book: `link-host-empty-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-host-empty-label/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#905](https://github.com/veripublica/epub-test-books/issues/905)
- Other clauses: URL Standard `host-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://example..org/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A host that authors write is checked with the strict form of the rules, which sets VerifyDnsLength. Unicode's ToASCII then reports an error for an empty label, and between the two dots there is one.

## Question

In `content.xhtml`, a link has `href="http://example..org/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-03):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-03):

> Let domain be the result of running domain parser with input and true.

> If domain is failure, then return false.

URL Standard, [`idna`](https://url.spec.whatwg.org/#idna) (3.3. IDNA; checked 2026-12-03):

> VerifyDnsLength set to beStrict

## Expected result

Invalid. A host that authors write is checked with the strict form of the rules, which sets VerifyDnsLength. Unicode's ToASCII then reports an error for an empty label, and between the two dots there is one.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i link-host-empty-label.epub -u --advisory` | no findings; VALID | `link-host-empty-label.epubveri-0.54.0.txt` |
| epubveri 0.54.1 | `epubveri -i link-host-empty-label.epub -u --advisory` | ERROR RSC-020; INVALID | `link-host-empty-label.epubveri-0.54.1.txt` |
| epubcheck 5.4.0 | `epubcheck link-host-empty-label.epub -u` | ERROR RSC-020; INVALID | `link-host-empty-label.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages. epubveri 0.54.0 reported nothing; 0.54.1 reports the error.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://example..org/a.html">An example</a></p>`.

## History

- 2026-12-03: First version.
