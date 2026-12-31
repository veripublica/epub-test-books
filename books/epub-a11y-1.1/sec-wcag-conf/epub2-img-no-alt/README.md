# An `img` with no text alternative in an EPUB 2 book

- Book: `epub2-img-no-alt.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/epub2-img-no-alt/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: A11Y-101
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1185](https://github.com/veripublica/epub-test-books/issues/1185)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, EPUB Accessibility 1.1 `sec-application`, OPS 2.0.1 `Section2.3.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In an EPUB 2 book, an `img` has none of `alt`, `title` and the ARIA attributes. Everything else is the EPUB 2 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, A11Y-101 expected. EPUB Accessibility 1.1 applies to a publication of any version, and all four checks of F65 are false, so an accessibility check reports the image. It is also an invalid EPUB 2 publication, because `alt` is required there.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

In an EPUB 2 book, an `img` has none of `alt`, `title` and the ARIA attributes. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> All non-text content that is presented to the user has a text alternative that serves the equivalent purpose, except for the situations listed below.

WCAG 2.1 Techniques, [F65](https://www.w3.org/WAI/WCAG21/Techniques/failures/F65):

> Check if the alt attribute is present.

> Check if aria-labelledby attribute is present AND references one or more id attributes in the page AND check if aria-labelledby is accessibility supported.

> Check if the aria-label attribute is present AND check if aria-label is accessibility supported.

> Check if the title attribute is present AND check if title is accessibility supported.

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

OPS 2.0.1, [`Section2.3.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.4):

> The required alt attribute should contain a brief and informative textual description of the image.

## Expected result

**EPUB: invalid. Accessibility: A11Y-101 expected.** EPUB Accessibility 1.1 applies to a publication of any version, and all four checks of F65 are false, so an accessibility check reports the image. It is also an invalid EPUB 2 publication, because `alt` is required there.

`img-no-text-alternative` is the same set for EPUB 3.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-img-no-alt.epub -u --advisory` | ERROR RSC-005; INVALID | `epub2-img-no-alt.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-img-no-alt.epub -u` | ERROR RSC-005; INVALID | `epub2-img-no-alt.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-img-no-alt.epub -u --advisory --accessibility` | A11Y-101 | `epub2-img-no-alt.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg"/></p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
