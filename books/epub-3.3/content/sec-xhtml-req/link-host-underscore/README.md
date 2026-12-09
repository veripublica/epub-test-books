# A link whose host has an underscore

- Book: `link-host-underscore.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-host-underscore/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: intended; epubcheck: intended
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#912](https://github.com/veripublica/epub-test-books/issues/912)
- Other clauses: URL Standard `host-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://a_b.example.com/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A host that authors write is checked with the strict form of the rules, which sets UseSTD3ASCIIRules. The only ASCII characters it allows in a label are letters, digits and the hyphen. A browser still opens such a link, because the URL parser is more lenient than the rules for authors.

## Question

In `content.xhtml`, a link has `href="http://a_b.example.com/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-04):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-04):

> Let domain be the result of running domain parser with input and true.

> If domain is failure, then return false.

URL Standard, [`idna`](https://url.spec.whatwg.org/#idna) (3.3. IDNA; checked 2026-12-04):

> UseSTD3ASCIIRules set to beStrict

UTS #46, [`Validity_Criteria`](https://www.unicode.org/reports/tr46/#Validity_Criteria) (4.1 Validity Criteria; Unicode 18.0.0):

> In addition, if UseSTD3ASCIIRules=true and the code point is an ASCII code point (U+0000..U+007F), then it must be a lowercase letter (a-z), a digit (0-9), or a hyphen-minus (U+002D).

## Expected result

Invalid. A host that authors write is checked with the strict form of the rules, which sets UseSTD3ASCIIRules. The only ASCII characters it allows in a label are letters, digits and the hyphen. A browser still opens such a link, because the URL parser is more lenient than the rules for authors.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i link-host-underscore.epub -u --advisory` | no findings; VALID | `link-host-underscore.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-host-underscore.epub -u` | no findings; VALID | `link-host-underscore.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both accept the underscore, and both do so on purpose.

- **epubveri: intended.** It follows epubcheck here, because the URL Standard's own issue on this definition is open: [whatwg/url#245](https://github.com/whatwg/url/issues/245).
- **epubcheck: intended.** It allows underscores since 4.2.3, because browsers open such a link and the author cannot change the address: [w3c/epubcheck#1079](https://github.com/w3c/epubcheck/issues/1079).

The expected result follows the text as it stands. In whatwg/url#245 the editor says that the definition should account for characters that work in practice, such as `_`. If the URL Standard changes, this set changes.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://a_b.example.com/a.html">An example</a></p>`.

## History

- 2026-12-04: First version.
