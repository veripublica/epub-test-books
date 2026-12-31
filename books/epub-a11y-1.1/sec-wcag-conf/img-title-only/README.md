# An `img` with `title` and no `alt`

- Book: `img-title-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/img-title-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1190](https://github.com/veripublica/epub-test-books/issues/1190)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, HTML Living Standard `unknown-images`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `img` has a `title` with text and no `alt`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing: F65 accepts `title`. HTML allows the `alt` to be left out where there is such a `title`, so the book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `img` has a `title` with text and no `alt`. Does an accessibility check accept the title as the text alternative?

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

HTML Living Standard, [`unknown-images`](https://html.spec.whatwg.org/multipage/images.html#unknown-images) (checked 2026-12-31):

> In such cases, the alt attribute may be omitted, but one of the following conditions must be met as well:

> The title attribute is present and has a non-empty value.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing: F65 accepts `title`. HTML allows the `alt` to be left out where there is such a `title`, so the book is a valid EPUB.

HTML allows it only where the author cannot describe the image, and a program cannot know that. An `alt` is the better way.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i img-title-only.epub -u --advisory` | no findings; VALID | `img-title-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-title-only.epub -u` | no findings; VALID | `img-title-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i img-title-only.epub -u --advisory --accessibility` | no finding | `img-title-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg" title="A small gray square."/></p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
