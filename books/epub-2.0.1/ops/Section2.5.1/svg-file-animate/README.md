# SVG animation in an SVG file shown by an `img`

- Book: `svg-file-animate.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.5.1/svg-file-animate/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1030
- Issue: [#1030](https://github.com/veripublica/epub-test-books/issues/1030)
- Other clauses: OPS 2.0.1 `Section2.5.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/image.svg (image/svg+xml in the manifest) is a gray square whose rect holds \<animate attributeName="x" from="0" to="10" dur="1s"/>, the element of svg-inline-animate. content.xhtml shows it with \<img src="image.svg" alt="A gray square."/>, as in svg-text-not-nfc, with an ASCII title. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. animate is an SVG animation element, and the sentence is about SVG in OPS, not only SVG inside an XHTML document; Section 2.5.2 covers an SVG file shown by an XHTML img. Section2.5.1 has only the two inline books, so a checker that applies the rule only to inline SVG passes both of them and accepts this one. Without the animate, the book is a valid stand-alone SVG image; no EPUB 2 set has one yet.

## Question

`OEBPS/image.svg` (`image/svg+xml` in the manifest) is a gray square whose `rect` holds `<animate attributeName="x" from="0" to="10" dur="1s"/>`, the element of `svg-inline-animate`. `content.xhtml` shows it with `<img src="image.svg" alt="A gray square."/>`, as in `svg-text-not-nfc`, with an ASCII `title`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.5.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.1):

> The only exception is that since OPS is not targeting interactive content. SVG animation and scripting features are not supported and must not be used by publication authors; a Reading System should not render such content.

OPS 2.0.1, [`Section2.5.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.2) (SVG’s Use as a Standalone Image File):

> SVG content can be used in OPS in any place where other image types can be used. This includes:

> References from XHTML img and object elements

## Expected result

Invalid. `animate` is an SVG animation element, and the sentence is about SVG in OPS, not only SVG inside an XHTML document; Section 2.5.2 covers an SVG file shown by an XHTML `img`. `Section2.5.1` has only the two inline books, so a checker that applies the rule only to inline SVG passes both of them and accepts this one. Without the `animate`, the book is a valid stand-alone SVG image; no EPUB 2 set has one yet.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i svg-file-animate.epub -u --advisory` | ERROR RSC-005; INVALID | `svg-file-animate.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-file-animate.epub -u` | no findings; VALID | `svg-file-animate.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/image.svg` (`image/svg+xml` in the manifest) is a 40 by 40 gray square with the `title` "A gray square", whose `rect` holds `<animate attributeName="x" from="0" to="10" dur="1s"/>`, the element of `svg-inline-animate`. `content.xhtml` shows it with `<img src="image.svg" alt="A gray square."/>`.

## History

- 2026-12-19: First version.
