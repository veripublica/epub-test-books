# A navigation link with a `title` and an image with empty `alt` (valid)

- Book: `label-link-title.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/label-link-title/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1206](https://github.com/veripublica/epub-test-books/issues/1206)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A link in the toc nav has title="Content" and holds only an image with alt="". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. For a link whose image has no text alternative, the clause asks for a title on the link itself, and this link has one. label-img-no-alt is the same book without the title.

## Question

A link in the `toc` nav has `title="Content"` and holds only an image with `alt=""`. Does a validator accept the label?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> The child a or span element MUST provide a non-zero-length text label after concatenation of all child content and application of whitespace normalization rules.

> If an a or span element contains instances of HTML embedded content [html] that do not provide intrinsic text alternatives, the element MUST also contain a title attribute with an alternate text rendering of the link label.

## Expected result

Valid. For a link whose image has no text alternative, the clause asks for a `title` on the link itself, and this link has one. `label-img-no-alt` is the same book without the `title`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-link-title.epub -u --advisory` | ERROR RSC-005; INVALID | `label-link-title.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-link-title.epub -u` | ERROR RSC-005; INVALID | `label-link-title.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added, and the content document's link in `OEBPS/nav.xhtml` is `<a href="content.xhtml" title="Content"><img src="image.jpg" alt=""/></a>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
