# An EPUB 2 stylesheet with `oeb-column-number: 1` (valid)

- Book: `css-oeb-column-number.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section3.3/css-oeb-column-number/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, before its release of the EPUB 2 CSS2 grammar findings (note of 2026-12-09)
- Issue: [#952](https://github.com/veripublica/epub-test-books/issues/952)
- Other clauses: OPS 2.0.1 `Section1.3.5`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { oeb-column-number: 1; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. CSS2 has no property oeb-column-number, but OPS adds it, and the properties OPS adds are part of its CSS 2.0 subset. Its table gives it the values auto and an integer, and 1 is the one every reading system must support. A validator that holds EPUB 2 style sheets to CSS2's grammar and definitions must still accept what OPS itself defines.

## Question

`style.css` holds `p { oeb-column-number: 1; }`. Does a validator accept the book?

## Clause

OPS 2.0.1, [`Section3.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.3):

> Properties that are unique to this specification have been underlined.

OPS 2.0.1, [`Section3.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.3) (note 13 of the table):

> Specifies a number of columns in which to render content; may be applied to all block level elements.

OPS 2.0.1, [`Section1.3.5`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.5):

> A few additional properties and values have been added to support page layout, headers, and footers. These, taken together, constitute the OPS CSS 2.0 required subset.

## Expected result

Valid. CSS2 has no property `oeb-column-number`, but OPS adds it, and the properties OPS adds are part of its CSS 2.0 subset. Its table gives it the values `auto` and an integer, and 1 is the one every reading system must support. A validator that holds EPUB 2 style sheets to CSS2's grammar and definitions must still accept what OPS itself defines.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i css-oeb-column-number.epub -u --advisory` | no findings; VALID | `css-oeb-column-number.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-oeb-column-number.epub -u` | no findings; VALID | `css-oeb-column-number.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.57.0 gave USAGE ADV-001 here, an `--advisory` finding that called `oeb-column-number` an unrecognized CSS property. 0.58.0 knows the properties and values OPS 2.0.1 adds.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `p { oeb-column-number: 1; }`.

## History

- 2026-12-09: First version.
- 2026-12-09: Re-measured with epubveri 0.58.0, which no longer gives the advisory ADV-001.
