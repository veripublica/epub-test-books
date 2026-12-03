# A link whose host begins with a hyphen

- Book: `link-host-hyphen-first.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-host-hyphen-first/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#914](https://github.com/veripublica/epub-test-books/issues/914)
- Other clauses: URL Standard `host-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://-a.example.com/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A host that authors write is checked with the strict form of the rules, which sets CheckHyphens. The label -a begins with a hyphen.

## Question

In `content.xhtml`, a link has `href="http://-a.example.com/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-04):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`host-writing`](https://url.spec.whatwg.org/#host-writing) (3.4. Host writing; checked 2026-12-04):

> Let domain be the result of running domain parser with input and true.

> If domain is failure, then return false.

URL Standard, [`idna`](https://url.spec.whatwg.org/#idna) (3.3. IDNA; checked 2026-12-04):

> CheckHyphens set to beStrict

UTS #46, [`Validity_Criteria`](https://www.unicode.org/reports/tr46/#Validity_Criteria) (4.1 Validity Criteria; Unicode 18.0.0):

> If CheckHyphens, the label must neither begin nor end with a U+002D HYPHEN-MINUS character.

## Expected result

Invalid. A host that authors write is checked with the strict form of the rules, which sets CheckHyphens. The label `-a` begins with a hyphen.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.1 | `epubveri -i link-host-hyphen-first.epub -u --advisory` | no findings; VALID | `link-host-hyphen-first.epubveri-0.54.1.txt` |
| epubcheck 5.4.0 | `epubcheck link-host-hyphen-first.epub -u` | no findings; VALID | `link-host-hyphen-first.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. epubveri: it reports nothing. epubcheck: it reports nothing.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://-a.example.com/a.html">An example</a></p>`.

## History

- 2026-12-04: First version.
