# An EPUB 2 stylesheet with `display: oeb-page-head` (valid)

- Book: `css-display-oeb-page-head.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section3.3/css-display-oeb-page-head/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, before its release of the EPUB 2 CSS2 grammar findings (note of 2026-12-09)
- Issue: [#951](https://github.com/veripublica/epub-test-books/issues/951)
- Other clauses: OPS 2.0.1 `Section1.3.5`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds div.head { display: oeb-page-head; }, and content.xhtml has a div of that class. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. oeb-page-head is not a CSS2 value of display, but OPS adds it, and the values OPS adds are part of its CSS 2.0 subset. A validator that holds EPUB 2 style sheets to CSS2's grammar and definitions must still accept what OPS itself defines.

## Question

`style.css` holds `div.head { display: oeb-page-head; }`, and `content.xhtml` has a `div` of that class. Does a validator accept the book?

## Clause

OPS 2.0.1, [`Section3.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.3):

> Properties that are unique to this specification have been underlined.

OPS 2.0.1, [`Section3.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.3) (note 6 of the table):

> The content of an element assigned display: oeb-page-head should be presented only as a header, and the content of an element assigned display: oeb-page-foot should be presented only as a footer.

OPS 2.0.1, [`Section1.3.5`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.5):

> A few additional properties and values have been added to support page layout, headers, and footers. These, taken together, constitute the OPS CSS 2.0 required subset.

## Expected result

Valid. `oeb-page-head` is not a CSS2 value of `display`, but OPS adds it, and the values OPS adds are part of its CSS 2.0 subset. A validator that holds EPUB 2 style sheets to CSS2's grammar and definitions must still accept what OPS itself defines.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i css-display-oeb-page-head.epub -u --advisory` | no findings; VALID | `css-display-oeb-page-head.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-display-oeb-page-head.epub -u` | no findings; VALID | `css-display-oeb-page-head.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `div.head { display: oeb-page-head; }`, and `content.xhtml` begins with `<div class="head">Header</div>`.

## History

- 2026-12-09: First version.
