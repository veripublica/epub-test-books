# An `area` with `href` and no `alt`

- Book: `area-no-alt.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/area-no-alt/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: A11Y-101
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1164](https://github.com/veripublica/epub-test-books/issues/1164)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `the-area-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In an image map, an `area` with `href` has none of `alt`, `aria-labelledby`, `aria-label` and `title`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, A11Y-101 expected. The `area` is a link with no text, and all four checks of F65 are false, so an accessibility check reports it. It is also an invalid EPUB, because HTML requires the `alt` attribute here.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

In an image map, an `area` with `href` has none of `alt`, `aria-labelledby`, `aria-label` and `title`. Does an accessibility check report it?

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

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (checked 2026-12-31):

> If the area element has an href attribute, then the area element represents a hyperlink. In this case, the alt attribute must be present.

## Expected result

**EPUB: invalid. Accessibility: A11Y-101 expected.** The `area` is a link with no text, and all four checks of F65 are false, so an accessibility check reports it. It is also an invalid EPUB, because HTML requires the `alt` attribute here.

The image itself has an `alt`, so the `area` is the only fault.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i area-no-alt.epub -u --advisory` | ERROR RSC-005; INVALID | `area-no-alt.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-no-alt.epub -u` | ERROR RSC-005; INVALID | `area-no-alt.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i area-no-alt.epub -u --advisory --accessibility` | A11Y-101 | `area-no-alt.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p><map name="map"><area shape="rect" coords="0,0,5,5" href="about.xhtml"/></map>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
