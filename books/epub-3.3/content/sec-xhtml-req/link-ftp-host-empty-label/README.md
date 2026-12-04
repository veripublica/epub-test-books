# An `ftp` link whose host has two dots in a row

- Book: `link-ftp-host-empty-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-ftp-host-empty-label/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#918](https://github.com/veripublica/epub-test-books/issues/918)
- Other clauses: URL Standard `host-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="ftp://example..org/a.txt". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. ftp is a special scheme, so its host follows the same rules as the host of an http URL. A label has at least one character, and between the two dots there is none.

## Question

In `content.xhtml`, a link has `href="ftp://example..org/a.txt"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-04):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`url-writing`](https://url.spec.whatwg.org/#url-writing) (4.3. URL writing; checked 2026-12-04):

> a URL-scheme string that is an ASCII case-insensitive match for a special scheme and not an ASCII case-insensitive match for "file", followed by U+003A (:) and a scheme-relative-special-URL string

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-04):

> Let domain be the result of running domain parser with input and true.

> If domain is failure, then return false.

URL Standard, [`idna`](https://url.spec.whatwg.org/#idna) (3.3. IDNA; checked 2026-12-04):

> VerifyDnsLength set to beStrict

UTS #46, [`ToASCII`](https://www.unicode.org/reports/tr46/#ToASCII) (4.2 ToASCII; Unicode 18.0.0):

> Convert each label with non-ASCII characters into Punycode [RFC3492], and prefix by “xn--”.

> The length of each label is from 1 to 63.

## Expected result

Invalid. `ftp` is a special scheme, so its host follows the same rules as the host of an `http` URL. A label has at least one character, and between the two dots there is none.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i link-ftp-host-empty-label.epub -u --advisory` | ERROR RSC-020; INVALID | `link-ftp-host-empty-label.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-ftp-host-empty-label.epub -u` | ERROR RSC-020; INVALID | `link-ftp-host-empty-label.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="ftp://example..org/a.txt">An example</a></p>`.

## History

- 2026-12-04: First version.
