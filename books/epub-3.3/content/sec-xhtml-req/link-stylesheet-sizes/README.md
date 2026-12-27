# A stylesheet `link` with `sizes`

- Book: `link-stylesheet-sizes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-stylesheet-sizes/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1002
- Issue: [#1002](https://github.com/veripublica/epub-test-books/issues/1002)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The head of content.xhtml holds \<link rel="stylesheet" href="style.css" sizes="8x8"/>. style.css (text/css in the manifest) holds p { margin: 0; }. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. sizes="8x8" is a well-formed value, but stylesheet is neither icon nor apple-touch-icon. The library has the two valid sides of this sentence, link-shortcut-icon and link-apple-touch-icon, and no book where sizes is on another kind of link.

## Question

The `head` of `content.xhtml` holds `<link rel="stylesheet" href="style.css" sizes="8x8"/>`. `style.css` (`text/css` in the manifest) holds `p { margin: 0; }`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-link-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-link-element) (4.2.4 The link element; checked 2026-12-19):

> The attribute must only be specified on link elements that have a rel attribute that specifies the icon keyword or the apple-touch-icon keyword.

## Expected result

Invalid. `sizes="8x8"` is a well-formed value, but `stylesheet` is neither `icon` nor `apple-touch-icon`. The library has the two valid sides of this sentence, `link-shortcut-icon` and `link-apple-touch-icon`, and no book where `sizes` is on another kind of link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-stylesheet-sizes.epub -u --advisory` | ERROR RSC-005; INVALID | `link-stylesheet-sizes.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-stylesheet-sizes.epub -u` | ERROR RSC-005; INVALID | `link-stylesheet-sizes.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/style.css` (`text/css`) is added with `p { margin: 0; }`, and the `head` of `content.xhtml` links to it with `<link rel="stylesheet" href="style.css" sizes="8x8"/>`.

## History

- 2026-12-19: First version.
