# A font as a data URL in `@font-face`, with the type `font/truetype` (valid)

- Book: `data-url-font-face.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-data-urls/data-url-font-face/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#925](https://github.com/veripublica/epub-test-books/issues/925)
- Other clauses: EPUB 3.3 `sec-exempt-resources`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds an @font-face rule whose src is a data URL of a TrueType font, typed font/truetype. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. font/truetype is not one of the font core media types (font/ttf and application/font-sfnt are), so the data URL holds a foreign resource unless something exempts it. EPUB 3.3 exempts every font resource, and an exempt resource needs no fallback. A data URL is used here from a style sheet, which is none of the places where EPUB 3.3 forbids data URLs.

## Question

`style.css` holds an `@font-face` rule whose `src` is a data URL of a TrueType font, typed `font/truetype`. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-data-urls`](https://www.w3.org/TR/epub-33/#sec-data-urls):

> As this data has its own media type, however, it is still subject to foreign resource restrictions. EPUB creators MUST therefore encode data URLs as core media type resources or provide a fallback using the intrinsic fallback mechanisms of the host format.

EPUB 3.3, [`sec-exempt-resources`](https://www.w3.org/TR/epub-33/#sec-exempt-resources):

> An exempt resource shares properties with both foreign resources and core media type resources. It is most similar to a foreign resource in that it is not guaranteed reading system support, but, like a core media type resource, does not require a fallback.

> All font resources not already covered as font core media types are exempt resources.

## Expected result

Valid. `font/truetype` is not one of the font core media types (`font/ttf` and `application/font-sfnt` are), so the data URL holds a foreign resource unless something exempts it. EPUB 3.3 exempts every font resource, and an exempt resource needs no fallback. A data URL is used here from a style sheet, which is none of the places where EPUB 3.3 forbids data URLs.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i data-url-font-face.epub -u --advisory` | INFO CSS-007, USAGE CSS-028; VALID | `data-url-font-face.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck data-url-font-face.epub -u` | USAGE CSS-028, INFO CSS-007, USAGE CSS-028; VALID | `data-url-font-face.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" type="text/css" href="style.css"/>` in the head of `content.xhtml` and `OEBPS/style.css` (`text/css`) in the manifest. `style.css` holds `@font-face { font-family: "Mini"; src: url(data:font/truetype;charset=utf-8;base64,…); }`, then `p { font-family: "Mini", serif; }`. The data URL holds the two-glyph TrueType font from `scripts/lib/minifont.py`.

## History

- 2026-12-08: First version.
