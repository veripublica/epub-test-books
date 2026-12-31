# A navigation image with empty `alt`, inside a `span`

- Book: `label-nested-img-no-alt.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/label-nested-img-no-alt/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1205](https://github.com/veripublica/epub-test-books/issues/1205)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A link in the toc nav holds only a span, and the span holds only an image with alt="". The link has no title. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Nothing in the link gives a label: there is no text, the alt is empty, and the link has no title. This is the near miss of label-nested-img-alt and label-link-title.

## Question

A link in the `toc` nav holds only a `span`, and the `span` holds only an image with `alt=""`. The link has no `title`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> The child a or span element MUST provide a non-zero-length text label after concatenation of all child content and application of whitespace normalization rules.

> When determining compliance with this requirement, the concatenated label MUST include text content contained in title or alt attributes for non-textual descendant elements.

> If an a or span element contains instances of HTML embedded content [html] that do not provide intrinsic text alternatives, the element MUST also contain a title attribute with an alternate text rendering of the link label.

## Expected result

Invalid. Nothing in the link gives a label: there is no text, the `alt` is empty, and the link has no `title`. This is the near miss of `label-nested-img-alt` and `label-link-title`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-nested-img-no-alt.epub -u --advisory` | ERROR RSC-005 (2 times); INVALID | `label-nested-img-no-alt.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-nested-img-no-alt.epub -u` | ERROR RSC-005 (2 times); INVALID | `label-nested-img-no-alt.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added, and the content document's link in `OEBPS/nav.xhtml` holds `<span><img src="image.jpg" alt=""/></span>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
