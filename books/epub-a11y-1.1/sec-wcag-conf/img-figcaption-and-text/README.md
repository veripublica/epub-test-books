# An `img` with no `alt` in a `figure` that also holds a paragraph

- Book: `img-figcaption-and-text.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/img-figcaption-and-text/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: A11Y-101
- Marks: epubcheck: missed
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1166](https://github.com/veripublica/epub-test-books/issues/1166)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, HTML-AAM 1.0 `img-element-accessible-name-computation`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `unknown-images`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `img` with no `alt` stands in a `figure` with a caption and a paragraph. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, A11Y-101 expected. HTML-AAM takes the caption as the name of the image only if the `figure` holds nothing else. Here it also holds a paragraph, so the image has no name and an accessibility check reports it. It is also an invalid EPUB: HTML requires the `alt` attribute, and its exception for a `figure` does not cover this one.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `img` with no `alt` stands in a `figure` with a caption and a paragraph. Does an accessibility check report the image?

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

HTML-AAM 1.0, [`img-element-accessible-name-computation`](https://www.w3.org/TR/html-aam-1.0/#img-element-accessible-name-computation):

> If the accessible name is still empty and there are no alt or title attributes, and the img is a descendant of a figure element with a child figcaption but no other non-whitespace flow content descendants, then use the text equivalent computation of the figcaption element's subtree.

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`unknown-images`](https://html.spec.whatwg.org/multipage/images.html#unknown-images) (checked 2026-12-31):

> In such cases, the alt attribute may be omitted, but one of the following conditions must be met as well:

> ignoring the figcaption element and its descendants, the figure element has no flow content descendants other than inter-element whitespace and the img element.

## Expected result

**EPUB: invalid. Accessibility: A11Y-101 expected.** HTML-AAM takes the caption as the name of the image only if the `figure` holds nothing else. Here it also holds a paragraph, so the image has no name and an accessibility check reports it. It is also an invalid EPUB: HTML requires the `alt` attribute, and its exception for a `figure` does not cover this one.

This is the near miss of `img-figcaption-only`, where the `figure` holds only the image and its caption.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i img-figcaption-and-text.epub -u --advisory` | ERROR RSC-005; INVALID | `img-figcaption-and-text.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-figcaption-and-text.epub -u` | no findings; VALID | `img-figcaption-and-text.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i img-figcaption-and-text.epub -u --advisory --accessibility` | A11Y-101 | `img-figcaption-and-text.accessibility-epubveri-0.63.0.txt` |

epubveri agrees with the expected result, for EPUB and for accessibility. epubcheck does not agree about EPUB: it gives no finding.

- **epubcheck: missed.** [w3c/epubcheck#1760](https://github.com/w3c/epubcheck/issues/1760).

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<figure><img src="image.jpg"/><p>A paragraph.</p><figcaption>A small gray square.</figcaption></figure>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
