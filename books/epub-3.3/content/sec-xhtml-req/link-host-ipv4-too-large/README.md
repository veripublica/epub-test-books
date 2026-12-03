# A link whose host is an IPv4 address with a number above 255

- Book: `link-host-ipv4-too-large.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-host-ipv4-too-large/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#915](https://github.com/veripublica/epub-test-books/issues/915)
- Other clauses: URL Standard `host-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://1.2.3.999/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The last part of the host is a number, so the host is not a domain. It is not an IPv4 address either, because 999 is above 255.

## Question

In `content.xhtml`, a link has `href="http://1.2.3.999/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-04):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-04):

> If running the ends in a number checker on domain returns true, then return false.

> A valid IPv4-address string must be four shortest possible strings of ASCII digits, representing a decimal number in the range 0 to 255, inclusive, separated from each other by U+002E (.).

## Expected result

Invalid. The last part of the host is a number, so the host is not a domain. It is not an IPv4 address either, because 999 is above 255.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.1 | `epubveri -i link-host-ipv4-too-large.epub -u --advisory` | no findings; VALID | `link-host-ipv4-too-large.epubveri-0.54.1.txt` |
| epubcheck 5.4.0 | `epubcheck link-host-ipv4-too-large.epub -u` | no findings; VALID | `link-host-ipv4-too-large.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. epubveri: it reports nothing. epubcheck: it reports nothing.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://1.2.3.999/a.html">An example</a></p>`.

## History

- 2026-12-04: First version.
