# An `area` with neither `href` nor `alt`

- Book: `area-no-href.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/area-no-href/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1165](https://github.com/veripublica/epub-test-books/issues/1165)
- Other clauses: WCAG 2.1 `non-text-content`, HTML Living Standard `the-area-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In an image map, an `area` has no `href` and no `alt`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. An `area` with no `href` is not a link and cannot be selected, and HTML says that its `alt` must be left out. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

In an image map, an `area` has no `href` and no `alt`. Does an accessibility check leave it alone?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> All non-text content that is presented to the user has a text alternative that serves the equivalent purpose, except for the situations listed below.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (checked 2026-12-31):

> If the area element has no href attribute, then the area represented by the element cannot be selected, and the alt attribute must be omitted.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. An `area` with no `href` is not a link and cannot be selected, and HTML says that its `alt` must be left out. The book is a valid EPUB.

This is the near miss of `area-no-alt`. F65 names `area` elements and does not mention `href`; HTML decides here, because it forbids the `alt` that F65 looks for.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i area-no-href.epub -u --advisory` | no findings; VALID | `area-no-href.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-no-href.epub -u` | no findings; VALID | `area-no-href.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i area-no-href.epub -u --advisory --accessibility` | no finding | `area-no-href.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p><map name="map"><area shape="rect" coords="0,0,5,5"/></map>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
