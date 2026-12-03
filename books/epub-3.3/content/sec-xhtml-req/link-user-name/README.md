# A link with a user name before the host

- Book: `link-user-name.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-user-name/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#916](https://github.com/veripublica/epub-test-books/issues/916)
- Other clauses: URL Standard `url-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://user@example.org/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. After // comes the host, and the syntax for authors has no place for a user name. user@example.org is not a host, because @ is not allowed in a domain.

## Question

In `content.xhtml`, a link has `href="http://user@example.org/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-04):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`url-writing`](https://url.spec.whatwg.org/#url-writing) (4.3. URL writing; checked 2026-12-04):

> A scheme-relative-special-URL string must be "//", followed by a valid host string, optionally followed by U+003A (:) and a URL-port string, optionally followed by a path-absolute-URL string.

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-04):

> Let domain be the result of running domain parser with input and true.

> If domain is failure, then return false.

URL Standard, [`idna`](https://url.spec.whatwg.org/#idna) (3.3. IDNA; checked 2026-12-04):

> UseSTD3ASCIIRules set to beStrict

UTS #46, [`Validity_Criteria`](https://www.unicode.org/reports/tr46/#Validity_Criteria) (4.1 Validity Criteria; Unicode 18.0.0):

> In addition, if UseSTD3ASCIIRules=true and the code point is an ASCII code point (U+0000..U+007F), then it must be a lowercase letter (a-z), a digit (0-9), or a hyphen-minus (U+002D).

## Expected result

Invalid. After `//` comes the host, and the syntax for authors has no place for a user name. `user@example.org` is not a host, because `@` is not allowed in a domain.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.1 | `epubveri -i link-user-name.epub -u --advisory` | no findings; VALID | `link-user-name.epubveri-0.54.1.txt` |
| epubcheck 5.4.0 | `epubcheck link-user-name.epub -u` | no findings; VALID | `link-user-name.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. epubveri: it reports nothing. epubcheck: it reports nothing.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://user@example.org/a.html">An example</a></p>`.

## History

- 2026-12-04: First version.
