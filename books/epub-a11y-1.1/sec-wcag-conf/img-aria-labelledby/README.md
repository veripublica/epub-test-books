# An `img` named by `aria-labelledby`, with no `alt`

- Book: `img-aria-labelledby.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/img-aria-labelledby/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: no finding
- Marks: epubcheck: missed
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1188](https://github.com/veripublica/epub-test-books/issues/1188)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `alt`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `img` has no `alt`, and its `aria-labelledby` names a paragraph with text. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing: F65 accepts `aria-labelledby` that references an `id` in the page. The book is an invalid EPUB all the same, because HTML requires the `alt` attribute here.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `img` has no `alt`, and its `aria-labelledby` names a paragraph with text. Does an accessibility check accept that as the text alternative, although the book is an invalid EPUB?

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

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`alt`](https://html.spec.whatwg.org/multipage/images.html#alt) (checked 2026-12-31):

> Except where otherwise specified, the alt attribute must be specified and its value must not be empty; the value must be an appropriate replacement for the image.

## Expected result

**EPUB: invalid. Accessibility: no finding expected.** An accessibility check reports nothing: F65 accepts `aria-labelledby` that references an `id` in the page. The book is an invalid EPUB all the same, because HTML requires the `alt` attribute here.

This is the near miss of `img-aria-labelledby-missing-id`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i img-aria-labelledby.epub -u --advisory` | ERROR RSC-005; INVALID | `img-aria-labelledby.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-aria-labelledby.epub -u` | no findings; VALID | `img-aria-labelledby.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i img-aria-labelledby.epub -u --advisory --accessibility` | no finding | `img-aria-labelledby.accessibility-epubveri-0.63.0.txt` |

epubveri agrees with the expected result, for EPUB and for accessibility. epubcheck does not agree about EPUB: it gives no finding.

- **epubcheck: missed.** [w3c/epubcheck#1760](https://github.com/w3c/epubcheck/issues/1760).

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg" aria-labelledby="name"/></p><p id="name">A small gray square.</p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
