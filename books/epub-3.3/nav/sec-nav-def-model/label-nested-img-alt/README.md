# A navigation image with `alt`, inside a `span` (valid)

- Book: `label-nested-img-alt.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/label-nested-img-alt/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1204](https://github.com/veripublica/epub-test-books/issues/1204)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A link in the toc nav holds only a span, and the span holds only an image with alt="Content". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause counts the alt of descendant elements, not only of children, so the label is "Content". label-img-alt has the same image as a child of the link.

## Question

A link in the `toc` nav holds only a `span`, and the `span` holds only an image with `alt="Content"`. Does a validator accept the label?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> The child a or span element MUST provide a non-zero-length text label after concatenation of all child content and application of whitespace normalization rules.

> When determining compliance with this requirement, the concatenated label MUST include text content contained in title or alt attributes for non-textual descendant elements.

## Expected result

Valid. The clause counts the `alt` of descendant elements, not only of children, so the label is "Content". `label-img-alt` has the same image as a child of the link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-nested-img-alt.epub -u --advisory` | ERROR RSC-005; INVALID | `label-nested-img-alt.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-nested-img-alt.epub -u` | ERROR RSC-005; INVALID | `label-nested-img-alt.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added, and the content document's link in `OEBPS/nav.xhtml` holds `<span><img src="image.jpg" alt="Content"/></span>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
