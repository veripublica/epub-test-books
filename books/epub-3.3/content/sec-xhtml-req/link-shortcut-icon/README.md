# A `link` with `rel="shortcut icon"` and `sizes` (valid)

- Book: `link-shortcut-icon.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-shortcut-icon/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#826](https://github.com/veripublica/epub-test-books/issues/826)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has rel="shortcut icon" and sizes="8x8". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The value is exactly shortcut icon, and it holds the icon keyword, so sizes may be there.

## Question

In `content.xhtml`, a `link` has `rel="shortcut icon"` and `sizes="8x8"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`rel-icon`](https://html.spec.whatwg.org/multipage/links.html#rel-icon) (4.6.8.9 Link type "icon"; checked 2026-12-03):

> For historical reasons, the icon keyword may be preceded by the keyword "shortcut". If the "shortcut" keyword is present, the rel attribute's entire value must be an ASCII case-insensitive match for the string "shortcut icon" (with a single U+0020 SPACE character between the tokens and no other ASCII whitespace).

HTML Living Standard, [`the-link-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-link-element) (4.2.4 The link element; checked 2026-12-03):

> The attribute must only be specified on link elements that have a rel attribute that specifies the icon keyword or the apple-touch-icon keyword.

## Expected result

Valid. The value is exactly `shortcut icon`, and it holds the `icon` keyword, so `sizes` may be there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i link-shortcut-icon.epub -u --advisory` | USAGE OPF-097; VALID | `link-shortcut-icon.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-shortcut-icon.epub -u` | ERROR RSC-005, USAGE OPF-097; INVALID | `link-shortcut-icon.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** No upstream issue.

USAGE OPF-097 from both tools says that no content document refers to the image. They do not count an icon link as a reference. It is a remark and does not change the verdict.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

The `head` of `content.xhtml` holds `<link rel="shortcut icon" sizes="8x8" href="image.jpg"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
